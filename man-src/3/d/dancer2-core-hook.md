---
title: "Dancer2::Core::Hook(3)"
name: "dancer2-core-hook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-hook/"
description: "Dancer2::Core::Hook – Manipulate hooks with Dancer2"
---

<p>Dancer2::Core::Hook – Manipulate hooks with Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>  # inside a plugin
  use Dancer2::Core::Hook;
  Dancer2::Core::Hook-&gt;register_hooks_name(qw/before_auth after_auth/);</code></pre><h2>METHODS</h2> <h3>register_hook ($hook_name, $code)</h3>
<pre>    hook 'before' =&gt; sub {...};
</pre>
<p>Attaches a hook at some point.</p> <h3>register_hooks_name</h3>
<p>Add a new hook name, so application developers can insert some code at this point.</p>

<pre>    package My::Dancer2::Plugin;
    Dancer2::Core::Hook-&gt;instance-&gt;register_hooks_name(qw/before_auth after_auth/);
</pre> <h3>execute_hook</h3>
<p>Execute a hook</p> <h3>get_hooks_for</h3>
<p>Returns the list of coderef registered for a given position</p> <h3>hook_is_registered</h3>
<p>Test if a hook with this name has already been registered.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
