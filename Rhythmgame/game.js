// 게임 설정
const CONFIG = {
    judgeLinePosition: 80, // 판정선 위치 (하단에서 px)
    fallDuration: 2000, // 노트가 떨어지는 시간 (ms)
    perfectWindow: 50, // Perfect 판정 범위 (±ms)
    goodWindow: 120, // Good 판정 범위 (±ms)
    keys: {
        'd': 0,
        'f': 1,
        'j': 2,
        'k': 3
    }
};

// 게임 상태
const gameState = {
    score: 0,
    combo: 0,
    maxCombo: 0,
    notes: [],
    activeNotes: {},
    isPlaying: false,
    audio: null,
    animationFrameId: null,
    stats: {
        perfect: 0,
        good: 0,
        miss: 0
    }
};

// 곡 데이터 생성 함수 (다양한 박자 패턴)
function generateSongData() {
    const notes = [];
    let currentTime = 2000; // 시작 시간 (2초 후)
    
    // BPM 120 기준 (4분음표 = 500ms, 8분음표 = 250ms, 16분음표 = 125ms)
    const quarterNote = 500;
    const eighthNote = 250;
    const sixteenthNote = 125;
    const halfNote = 1000;
    
    // 섹션 1: 느린 시작 (4분음표)
    for (let i = 0; i < 8; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += quarterNote;
    }
    
    // 섹션 2: 빠른 연속 (16분음표)
    currentTime += quarterNote;
    for (let i = 0; i < 16; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += sixteenthNote;
    }
    
    // 섹션 3: 계단식 패턴
    currentTime += quarterNote;
    for (let i = 0; i < 4; i++) {
        notes.push({ time: currentTime, lane: 0 });
        notes.push({ time: currentTime + eighthNote, lane: 1 });
        notes.push({ time: currentTime + eighthNote * 2, lane: 2 });
        notes.push({ time: currentTime + eighthNote * 3, lane: 3 });
        currentTime += halfNote;
    }
    
    // 섹션 4: 동시치기 패턴
    currentTime += quarterNote;
    for (let i = 0; i < 4; i++) {
        notes.push({ time: currentTime, lane: 0 });
        notes.push({ time: currentTime, lane: 3 });
        currentTime += quarterNote;
        notes.push({ time: currentTime, lane: 1 });
        notes.push({ time: currentTime, lane: 2 });
        currentTime += quarterNote;
    }
    
    // 섹션 5: 교차 패턴
    currentTime += quarterNote;
    for (let i = 0; i < 8; i++) {
        if (i % 2 === 0) {
            notes.push({ time: currentTime, lane: 0 });
            notes.push({ time: currentTime, lane: 2 });
        } else {
            notes.push({ time: currentTime, lane: 1 });
            notes.push({ time: currentTime, lane: 3 });
        }
        currentTime += eighthNote;
    }
    
    // 섹션 6: 빠른 연속 (8분음표)
    currentTime += quarterNote;
    for (let i = 0; i < 12; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += eighthNote;
    }
    
    // 섹션 7: 복잡한 패턴 (16분음표 + 8분음표 혼합)
    currentTime += quarterNote;
    const pattern1 = [0, 1, 2, 3, 2, 1, 0, 3];
    for (let i = 0; i < 16; i++) {
        notes.push({ time: currentTime, lane: pattern1[i % 8] });
        currentTime += sixteenthNote;
    }
    
    // 섹션 8: 느린 박자 (2분음표)
    currentTime += quarterNote;
    for (let i = 0; i < 4; i++) {
        notes.push({ time: currentTime, lane: i });
        currentTime += halfNote;
    }
    
    // 섹션 9: 빠른 연속 (16분음표) - 모든 레인
    currentTime += quarterNote;
    for (let i = 0; i < 32; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += sixteenthNote;
    }
    
    // 섹션 10: 계단식 역방향
    currentTime += quarterNote;
    for (let i = 0; i < 4; i++) {
        notes.push({ time: currentTime, lane: 3 });
        notes.push({ time: currentTime + eighthNote, lane: 2 });
        notes.push({ time: currentTime + eighthNote * 2, lane: 1 });
        notes.push({ time: currentTime + eighthNote * 3, lane: 0 });
        currentTime += halfNote;
    }
    
    // 섹션 11: 동시치기 + 단일 노트 혼합
    currentTime += quarterNote;
    for (let i = 0; i < 6; i++) {
        if (i % 2 === 0) {
            notes.push({ time: currentTime, lane: 0 });
            notes.push({ time: currentTime, lane: 1 });
            notes.push({ time: currentTime, lane: 2 });
            notes.push({ time: currentTime, lane: 3 });
        } else {
            notes.push({ time: currentTime, lane: i % 4 });
        }
        currentTime += quarterNote;
    }
    
    // 섹션 12: 빠른 교차 패턴
    currentTime += quarterNote;
    for (let i = 0; i < 16; i++) {
        const lane = (i % 4 < 2) ? (i % 2) : (2 + (i % 2));
        notes.push({ time: currentTime, lane: lane });
        currentTime += sixteenthNote;
    }
    
    // 섹션 13: 점점 빨라지는 패턴
    currentTime += quarterNote;
    let interval = quarterNote;
    for (let i = 0; i < 12; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += interval;
        if (i % 3 === 2 && interval > sixteenthNote) {
            interval /= 2;
        }
    }
    
    // 섹션 14: 최종 빠른 연속
    currentTime += quarterNote;
    interval = sixteenthNote;
    for (let i = 0; i < 24; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += interval;
    }
    
    // 섹션 15: 마무리 (느린 박자)
    currentTime += quarterNote;
    for (let i = 0; i < 8; i++) {
        notes.push({ time: currentTime, lane: i % 4 });
        currentTime += quarterNote;
    }
    
    return notes.sort((a, b) => a.time - b.time); // 시간순 정렬
}

// 곡 데이터 생성
const songData = generateSongData();

// DOM 요소
const startScreen = document.getElementById('start-screen');
const gameContainer = document.getElementById('game-container');
const resultScreen = document.getElementById('result-screen');
const startButton = document.getElementById('start-button');
const restartButton = document.getElementById('restart-button');
const scoreElement = document.getElementById('score');
const comboElement = document.getElementById('combo');
const judgeDisplay = document.getElementById('judge-display');
const audioElement = document.getElementById('audio');
const lanes = document.querySelectorAll('.lane');

// 결과 화면 요소
const finalScoreElement = document.getElementById('final-score');
const maxComboElement = document.getElementById('max-combo');
const perfectCountElement = document.getElementById('perfect-count');
const goodCountElement = document.getElementById('good-count');
const missCountElement = document.getElementById('miss-count');

// 노트 생성
function createNote(noteData) {
    const { time, lane } = noteData;
    const laneElement = document.getElementById(`lane-${lane}`);
    const note = document.createElement('div');
    note.className = 'note';
    note.dataset.lane = lane;
    note.dataset.targetTime = time;
    
    laneElement.appendChild(note);
    
    // 노트를 추적
    const noteId = `${lane}-${time}`;
    gameState.activeNotes[noteId] = {
        element: note,
        lane: lane,
        targetTime: time,
        hit: false
    };
    
    return noteId;
}

// 노트 위치 업데이트 (audio.currentTime 기준)
function updateNotePositions() {
    if (!gameState.isPlaying || !gameState.audio) return;
    
    const currentTime = gameState.audio.currentTime * 1000; // ms로 변환
    const gameArea = document.querySelector('.game-area');
    if (!gameArea) return;
    
    const gameAreaHeight = gameArea.offsetHeight;
    const judgeLineY = gameAreaHeight - CONFIG.judgeLinePosition; // 판정선 Y 위치
    
    for (const [noteId, noteData] of Object.entries(gameState.activeNotes)) {
        if (noteData.hit) continue;
        
        const timeUntilHit = noteData.targetTime - currentTime;
        
        // 노트가 이미 지나갔는지 확인 (Miss 처리)
        if (timeUntilHit < -CONFIG.goodWindow) {
            handleMiss(noteId);
            continue;
        }
        
        // 노트가 아직 생성되지 않아야 하는 경우 (fallDuration 전)
        if (timeUntilHit > CONFIG.fallDuration) {
            if (noteData.element.parentNode) {
                noteData.element.style.display = 'none';
            }
            continue;
        }
        
        // 노트 표시 및 위치 계산
        if (noteData.element.parentNode) {
            noteData.element.style.display = 'block';
            
            // 노트 위치 계산
            // progress: 0 (시작) ~ 1 (판정선 도달)
            const progress = 1 - (timeUntilHit / CONFIG.fallDuration);
            
            // 판정선까지의 거리를 기준으로 위치 계산
            // 노트는 위에서 시작해서 판정선까지 내려옴
            const noteHeight = 30;
            const startY = -noteHeight; // 화면 위에서 시작
            const endY = judgeLineY - noteHeight / 2; // 판정선 중앙에 도달
            const currentY = startY + (endY - startY) * progress;
            
            noteData.element.style.top = `${currentY}px`;
        }
    }
}

// 판정 처리
function judge(key, pressTime) {
    const lane = CONFIG.keys[key.toLowerCase()];
    if (lane === undefined) return false;
    
    let bestNote = null;
    let bestDiff = Infinity;
    
    // 해당 레인의 노트 중 가장 가까운 노트 찾기
    for (const [noteId, noteData] of Object.entries(gameState.activeNotes)) {
        if (noteData.lane === lane && !noteData.hit) {
            const diff = Math.abs(pressTime - noteData.targetTime);
            if (diff < bestDiff) {
                bestDiff = diff;
                bestNote = noteId;
            }
        }
    }
    
    if (bestNote && bestDiff <= CONFIG.goodWindow) {
        // 판정
        let judgeType;
        if (bestDiff <= CONFIG.perfectWindow) {
            judgeType = 'perfect';
        } else {
            judgeType = 'good';
        }
        
        handleHit(bestNote, judgeType);
        return true;
    }
    
    return false;
}

// 노트 히트 처리
function handleHit(noteId, judgeType) {
    const noteData = gameState.activeNotes[noteId];
    if (!noteData) return;
    
    noteData.hit = true;
    noteData.element.classList.add('hit');
    
    // 점수 계산
    const points = {
        perfect: 100,
        good: 50
    };
    
    gameState.score += points[judgeType];
    gameState.combo += 1;
    gameState.maxCombo = Math.max(gameState.maxCombo, gameState.combo);
    gameState.stats[judgeType]++;
    
    // UI 업데이트
    updateUI(judgeType);
    
    // 노트 제거
    setTimeout(() => {
        if (noteData.element.parentNode) {
            noteData.element.parentNode.removeChild(noteData.element);
        }
        delete gameState.activeNotes[noteId];
    }, 100);
}

// Miss 처리
function handleMiss(noteId) {
    const noteData = gameState.activeNotes[noteId];
    if (!noteData) return;
    
    if (noteData.element.parentNode) {
        noteData.element.parentNode.removeChild(noteData.element);
    }
    
    gameState.combo = 0;
    gameState.stats.miss++;
    updateUI('miss');
    delete gameState.activeNotes[noteId];
}

// UI 업데이트
function updateUI(judgeType) {
    scoreElement.textContent = gameState.score;
    comboElement.textContent = gameState.combo;
    
    // 판정 표시
    judgeDisplay.textContent = judgeType.toUpperCase();
    judgeDisplay.className = 'judge-display ' + judgeType;
    
    // 판정 표시 사라지기
    setTimeout(() => {
        judgeDisplay.textContent = '';
        judgeDisplay.className = 'judge-display';
    }, 500);
}

// 키 입력 처리
function handleKeyPress(key) {
    if (!gameState.isPlaying || !gameState.audio) return;
    
    const lane = CONFIG.keys[key.toLowerCase()];
    if (lane === undefined) return;
    
    // 레인 활성화 표시
    const laneElement = document.querySelector(`.lane[data-lane="${lane}"]`);
    laneElement.classList.add('active');
    
    // 현재 시간 기준으로 판정
    const currentTime = gameState.audio.currentTime * 1000; // ms로 변환
    judge(key, currentTime);
    
    // 레인 비활성화
    setTimeout(() => {
        laneElement.classList.remove('active');
    }, 100);
}

// 키보드 이벤트 리스너
document.addEventListener('keydown', (e) => {
    handleKeyPress(e.key);
});

// 게임 루프
function gameLoop() {
    if (!gameState.isPlaying) return;
    
    updateNotePositions();
    
    // 오디오가 끝났는지 확인
    if (gameState.audio && gameState.audio.ended) {
        endGame();
        return;
    }
    
    gameState.animationFrameId = requestAnimationFrame(gameLoop);
}

// 게임 시작
function startGame() {
    // 상태 초기화
    gameState.isPlaying = true;
    gameState.score = 0;
    gameState.combo = 0;
    gameState.maxCombo = 0;
    gameState.activeNotes = {};
    gameState.stats = {
        perfect: 0,
        good: 0,
        miss: 0
    };
    
    // 화면 전환
    startScreen.style.display = 'none';
    gameContainer.style.display = 'flex';
    resultScreen.style.display = 'none';
    
    // UI 초기화
    scoreElement.textContent = 0;
    comboElement.textContent = 0;
    judgeDisplay.textContent = '';
    
    // 오디오 설정
    // 실제 음악 파일을 사용하려면 아래 주석을 해제하고 파일 경로를 설정하세요
    // audioElement.src = 'music.mp3';
    // audioElement.addEventListener('loadeddata', () => {
    //     audioElement.play();
    // });
    // gameState.audio = audioElement;
    
    // 오디오 없이도 테스트할 수 있도록 시뮬레이션
    // 실제 음악 파일을 사용할 경우 위의 주석을 해제하고 아래 코드를 제거하세요
    const mockAudio = {
        currentTime: 0,
        ended: false,
        play: function() {},
        pause: function() {}
    };
    
    // 시뮬레이션: 시간 진행
    const startTime = Date.now();
    const mockAudioInterval = setInterval(() => {
        if (!gameState.isPlaying) {
            clearInterval(mockAudioInterval);
            return;
        }
        mockAudio.currentTime = (Date.now() - startTime) / 1000;
        
        // 마지막 노트 시간 + fallDuration 후 종료
        const lastNoteTime = Math.max(...songData.map(n => n.time));
        const endTime = (lastNoteTime + CONFIG.fallDuration) / 1000;
        
        if (mockAudio.currentTime >= endTime) {
            mockAudio.ended = true;
            clearInterval(mockAudioInterval);
        }
    }, 16); // 약 60fps
    
    gameState.audio = mockAudio;
    
    // 노트 생성 (fallDuration 전에 생성되어야 함)
    songData.forEach((note) => {
        const createTime = note.time - CONFIG.fallDuration;
        if (createTime > 0) {
            setTimeout(() => {
                if (gameState.isPlaying) {
                    createNote(note);
                }
            }, createTime);
        } else {
            // 이미 생성 시간이 지났으면 즉시 생성
            createNote(note);
        }
    });
    
    // 게임 루프 시작
    gameLoop();
}

// 게임 종료
function endGame() {
    gameState.isPlaying = false;
    
    if (gameState.animationFrameId) {
        cancelAnimationFrame(gameState.animationFrameId);
    }
    
    // 남은 노트 Miss 처리
    for (const noteId of Object.keys(gameState.activeNotes)) {
        handleMiss(noteId);
    }
    
    // 결과 화면 표시
    showResult();
}

// 결과 화면 표시
function showResult() {
    gameContainer.style.display = 'none';
    resultScreen.style.display = 'flex';
    
    finalScoreElement.textContent = gameState.score;
    maxComboElement.textContent = gameState.maxCombo;
    perfectCountElement.textContent = gameState.stats.perfect;
    goodCountElement.textContent = gameState.stats.good;
    missCountElement.textContent = gameState.stats.miss;
}

// 이벤트 리스너
startButton.addEventListener('click', startGame);
restartButton.addEventListener('click', () => {
    startGame();
});
