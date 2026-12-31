---
title: "prunehistory(8)"
name: "prunehistory"
section: "8"
letter: "p"
url: "/docs/linux/man/8-prunehistory/"
description: "prunehistory – Remove tokens from Usenet history file"
---

<p>prunehistory – Remove tokens from Usenet history file</p> <h2>SYNOPSIS</h2>
<pre><code>prunehistory [-p] [-f filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>prunehistory</b> modifies a <a href="/docs/linux/man/5-history/">history</a>(5)-format text file to &quot;remove&quot; a set of tokens from it. The tokens are removed by overwriting them with spaces, so that the size and position of any following entries does not change. This has an effect similar to expiring the article, in that it is still mentioned in the history database but cannot be retrieved.</p>
<p><b>prunehistory</b> reads the standard input. The input is taken as a set of lines. Blank lines and lines starting with a number sign (&quot;#&quot;) are ignored. All other lines should consist of a message-ID followed by zero or more other fields (which are ignored). The message-ID is used as the <i>dbz</i> key to get an offset into the text file. Since <b>innd</b> only appends to the text file, <b>prunehistory</b> does not need to have any interaction with it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd><b>prunehistory</b> will normally complain about lines that do not follow the correct format. If the <b>-p</b> flag is used, then the program will silently print any invalid lines on its standard output. (Blank lines and comment lines are also passed through.)</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>The default name of the <i>history</i> file is <i>pathdb</i>/history; to specify a different name, use the <b>-f</b> flag.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), libinn_dbz(3).</p>
