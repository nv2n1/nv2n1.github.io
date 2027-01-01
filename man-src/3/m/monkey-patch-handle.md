---
title: "Monkey::Patch::Handle(3)"
name: "monkey-patch-handle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monkey-patch-handle/"
description: "Monkey::Patch::Handle – Handle for monkey-patched functions"
---

<p>Monkey::Patch::Handle – Handle for monkey-patched functions</p> <h2>DESCRIPTION</h2>
<p>Monkey::Patch::Handle keeps a stack of subroutine references for each name (Foo::bar::baz type name), so that the coderef that lives at that name is always the top of the stack, and if the wrappers get uninstalled in a funky order all hell doesn't break loose.</p>
<p>You should never need to use this directly, so read L(Monkey::Patch) instead.</p>
