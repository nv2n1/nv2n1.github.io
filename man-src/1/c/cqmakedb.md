---
title: "cqmakedb(1)"
name: "cqmakedb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cqmakedb/"
description: "cqmakedb – create codequery database"
---

<p>cqmakedb – create codequery database</p> <h2>SYNOPSIS</h2>
<pre><code>cqmakedb [-s &lt;sqdbfile&gt; [-c &lt;cscope.out&gt;] [-t &lt;ctags&gt;]] [-p] [-d] [-v] [-h]</code></pre><h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>CodeQuery sqlite3 db file path</p>
<p><b>-c</b></p>
<p>cscope.out file path</p>
<p><b>-t</b></p>
<p>ctags tags file path</p>
<p><b>-p</b></p>
<p><i>vacuum</i>, compact database (may take more time)</p>
<p><b>-d</b></p>
<p>debug</p>
<p><b>-v</b></p>
<p>version</p>
<p><b>-h</b></p>
<p>help</p> <h2>DESCRIPTION</h2>
<p>The combinations possible are <b>-s</b> <b>-c</b>, <b>-s</b> <b>-t</b>, <b>-s</b> <b>-c</b> <b>-t</b> The additional optional arguments are <b>-p</b> and <b>-d</b> If <b>-c</b> is present then sqdbfile need not exist. It will be created. If <b>-t</b> is present but not <b>-c</b>, then sqdbfile has to exist. Ctags info will be added to it.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2015 ruben2020 <i>https://github.com/ruben2020/</i></p>
<p>Website: <i>https://github.com/ruben2020/codequery</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by ChangZhuo Chen <i>&lt;</i><i>czchen@debian.org</i><i>&gt;</i> for the <b>Debian GNU/Linux system</b> (but may be used by others).</p>
