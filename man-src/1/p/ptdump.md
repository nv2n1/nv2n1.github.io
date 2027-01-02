---
title: "ptdump(1)"
name: "ptdump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptdump/"
description: "ptdump – Lets you dig into the contents of a PyTables file."
---

<p>ptdump – Lets you dig into the contents of a <i>PyTables</i> file.</p> <h2>SYNOPSIS</h2>
<pre><code>ptdump [-dvacih] [-R start,stop,step] file[:nodepath]</code></pre><h2>DESCRIPTION</h2>
<p>Allows you look into the contents of your <i>PyTables</i> files. It lets you see not only the data but also the metadata (that is, the structure and additional information in the form of attributes).</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Dump data information on leaves.</dd> 
<dt><b>-v</b></dt> 
<dd>Dump more metainformation on nodes.</dd> 
<dt><b>-a</b></dt> 
<dd>Show attributes in nodes (only useful when -v or -d are active).</dd> 
<dt><b>-c</b></dt> 
<dd>Show info of columns in tables (only useful when -v or -d are active).</dd> 
<dt><b>-i</b></dt> 
<dd>Show info of indexed column (only useful when -v or -d are active).</dd> 
<dt><b>-R </b><i>start,stop,step</i></dt> 
<dd>Select a range of rows in the form &quot;start,stop,step&quot; for <i>all</i> leaves.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help on usage.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ptrepack</b>(1). <br/> These utilities are documented fully by <i>PyTables user's manual</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Francesc Altet &lt;faltet@carabos.com&gt;.</p>
