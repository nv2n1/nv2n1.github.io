---
title: "stack_is_empty(3)"
name: "stack_is_empty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stack_is_empty/"
description: "stack_create, stack_destroy, stack_pop, stack_is_empty, stack_copy, stack_push – manipulate stacks"
---

<p>stack_create, stack_destroy, stack_pop, stack_is_empty, stack_copy, stack_push – manipulate stacks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stack.h&gt;
Stack *stack_create(void);
void stack_destroy(Stack *);
void *stack_pop(Stack *);
int stack_is_empty(Stack *);
Stack *stack_copy(Stack *);
int stack_push(Stack *, void *data, size_t bytes);</code></pre><h2>DESCRIPTION</h2>
<p>These functions operate on stacks. This manual page is shortish.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
