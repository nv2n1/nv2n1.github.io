---

title: "cargo-init(1)"
name: "cargo-init"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cargo-init/"
description: "cargo-init – Create a new cargo package in the current directory"
---

<p> cargo-init &#8211; Create a new cargo package in the current directory </p>
<h2>SYNOPSIS</h2>
<p> cargo init [OPTIONS]</p>
<h2>DESCRIPTION</h2>
<p> Create a new cargo package in the current directory. </p>
<p> Use the &#8211;vcs option to control the version control system to use.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Print this message.</dd>
<dl>
</dl>
<dt><code>--vcs </code>VCS</dt>
<dd> Initialize a new repository for the given version control system (git or hg) or do not initialize any version control at all (none) overriding a global configuration.</dd>
<dl>
</dl>
<dt><code>--bin</code></dt>
<dd> Use a binary instead of a library template.</dd>
<dl>
</dl>
<dt><code>--name </code>NAME</dt>
<dd> Set the resulting package name.</dd>
<dl>
</dl>
<dt><code>-v, --verbose</code></dt>
<dd> Use verbose output.</dd>
<dl>
</dl>
<dt><code>-q, --quiet</code></dt>
<dd> No output printed to stdout.</dd>
<dl>
</dl>
<dt><code>--color </code>WHEN</dt>
<dd> Coloring: auto, always, never.</dd>
<dl>
</dl>
</dl>
<h2>EXAMPLES</h2>
<p> Initialize a binary cargo package in the current directory</p>
<dl>
<dd>
<pre>
$&nbsp;cargo init --bin
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-cargo/">cargo</a>(1), <a href="/docs/linux/man/1-cargo-new/">cargo-new</a>(1)</p>
<h2>COPYRIGHT</h2>
<p> This work is dual-licensed under Apache 2.0 and MIT terms. See COPYRIGHT file in the cargo source distribution. </p>
