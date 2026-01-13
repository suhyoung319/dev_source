
import React from 'react';
import { Recipe } from '../types';

interface RecipeCardProps {
  recipe: Recipe;
  onClick: (recipe: Recipe) => void;
  onDelete: (id: string, e: React.MouseEvent) => void;
}

const RecipeCard: React.FC<RecipeCardProps> = ({ recipe, onClick, onDelete }) => {
  return (
    <div 
      onClick={() => onClick(recipe)}
      className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden cursor-pointer transition-all hover:shadow-md hover:translate-y-[-2px] flex flex-col h-full"
    >
      <div className="h-40 overflow-hidden bg-slate-100">
        <img 
          src={recipe.imageUrl || `https://picsum.photos/seed/${recipe.id}/800/600`} 
          alt={recipe.title} 
          className="w-full h-full object-cover"
        />
      </div>
      <div className="p-4 flex flex-col flex-grow gap-2">
        <div className="flex justify-between items-start">
          <span className="text-xs font-semibold px-2 py-1 bg-indigo-50 text-indigo-600 rounded-full">
            {recipe.category}
          </span>
          <button 
            onClick={(e) => onDelete(recipe.id, e)}
            className="text-slate-400 hover:text-red-500 transition-colors p-1"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
          </button>
        </div>
        <h3 className="text-lg font-bold text-slate-800 line-clamp-1">{recipe.title}</h3>
        <p className="text-sm text-slate-500 line-clamp-2 mb-2">{recipe.description}</p>
        <div className="mt-auto pt-2 border-t border-slate-50 flex items-center justify-between text-[10px] text-slate-400 uppercase tracking-wider font-medium">
          <span>{recipe.ingredients.length} Ingredients</span>
          <span>{recipe.createdAt}</span>
        </div>
      </div>
    </div>
  );
};

export default RecipeCard;
