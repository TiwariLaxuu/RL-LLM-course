import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  integrations: [
    starlight({
      title: 'RL + LLM Course',
      sidebar: [
        { label: 'Module 1: Reinforcement Learning', items: [
          'weeks/week-1', 'weeks/week-2', 'weeks/week-3', 'weeks/week-4',
        ] },
        { label: 'Module 2: LLMs, RAG and Agents', items: [
          'weeks/week-5', 'weeks/week-6', 'weeks/week-7', 'weeks/week-8',
        ] },
        'resources',
        'about',
      ],
    }),
  ],
});
