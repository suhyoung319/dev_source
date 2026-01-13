
import { Recipe } from './types';

export const INITIAL_RECIPES: Recipe[] = [
  {
    id: '1',
    title: 'Tomato Pasta',
    category: 'Western',
    ingredients: ['Pasta noodles', 'Tomato sauce', 'Garlic', 'Olive oil', 'Basil'],
    steps: ['Boil noodles in salted water', 'Saute minced garlic in olive oil', 'Add tomato sauce and simmer', 'Mix noodles with sauce'],
    description: 'A classic, simple Italian pasta that anyone can make in 15 minutes.',
    createdAt: '2024-05-20',
    imageUrl: 'https://picsum.photos/seed/pasta/800/600'
  },
  {
    id: '2',
    title: 'Kimchi Stew',
    category: 'Korean',
    ingredients: ['Kimchi', 'Pork belly', 'Tofu', 'Green onion', 'Water'],
    steps: ['Sizzle pork belly in a pot', 'Add chopped kimchi and stir-fry', 'Pour water and boil for 20 minutes', 'Add tofu and green onions'],
    description: 'Spicy and comforting traditional Korean stew.',
    createdAt: '2024-05-21',
    imageUrl: 'https://picsum.photos/seed/kimchi/800/600'
  }
];
