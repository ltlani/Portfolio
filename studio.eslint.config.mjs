import tsParser from '@typescript-eslint/parser';
import quartz from './src/lib/quartz/lint/plugin.mjs';

const canonical = ['src/components/quartz/**/*.tsx', 'src/lib/quartz/**/*.{js,jsx,ts,tsx}'];

export default [
  {ignores: ['**/node_modules/**', '**/build/**', '**/dist/**', '**/src/lib/quartz/lint/**']},
  {
    files: ['src/**/*.{js,jsx,ts,tsx}'],
    languageOptions: {parser: tsParser, parserOptions: {ecmaFeatures: {jsx: true}}},
    linterOptions: {reportUnusedDisableDirectives: 'error'},
    rules: {
      'constructor-super': 'error',
      'for-direction': 'error',
      'getter-return': 'error',
      'no-async-promise-executor': 'error',
      'no-compare-neg-zero': 'error',
      'no-constant-binary-expression': 'error',
      'no-debugger': 'error',
      'no-dupe-args': 'error',
      'no-dupe-else-if': 'error',
      'no-duplicate-case': 'error',
      'no-empty-character-class': 'error',
      'no-empty-pattern': 'error',
      'no-fallthrough': 'error',
      'no-loss-of-precision': 'error',
      'no-promise-executor-return': 'error',
      'no-self-assign': 'error',
      'no-setter-return': 'error',
      'no-sparse-arrays': 'error',
      'no-unexpected-multiline': 'error',
      'no-unreachable': 'error',
      'no-unsafe-finally': 'error',
      'no-unsafe-optional-chaining': 'error',
      'use-isnan': 'error',
      'valid-typeof': 'error',
    },
  },
  {
    files: canonical,
    plugins: {quartz},
    processor: 'quartz/standalone',
    rules: quartz.configs.source.rules,
  },
];
