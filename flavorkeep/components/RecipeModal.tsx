
import React, { useState } from 'react';
import { Recipe } from '../types';

interface RecipeModalProps {
  recipe: Recipe;
  onClose: () => void;
  onEdit: (recipe: Recipe) => void;
}

const RecipeModal: React.FC<RecipeModalProps> = ({ recipe, onClose, onEdit }) => {
  const [completedSteps, setCompletedSteps] = useState<number[]>([]);

  const toggleStep = (index: number) => {
    setCompletedSteps(prev => 
      prev.includes(index) ? prev.filter(i => i !== index) : [...prev, index]
    );
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm">
      <div className="bg-white w-full max-w-2xl max-h-[90vh] overflow-y-auto rounded-2xl shadow-2xl animate-in fade-in zoom-in duration-200">
        <div className="sticky top-0 bg-white/80 backdrop-blur-md z-10 flex justify-between items-center p-4 border-b border-slate-100">
          <h2 className="text-xl font-bold text-slate-900">{recipe.title}</h2>
          <div className="flex gap-2">
            <button 
              onClick={() => onEdit(recipe)}
              className="p-2 text-slate-500 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z" />
              </svg>
            </button>
            <button 
              onClick={onClose}
              className="p-2 text-slate-500 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div className="p-6 space-y-8">
          <div className="relative h-64 rounded-xl overflow-hidden shadow-inner bg-slate-100">
            <img 
              src={recipe.imageUrl || `https://picsum.photos/seed/${recipe.id}/1200/800`} 
              alt={recipe.title} 
              className="w-full h-full object-cover"
            />
            <div className="absolute bottom-4 left-4">
              <span className="px-3 py-1 bg-white/90 backdrop-blur rounded-full text-xs font-bold text-indigo-600 shadow-sm uppercase tracking-wide">
                {recipe.category}
              </span>
            </div>
          </div>

          <section>
            <h3 className="text-lg font-bold text-slate-900 mb-3 flex items-center gap-2">
              <span className="w-1.5 h-6 bg-indigo-500 rounded-full"></span>
              Ingredients
            </h3>
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
              {recipe.ingredients.map((ing, i) => (
                <div key={i} className="px-4 py-2 bg-slate-50 border border-slate-100 rounded-xl text-sm text-slate-700">
                  {ing}
                </div>
              ))}
            </div>
          </section>

          <section>
            <h3 className="text-lg font-bold text-slate-900 mb-4 flex items-center gap-2">
              <span className="w-1.5 h-6 bg-green-500 rounded-full"></span>
              Cooking Steps
              <span className="ml-auto text-xs font-normal text-slate-400">
                {completedSteps.length} / {recipe.steps.length} completed
              </span>
            </h3>
            <div className="space-y-4">
              {recipe.steps.map((step, i) => (
                <div 
                  key={i} 
                  onClick={() => toggleStep(i)}
                  className={`flex gap-4 p-4 rounded-xl border transition-all cursor-pointer ${
                    completedSteps.includes(i) 
                    ? 'bg-green-50 border-green-200 opacity-60' 
                    : 'bg-white border-slate-200 hover:border-indigo-300'
                  }`}
                >
                  <div className={`flex-shrink-0 w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold border-2 ${
                    completedSteps.includes(i)
                    ? 'bg-green-500 border-green-500 text-white'
                    : 'border-slate-300 text-slate-400'
                  }`}>
                    {completedSteps.includes(i) ? (
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M5 13l4 4L19 7" />
                      </svg>
                    ) : i + 1}
                  </div>
                  <p className={`text-sm ${completedSteps.includes(i) ? 'line-through text-slate-500' : 'text-slate-700'}`}>
                    {step}
                  </p>
                </div>
              ))}
            </div>
          </section>

          {recipe.description && (
            <section className="bg-amber-50 rounded-2xl p-6 border border-amber-100">
              <h3 className="text-sm font-bold text-amber-800 mb-2 uppercase tracking-wide">Chef's Note</h3>
              <p className="text-sm text-amber-900 leading-relaxed italic">{recipe.description}</p>
            </section>
          )}
        </div>
      </div>
    </div>
  );
};

export default RecipeModal;
