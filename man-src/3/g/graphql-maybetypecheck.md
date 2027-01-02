---
title: "GraphQL::MaybeTypeCheck(3)"
name: "graphql-maybetypecheck"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-maybetypecheck/"
description: "GraphQL::MaybeTypeCheck – Conditional type-checking at runtime"
---

<p>GraphQL::MaybeTypeCheck – Conditional type-checking at runtime</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::MaybeTypeCheck;
  method foo(
    $arg1 Str,
    $arg2 Int
  ) :ReturnType(Map[Str, Int]) {
    # ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module <b>optionally</b> enables type-checking in the caller as implemented by Function::Parameters and Return::Type depending on whether Devel::StrictMode is activated.</p>
<p><i></i><i>&quot;Devel::StrictMode&quot;</i><i> ON</i></p>
<p>When Devel::StrictMode is active, this module will import Function::Parameters into the caller with its default configuration. As of writing, this includes checking both argument count and type.</p>
<p>When in strict mode this also &quot;require&quot;s Return::Type which registers the &quot;ReturnType&quot; attribute.</p>
<p><i></i><i>&quot;Devel::StrictMode&quot;</i><i> OFF</i></p>
<p>When strict mode is inactive this module still imports &quot;Function::Parameters&quot; into the caller however it sets &quot;fun&quot; and &quot;method&quot; to lax mode and disables argument type checking.</p>
<p>This also installs a no-op &quot;ReturnType&quot; attribute so the existing syntax isn't broken.</p>
