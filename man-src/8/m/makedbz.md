---
title: "makedbz(8)"
name: "makedbz"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makedbz/"
description: "makedbz – Rebuild dbz files"
---

<p>makedbz – Rebuild dbz files</p> <h2>SYNOPSIS</h2>
<pre><code>makedbz [-io] [-f filename] [-s size]</code></pre><h2>DESCRIPTION</h2>
<p><b>makedbz</b> rebuilds <i>dbz</i> database (also known as the <i>history</i> file). The default name of the text file is <i>pathdb</i>/history; to specify a different name, use the <b>-f</b> flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>If the <b>-f</b> flag is used, then the database files are named &quot;<i>filename</i>.dir&quot;, &quot;<i>filename</i>.index&quot;, and &quot;<i>filename</i>.hash&quot;. If the <b>-f</b> flag is not used, then a temporary link to the name &quot;history.n&quot; is made and the database files are written as &quot;history.n.index&quot; , &quot;history.n.hash&quot; and &quot;history.n.dir&quot;.</dd> 
<dt><b>-i</b></dt> 
<dd>To ignore the old database when determining the size of the new one to create, use the <b>-i</b> flag. Using the <b>-o</b> or <b>-s</b> flags implies the <b>-i</b> flag. <p>When the old database is ignored, and a size is not specified with <b>-s</b>, <b>makedbz</b> will count the number of lines of the current text <i>history</i> file, add 10% to that count (for the next articles to arrive), and another 50% (or 100% if the slower tagged hash format is used) to determine the size of the new database to create. The aim is to optimize the performances of the database, keeping it filled below 2/3 of its size (or 1/2 with the tagged hash format).</p> <p>If no text <i>history</i> file exists, the new one will have the default creation size (see <b>-s</b>).</p> </dd> 
<dt><b>-o</b></dt> 
<dd>If the <b>-o</b> flag is used, then the temporary link to &quot;history.n&quot; (or the name specified by the <b>-f</b> flag) is not made and any existing <i>history</i> files are overwritten. If the old database exists, <b>makedbz</b> will use it to determine the size of the new database (see <b>-i</b>).</dd> 
<dt><b>-s</b> <i>size</i></dt> 
<dd><b>makedbz</b> will also ignore any old database if the <b>-s</b> flag is used to specify the approximate number of entries in the new database. Accurately specifying the size is an optimization that will create a more efficient database. The news server will still accept more articles, but will be slower. Size is measured in key-value pairs (i.e. lines). (The size should be the estimated eventual size of the file, typically the size of the old file.) <p>The effective size used will be larger, to optimize the performances of the database. For more information, see <b>-i</b> and the discussion of <b>dbzfresh</b> and <b>dbzsize</b> in libinn_dbz(3).</p> <p>The default is 6,666,666 when creating a new <i>history</i> database. (If the slower tagged hash format is used, the default is 500,000.)</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Written by Katsuhiro Kondou &lt;kondou@nec.co.jp&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-history/">history</a>(5), libinn_dbz(3).</p>
