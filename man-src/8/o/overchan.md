---
title: "overchan(8)"
name: "overchan"
section: "8"
letter: "o"
url: "/docs/linux/man/8-overchan/"
description: "overchan – Batch update the INN overview database"
---

<p>overchan – Batch update the INN overview database</p> <h2>SYNOPSIS</h2>
<pre><code>overchan [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>overchan</b> reads overview data from the specified files or from standard input if no files are specified, and writes that data into the INN overview database. (The file &quot;-&quot; means to read data from standard input as well.)</p>
<p>Normally, overview data is stored by <b>innd</b> for articles as they're accepted. For performance, however, it's sometimes useful to have overview data written by a separate process. To do this, set <i>useoverchan</i> to true in <i>inn.conf</i> to tell <b>innd</b> to not write overview data directly and then add an <b>overchan</b> channel in <i>newsfeeds</i>:</p>

<pre>    overview!:*:Tc,WnteO:&lt;pathbin&gt;/overchan
</pre>
<p>where &lt;pathbin&gt; is <i>pathbin</i> in <i>inn.conf</i>. Additionally, <b>overchan</b> can be used to bulk-load overview data from appropriately formatted batch files (such as overflow files from an <b>overchan</b> channel).</p>
<p>Each line of input should have the following format:</p>

<pre>    &lt;token&gt; &lt;arrived&gt; &lt;expires&gt; &lt;data&gt;
</pre>
<p>where &lt;token&gt; is the storage API token of the article in textual form (surrounded by &quot;@&quot; characters), &lt;arrived&gt; is the arrival timestamp of the article in seconds since epoch, &lt;expires&gt; is the expiration time of the article in seconds since epoch or 0 if there is none, and &lt;data&gt; is the tab-separated overview data. Each of these fields must be separated by a single space.</p> <h2>HISTORY</h2>
<p>Written by Rob Robertson &lt;rob@violet.berkeley.edu&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Man page rewritten in POD by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5)</p>
