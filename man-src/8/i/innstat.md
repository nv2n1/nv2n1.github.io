---
title: "innstat(8)"
name: "innstat"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innstat/"
description: "innstat – Print snapshot of INN system"
---

<p>innstat – Print snapshot of INN system</p> <h2>SYNOPSIS</h2>
<pre><code>innstat</code></pre><h2>DESCRIPTION</h2>
<p>The <b>innstat</b> script prints a snapshot of the INN system. It is notably run by <b>news.daily</b>, which integrates its output in daily Usenet reports.</p>
<p><b>innstat</b> displays the following information:</p>
<ul> <li>the operating mode of the server, as returned by &quot;ctlinnd mode&quot;;</li> <li>the disk usage of several directories: <i>patharticles</i>, <i>pathdb</i>, <i>pathetc</i>, <i>pathincoming</i>, <i>pathlog</i>, <i>pathoutgoing</i>, <i>pathoverview</i>, and <i>pathtmp</i>. If used, the disk usage of the <i>patharchive</i> and <i>pathhttp</i> directories are also reported;</li> <li>the overview buffer usage, if using the buffindexed overview;</li> <li>the size of all batch files in <i>pathoutgoing</i>;</li> <li>the size of the <i>errlog</i>, <i>news</i>, <i>news.crit</i>, <i>news.err</i>, and <i>news.notice</i> log files in <i>pathlog</i>;</li> <li>the size of all lock files in <i>pathrun</i>;</li> <li>the current open connections from remote servers to <b>innd</b>.</li>
</ul> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-inndf/">inndf</a>(8), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), <a href="/docs/linux/man/5-newslog/">newslog</a>(5).</p>
