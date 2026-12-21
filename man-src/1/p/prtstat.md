---

title: "prtstat(1)"
name: "prtstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prtstat/"
description: "prtstat – print statistics of a process"
---

<p>prtstat – print statistics of a process</p> <h2>SYNOPSIS</h2>
<pre><code>prtstat [-r|--raw] pid
  
  prtstat -V|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>prtstat</b> prints the statistics of the specified process. This information comes from the <b>/proc/</b><i>pid</i><b>/stat</b> file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>,<b> --raw</b></dt> 
<dd>Print the information in raw format.</dd> 
<dt><b>-V</b>,<b> --version</b></dt> 
<dd>Show the version information for <b>prtstat</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/proc/</b><i>pid</i><b>/stat</b></dt> 
<dd>source of the information <b>prtstat</b> uses.</dd>
</dl>
