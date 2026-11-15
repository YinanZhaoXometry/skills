---
name: nz-frontend-architecture
description: Guide frontend software architecture decisions. Use when designing component structure, state management, data flow, project organization, or evaluating architectural patterns for React/Vue/Angular/Svelte projects.
when_to_use: When the user asks about project structure, component design, state management, code organization, architectural patterns, dependency management, or frontend system design.
---

# Frontend Architecture Guide

## Core Principles

Apply these principles when making architectural decisions:

1. **Separation of Concerns** — UI, business logic, and data access should be clearly separated
2. **Single Responsibility** — Each module/component does one thing well
3. **Composition over Inheritance** — Prefer composing small pieces over deep hierarchies
4. **Explicit over Implicit** — Clear data flow and dependencies over magic

## Project Structure Patterns

### Feature-based Structure (Recommended for medium+ projects)
```
src/
├── features/           # Feature modules
│   ├── auth/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── stores/
│   │   └── index.ts    # Public API barrel
│   └── dashboard/
├── shared/             # Cross-feature shared code
│   ├── components/
│   ├── hooks/
│   ├── utils/
│   └── types/
├── core/               # App-level concerns
│   ├── config/
│   ├── routing/
│   └── providers/
└── app/                # App shell
```

### Layer-based Structure (Simpler projects)
```
src/
├── components/         # UI components
├── hooks/              # Custom hooks
├── services/           # API and business logic
├── stores/             # State management
├── utils/              # Pure utilities
└── types/              # TypeScript types
```

## Component Design Patterns

### Container/Presentational Pattern
- **Container**: Handles data fetching, state management, business logic
- **Presentational**: Pure UI, receives data via props, emits events

### Compound Components
```tsx
// Pattern for related components that work together
<Select>
  <Select.Trigger />
  <Select.Content>
    <Select.Item value="1">Option 1</Select.Item>
  </Select.Content>
</Select>
```

### Render Props / Children as Function
```tsx
<DataFetcher url="/api/users">
  {({ data, loading, error }) => <UserList users={data} />}
</DataFetcher>
```

## State Management Decision Tree

```
Is it UI-only state (open/close, form input)?
  → Local state (useState)

Is it shared across siblings?
  → Lift to parent + props

Is it shared across distant components?
  → Context API (simple) or Store (complex)

Is it server state (API data)?
  → React Query / SWR / TanStack Query

Is it complex client state (many interdependent updates)?
  → Zustand / Jotai / Redux Toolkit
```

## Data Flow Patterns

### Unidirectional Data Flow (Recommended)
- State flows down via props
- Events flow up via callbacks
- Predictable, easy to debug

### Event-Driven Architecture
- Use for loosely coupled features
- Event bus or pub/sub pattern
- Careful with memory leaks

## Performance Architecture

### Code Splitting Strategy
- Route-level splits (lazy loading)
- Feature-level splits (heavy components)
- Vendor splitting (framework vs app code)

### Caching Layers
1. **Memory cache** — In-component state
2. **Application cache** — React Query, Apollo cache
3. **Service Worker** — Offline-first, asset caching
4. **CDN** — Static assets

## API Layer Architecture

### Service Pattern
```typescript
// services/userService.ts
export const userService = {
  getById: (id: string) => api.get(`/users/${id}`),
  create: (data: CreateUserDto) => api.post('/users', data),
  update: (id: string, data: UpdateUserDto) => api.put(`/users/${id}`, data),
};
```

### Repository Pattern (for complex data sources)
```typescript
// Abstracts data source (REST, GraphQL, localStorage, etc.)
interface UserRepository {
  findById(id: string): Promise<User>;
  save(user: User): Promise<void>;
}
```

## Dependency Management

### Rules
- Pin exact versions for critical deps
- Use peer dependencies for shared libs
- Audit regularly (`npm audit`, `pnpm audit`)
- Prefer native APIs over utility libraries (date-fns over moment, native fetch over axios for simple cases)

## Architecture Review Checklist

When reviewing or designing frontend architecture:

- [ ] Clear module boundaries with defined public APIs
- [ ] Consistent data flow pattern (unidirectional preferred)
- [ ] Appropriate state management for the complexity level
- [ ] Code splitting at route or feature level
- [ ] Error boundaries at strategic points
- [ ] Testing strategy aligned with architecture (unit for utils/hooks, integration for features, e2e for critical paths)
- [ ] Accessibility built into component primitives
- [ ] Performance budget defined and monitored
