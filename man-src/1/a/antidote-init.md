---
title: "antidote-init(1)"
name: "antidote-init"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-init/"
description: "antidote-init – initialize the shell for dynamic bundles"
---

<p>antidote-init – initialize the shell for dynamic bundles</p> <h2>SYNOPSIS</h2>
<pre><code>source &lt;(antidote init)</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-init</b> changes how the <b>antidote</b> command works by causing <b>antidote bundle</b> to automatically source its own output instead of just generating the Zsh script for a static file.</p>
<p>This behavior exists mainly to support legacy antigen/antibody usage. Static bundling is highly recommended for the best performance. However, dynamic bundling may be preferable for some scenarios, so you can rely on this functionality remaining a key feature in <b>antidote</b> to support users preferring dynamic bundles.</p>
<p>Typical usage involves adding this snippet to your .zshrc before using antidote bundle commands:</p>
 <pre>source &lt;(antidote init)</pre> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
