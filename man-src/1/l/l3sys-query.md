---
title: "l3sys-query(1)"
name: "l3sys-query"
section: "1"
letter: "l"
url: "/docs/linux/man/1-l3sys-query/"
description: "l3sys-query"
---

<p>l3sys-query</p>
 <h2>SYNOPSIS</h2>
<pre><code>l3sys-query &lt;cmd&gt; [&lt;options&gt;] [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The l3sys-query script provides a method for TeX runs to obtain system information via shell escape to Lua. The facilities are more limited than the similar Java script texosquery, but since it uses Lua, l3sys-query can be used 'out of the box' with any install TeX system. The script is written taking account of TeX Live security requirement; it is therefore suitable for use with restricted shell escape, the standard setting when installing a TeX system.</p>
 <h2>COMMANDS</h2>
<p>Valid &lt;cmd&gt;s are: <br/> ls Prints a listing based on the &lt;args&gt; and &lt;options&gt; <br/> pwd Prints the present working directory</p>
 <h2>OPTIONS</h2>
<p>Valid &lt;options&gt; are: <br/> --exclude [&lt;xarg&gt;] Exclude entries from directory listing <br/> --help|-h Prints this message and exits <br/> --ignore-case Ignore case when sorting directory listing <br/> --pattern|-p Treat (x)args as a Lua pattern <br/> --recursive|-r Activates recursive directory listing <br/> --reverse Reversing sorting order <br/> --sort [name|date] Method used to sort directory listing <br/> --type [d|f] Select just the directories or files in a listing <br/> --version|-v Prints version information and exits</p>
 <h2>SEE ALSO</h2>
<p>Full manual available via 'texdoc l3sys-query'.</p>
<p>Repository : https://github.com/latex3/l3sys-query</p>
<p>Bug tracker: https://github.com/latex3/l3sys-query/issues</p>
 <h2>AUTHORS</h2>
<p>Copyright (C) 2024 The LaTeX Project</p>
