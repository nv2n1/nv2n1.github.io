---
title: "makeSH(1)"
name: "makesh"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makesh/"
description: "makeSH – a .SH script maker"
---

<p>makeSH – a .SH script maker</p> <h2>SYNOPSIS</h2>
<pre><code>makeSH files</code></pre><h2>DESCRIPTION</h2>
<p><i>MakeSH</i> examines one or more scripts and produces a .SH file that, when run under sh, will produce the original script. The .SH script so produced has two sections containing code destined for the output. The first section has variable substitutions performed on it (taking values from config.sh), while the second section does not. MakeSH does not know which variables you want to have substituted, so it puts the whole script into the second section. It's up to you to insert any variable substitutions in the first section for any values you want from config.sh.</p>
<p>You should run <i>makeSH</i> from within your top-level directory and use the relative path to the file as an argument, so that the &quot;Extracting ...&quot; line printed while running the produced .SH file later on will give that same path.</p> <h2>AUTHOR</h2>
<p>Larry Wall &lt;lwall@netlabs.com&gt;</p> <h2>SEE ALSO</h2>
<p>pat(1), metaconfig(1), makedist(1).</p> <h2>BUGS</h2>
<p>It could assume that variables from metaconfig's Glossary need to be initialized in the first section, but I'm too lazy to make it do that.</p>
