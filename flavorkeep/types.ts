
export interface Recipe {
  id: string;
  title: string;
  category: RecipeCategory;
  ingredients: string[];
  steps: string[];
  description?: string;
  createdAt: string;
  imageUrl?: string;
}

export type RecipeCategory = 'Korean' | 'Western' | 'Japanese' | 'Chinese' | 'Dessert' | 'Other';

export const CATEGORIES: RecipeCategory[] = ['Korean', 'Western', 'Japanese', 'Chinese', 'Dessert', 'Other'];
