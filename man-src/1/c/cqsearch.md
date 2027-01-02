---
title: "cqsearch(1)"
name: "cqsearch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cqsearch/"
description: "cqsearch – create codequery database"
---

<p>cqsearch – create codequery database</p> <h2>SYNOPSIS</h2>
<pre><code>cqsearch [-s &lt;sqdbfile&gt; [-p &lt;n&gt;] [-t &lt;term&gt;] -[e|f] ] [-d] [-v] [-h]</code></pre><h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>CodeQuery sqlite3 db file path</p>
<p><b>-p &lt;n&gt;</b></p>
<p>parameter is a number denoted by n</p>
<p>•1: Symbol (default)</p>

<p>•2: Function or macro definition</p>

<p>•3: Class or struct</p>

<p>•4: Files including this file</p>

<p>•5: Full file path</p>

<p>•6: Functions calling this function</p>

<p>•7: Functions called by this function</p>

<p>•8: Calls of this function or macro</p>

<p>•9: Members and methods of this class</p>

<p>•10: Class which owns this member or method</p>

<p>•11: Children of this class (inheritance)</p>

<p>•12: Parent of this class (inheritance)</p>

<p>•13: Functions or macros inside this file</p> <p><b>-t</b></p>
<p>search term without spaces if Exact Match is switched off, wild card searches are possible. Use * and ?</p>
<p><b>-e</b></p>
<p>Exact Match switched ON Case-sensitive</p>
<p><b>-f</b></p>
<p>Exact Match switched OFF (fuzzy search) Case-insensitive with wild card search (default)</p>
<p><b>-d</b></p>
<p>debug</p>
<p><b>-v</b></p>
<p>version</p>
<p><b>-h</b></p>
<p>help</p>
<p>The combinations possible are <b>-s</b> <b>-t</b> <b>-e</b>, <b>-s</b> <b>-t</b> <b>-f</b>. The additional optional arguments are <b>-d</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2015 ruben2020 <i>https://github.com/ruben2020/</i></p>
<p>Website: <i>https://github.com/ruben2020/codequery</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by ChangZhuo Chen <i>&lt;</i><i>czchen@debian.org</i><i>&gt;</i> for the <b>Debian GNU/Linux system</b> (but may be used by others).</p>
