
import React, { useState, useEffect, useMemo } from 'react';
import { Recipe, RecipeCategory, CATEGORIES } from './types';
import { recipeService } from './services/recipeService';
import Header from './components/Header';
import RecipeCard from './components/RecipeCard';
import RecipeModal from './components/RecipeModal';
import RecipeForm from './components/RecipeForm';

const App: React.FC = () => {
  const [recipes, setRecipes] = useState<Recipe[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<RecipeCategory | 'All'>('All');
  const [searchQuery, setSearchQuery] = useState('');
  const [activeRecipe, setActiveRecipe] = useState<Recipe | null>(null);
  const [isFormOpen, setIsFormOpen] = useState(false);
  const [editingRecipe, setEditingRecipe] = useState<Recipe | null>(null);

  useEffect(() => {
    loadRecipes();
  }, []);

  const loadRecipes = () => {
    const data = recipeService.getRecipes();
    setRecipes(data);
  };

  const handleSaveRecipe = (recipe: Recipe) => {
    recipeService.saveRecipe(recipe);
    loadRecipes();
    setIsFormOpen(false);
    setEditingRecipe(null);
    if (activeRecipe?.id === recipe.id) {
      setActiveRecipe(recipe);
    }
  };

  const handleDeleteRecipe = (id: string, e: React.MouseEvent) => {
    e.stopPropagation();
    if (window.confirm('Are you sure you want to delete this recipe?')) {
      recipeService.deleteRecipe(id);
      loadRecipes();
      if (activeRecipe?.id === id) setActiveRecipe(null);
    }
  };

  const handleEditRecipe = (recipe: Recipe) => {
    setEditingRecipe(recipe);
    setIsFormOpen(true);
  };

  const filteredRecipes = useMemo(() => {
    return recipes.filter(r => {
      const matchesCategory = selectedCategory === 'All' || r.category === selectedCategory;
      const matchesSearch = r.title.toLowerCase().includes(searchQuery.toLowerCase()) || 
                           r.ingredients.some(i => i.toLowerCase().includes(searchQuery.toLowerCase()));
      return matchesCategory && matchesSearch;
    });
  }, [recipes, selectedCategory, searchQuery]);

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col">
      <Header 
        onSearch={setSearchQuery} 
        onAddClick={() => {
          setEditingRecipe(null);
          setIsFormOpen(true);
        }} 
      />

      <main className="flex-grow max-w-7xl w-full mx-auto px-4 py-8 md:px-8">
        <div className="flex flex-col md:flex-row gap-8">
          {/* Sidebar / Categories */}
          <aside className="w-full md:w-48 flex-shrink-0 space-y-2">
            <h4 className="text-xs font-bold text-slate-400 uppercase tracking-widest px-2 mb-4">Categories</h4>
            <button 
              onClick={() => setSelectedCategory('All')}
              className={`w-full text-left px-4 py-2 rounded-xl text-sm font-semibold transition-all ${
                selectedCategory === 'All' ? 'bg-indigo-600 text-white shadow-md' : 'text-slate-600 hover:bg-white hover:shadow-sm'
              }`}
            >
              All Recipes
            </button>
            {CATEGORIES.map(cat => (
              <button 
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`w-full text-left px-4 py-2 rounded-xl text-sm font-semibold transition-all ${
                  selectedCategory === cat ? 'bg-indigo-600 text-white shadow-md' : 'text-slate-600 hover:bg-white hover:shadow-sm'
                }`}
              >
                {cat}
              </button>
            ))}
          </aside>

          {/* Main Grid */}
          <div className="flex-grow space-y-6">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-bold text-slate-900">
                {selectedCategory === 'All' ? 'My Pantry' : selectedCategory}
                <span className="ml-2 text-sm font-normal text-slate-400">({filteredRecipes.length})</span>
              </h2>
            </div>

            {filteredRecipes.length > 0 ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {filteredRecipes.map(recipe => (
                  <RecipeCard 
                    key={recipe.id} 
                    recipe={recipe} 
                    onClick={setActiveRecipe}
                    onDelete={handleDeleteRecipe}
                  />
                ))}
              </div>
            ) : (
              <div className="flex flex-col items-center justify-center py-20 bg-white rounded-3xl border-2 border-dashed border-slate-200 text-slate-400">
                <svg className="w-16 h-16 mb-4 opacity-20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 19 7.5 19s3.246-.477 4.5-1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 19 16.5 19c-1.746 0-3.332-.477-4.5-1.253" />
                </svg>
                <p className="text-lg font-medium">No recipes found in this category.</p>
                <button 
                  onClick={() => setIsFormOpen(true)}
                  className="mt-4 text-indigo-600 font-bold hover:underline"
                >
                  Create your first recipe
                </button>
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-slate-200 py-8 px-4">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-4 text-slate-400 text-sm">
          <p>© 2024 FlavorKeep. Designed for home chefs.</p>
          <div className="flex gap-6">
            <a href="#" className="hover:text-indigo-600 transition-colors">Privacy</a>
            <a href="#" className="hover:text-indigo-600 transition-colors">Terms</a>
            <a href="#" className="hover:text-indigo-600 transition-colors">Support</a>
          </div>
        </div>
      </footer>

      {/* Modals & Forms */}
      {activeRecipe && (
        <RecipeModal 
          recipe={activeRecipe} 
          onClose={() => setActiveRecipe(null)}
          onEdit={handleEditRecipe}
        />
      )}

      {isFormOpen && (
        <RecipeForm 
          initialData={editingRecipe || undefined}
          onSave={handleSaveRecipe}
          onCancel={() => {
            setIsFormOpen(false);
            setEditingRecipe(null);
          }}
        />
      )}
    </div>
  );
};

export default App;
