---
title: "ffindex_modify(1)"
name: "ffindex_modify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffindex_modify/"
description: "ffindex_modify – modify file index entries"
---

<p>ffindex_modify – modify file index entries</p> <h2>DESCRIPTION</h2>
<p>USAGE: ffindex_modify <b>-s</b>|-u [-v] [-f file]* index_filename [filename]*</p>
<p><b>-f</b> file file each line containing a filename</p>
<dl> 
 
<dd><b>-f</b> can be specified up to 4096 times</dd>
</dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>sort index file</dd> 
<dt><b>-u</b></dt> 
<dd>unlink entry (remove from index only)</dd> 
<dt><b>-v</b></dt> 
<dd>print version and other info then exit</dd>
</dl> <h3>EXAMPLE:</h3>
<dl> 
 
<dd>ffindex_modify <b>-us</b> foo.ffindex entry1 To clean up the data file after unlinking insert it to an new one: ffindex_build <b>-as</b> cleaned.ffdata cleaned.ffindex <b>-d</b> foo.ffdata <b>-i</b> foo.ffindex</dd>
</dl>
<p>Designed and implemented by Andreas Hauser &lt;andy@splashground.de&gt;.</p> <h2>BUGS</h2>
<p>User feedback is welcome, especially bugs, performance issues and last but not least convenience of the programs and API.</p>
<p>Email Andreas Hauser hauser@genzentrum.lmu.de.</p>
