---
title: "antidote-home(1)"
name: "antidote-home"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-home/"
description: "antidote-home – print where antidote is cloning bundles"
---

<p>antidote-home – print where antidote is cloning bundles</p> <h2>SYNOPSIS</h2>
<pre><code>antidote home</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-home</b> shows you where antidote stores its cloned repos. It is not the home of the antidote utility itself.</p>
 <pre>antidote home</pre> <p>You can override antidote’s default home directory by setting the $ANTIDOTE_HOME variable in your .zshrc.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p> <h2>EXAMPLES</h2>
<p>You can clear out all your cloned repos like so:</p>
 <pre>rm -rfi &quot;$(antidote home)&quot;</pre> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
