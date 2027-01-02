---
title: "recfix(1)"
name: "recfix"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recfix/"
description: "recfix – check a recfile for errors"
---

<p>recfix – check a recfile for errors</p> <h2>SYNOPSIS</h2>
<pre><code>recfix [OPTION]... [OPERATION] [OP_OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Check and fix rec files.</p>
<dl> 
<dt><b>--no-external</b></dt> 
<dd>don't use external descriptors.</dd> 
<dt><b>--force</b></dt> 
<dd>force the requested operation.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>show version and exit.</dd>
</dl> <h3>Operations:</h3>
<dl> 
<dt><b>--check</b></dt> 
<dd>check integrity of the specified file. Default.</dd> 
<dt><b>--sort</b></dt> 
<dd>sort the records in the specified file.</dd> 
<dt><b>--auto</b></dt> 
<dd>insert auto-generated fields in records missing them.</dd> 
<dt><b>--encrypt</b></dt> 
<dd>encrypt confidential fields in the specified file.</dd> 
<dt><b>--decrypt</b></dt> 
<dd>decrypt confidential fields in the specified file.</dd>
</dl> <h3>De/Encryption options:</h3>
<dl> 
<dt><b>-s</b>, <b>--password</b>=<i>PASSWORD</i></dt> 
<dd>encrypt/decrypt with this password.</dd>
</dl>
<p>If no FILE is specified then the command acts like a filter, getting the data from standard input and writing the result to standard output.</p> <h2>AUTHOR</h2>
<p>Written by Jose E. Marchesi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-recutils@gnu.org <br/> GNU recutils home page: &lt;https://www.gnu.org/software/recutils/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2020 Jose E. Marchesi. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recfix</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recfix</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
