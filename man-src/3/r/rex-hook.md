---
title: "Rex::Hook(3)"
name: "rex-hook"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-hook/"
description: "Rex::Hook – manage Rex hooks"
---

<p>Rex::Hook – manage Rex hooks</p> <h2>DESCRIPTION</h2>
<p>This module manages hooks of various Rex functions.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Hook;
 register_function_hooks { $state =&gt; { $function =&gt; $coderef, }, };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>register_function_hooks { $state =&gt; { $function =&gt; $coderef } };</h3>
<p>Registers a $coderef to be called when $function reaches $state during its execution.</p>
<p>For example:</p>

<pre> register_function_hooks { before_change =&gt; { file =&gt; \&amp;backup } };
</pre>
<p>$coderef may get parameters passed to it depending on the hook in question. See the given hook's documentation about details.</p>
