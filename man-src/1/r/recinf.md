---
title: "recinf(1)"
name: "recinf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recinf/"
description: "recinf – print information about a recfile"
---

<p>recinf – print information about a recfile</p> <h2>SYNOPSIS</h2>
<pre><code>recinf [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print information about the types of records stored in the input.</p>
<dl> 
<dt><b>-t</b>, <b>--type</b>=<i>RECORD_TYPE</i></dt> 
<dd>print information on the records having the specified type.</dd> 
<dt><b>-d</b>, <b>--descriptor</b></dt> 
<dd>include the full record descriptors.</dd> 
<dt><b>-n</b>, <b>--names-only</b></dt> 
<dd>output just the names of the record files found in the input.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>show version and exit.</dd>
</dl> <h3>Special options:</h3>
<dl> 
<dt><b>-S</b>, <b>--print-sexps</b></dt> 
<dd>print the data in sexps instead of rec format.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jose E. Marchesi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-recutils@gnu.org <br/> GNU recutils home page: &lt;https://www.gnu.org/software/recutils/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2020 Jose E. Marchesi. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recinf</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recinf</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
