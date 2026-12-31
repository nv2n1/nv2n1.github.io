---
title: "cvtbatch(8)"
name: "cvtbatch"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvtbatch/"
description: "cvtbatch – Convert Usenet batch files to INN format"
---

<p>cvtbatch – Convert Usenet batch files to INN format</p> <h2>SYNOPSIS</h2>
<pre><code>cvtbatch [-w items]</code></pre><h2>DESCRIPTION</h2>
<p><b>cvtbatch</b> reads standard input as a sequence of lines, converts each line, and writes it to standard output. It is used to convert simple batch files that contain just the storage API token of an article to INN batch files that contain additional information about each article.</p>
<p>Each line is taken as a storage API token indicating a Usenet article. Only the first word of each line is parsed; anything following whitespace is ignored. Lines not starting with a valid token are also silently ignored.</p>
<p>If the input file consists of a series of message-IDs, then use <b>grephistory</b> with the <b>-s</b> flag piped into <b>cvtbatch</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>items</i></dt> 
<dd>The <b>-w</b> flag specifies how each output line should be written. The items for this flag should be chosen from the &quot;W&quot; flag items as specified in <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5). They may be chosen from the following set:  <pre>    b    Size of the article in bytes.
    f    Storage API token of the article (same as &quot;n&quot;).
    m    Article message-ID.
    n    Storage API token of the article.
    t    Arrival time of the article as seconds since epoch.
    </pre> <p>The default is &quot;nm&quot;, that is to say the storage API token followed by the message-ID of the article.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grephistory/">grephistory</a>(1), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5).</p>
