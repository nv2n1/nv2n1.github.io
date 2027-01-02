---
title: "Dancer::Hook(3)"
name: "dancer-hook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-hook/"
description: "Dancer::Hook – Class to manipulate hooks with Dancer"
---

<p>Dancer::Hook – Class to manipulate hooks with Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>  # inside a plugin
  use Dancer::Hook;
  Dancer::Hook-&gt;register_hooks_name(qw/before_auth after_auth/);</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate hooks with Dancer</p> <h2>METHODS</h2> <h3>register_hook ($hook_name, [$properties], $code)</h3>
<pre>    hook 'before', {apps =&gt; ['main']}, sub {...};
    hook 'before' =&gt; sub {...};
</pre>
<p>Attaches a hook at some point, with a possible list of properties.</p>
<p>Currently supported properties:</p>
<dl> 
<dt>apps</dt> 
<dd> <pre>    an array reference containing apps name
    </pre> </dd>
</dl> <h3>register_hooks_name</h3>
<p>Add a new hook name, so application developers can insert some code at this point.</p>

<pre>    package My::Dancer::Plugin;
    Dancer::Hook-&gt;instance-&gt;register_hooks_name(qw/before_auth after_auth/);
</pre> <h3>hook_is_registered</h3>
<p>Test if a hook with this name has already been registered.</p> <h3>execute_hooks</h3>
<p>Execute a list of hooks for some position</p> <h3>get_hooks_for</h3>
<p>Returns the list of coderef registered for a given position</p> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh and others.</p> <h2>LICENSE</h2>
<p>This module is free software and is published under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
