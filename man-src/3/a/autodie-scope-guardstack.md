---
title: "autodie::Scope::GuardStack(3)"
name: "autodie-scope-guardstack"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie-scope-guardstack/"
description: "autodie::Scope::GuardStack – Hook stack for managing scopes via %^H"
---

<p>autodie::Scope::GuardStack – Hook stack for managing scopes via %^H</p> <h2>SYNOPSIS</h2>
<pre><code>    use autodie::Scope::GuardStack;
    my $stack = autodie::Scope::GuardStack-&gt;new
    $^H{'my-key'} = $stack;
    $stack-&gt;push_hook(sub {});</code></pre><h2>DESCRIPTION</h2>
<p>This class is a stack of hooks to be called in the right order as scopes go away. The stack is only useful when inserted into &quot;%^H&quot; and will pop hooks as their &quot;scope&quot; is popped. This is useful for uninstalling or reinstalling subs in a namespace as a pragma goes out of scope.</p>
<p>Due to how &quot;%^H&quot; works, this class is only useful during the compilation phase of a perl module and relies on the internals of how perl handles references in &quot;%^H&quot;. This module is not a part of autodie's public API.</p> <h3>Methods</h3>
<p><i>new</i></p>

<pre>  my $stack = autodie::Scope::GuardStack-&gt;new;
</pre>
<p>Creates a new &quot;autodie::Scope::GuardStack&quot;. The stack is initially empty and must be inserted into &quot;%^H&quot; by the creator.</p>
<p><i>push_hook</i></p>

<pre>  $stack-&gt;push_hook(sub {});
</pre>
<p>Add a sub to the stack. The sub will be called once the current compile-time &quot;scope&quot; is left. Multiple hooks can be added per scope</p> <h2>AUTHOR</h2>
<p>Copyright 2013, Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute it under the same terms as Perl itself.</p>
