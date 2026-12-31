---
title: "scanlogs(8)"
name: "scanlogs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scanlogs/"
description: "scanlogs – Summarize and rotate INN log files"
---

<p>scanlogs – Summarize and rotate INN log files</p> <h2>SYNOPSIS</h2>
<pre><code>scanlogs [norotate]</code></pre><h2>DESCRIPTION</h2>
<p><b>scanlogs</b> summarizes the information recorded in the INN log files which reside in the <i>pathlog</i> directory set in <i>inn.conf</i> (see <a href="/docs/linux/man/5-newslog/">newslog</a>(5) for further details about these log files). It is normally invoked by the <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8) script which performs daily server maintenance tasks.</p>
<p>It invokes &quot;ctlinnd flushlogs&quot; to close the news and error log files, rename them to add &quot;.old&quot; to the file names and open fresh news and error logs; the <i>active</i> file is also flushed to disk, along with the history database.</p>
<p>By default, <b>scanlogs</b> rotates and cleans out the logs. It keeps up to <i>logcycles</i> old compressed log files in <i>pathlog</i>/OLD (the <i>logcycles</i> parameter can be set in <i>inn.conf</i>). <b>scanlogs</b> also keeps archives of the <i>active</i> file in this directory.</p>
<p>It invokes <b>tally.control</b> if <i>newgroup.log</i> or <i>rmgroup.log</i> exists in <i>pathlog</i> (see the <i>control.log</i> entry of <a href="/docs/linux/man/5-newslog/">newslog</a>(5) for more information about that).</p>
<p><b>scanlogs</b> displays the first 50 lines of <i>errlog</i>, <i>news.err</i> and <i>news.crit</i>, if non-empty, and runs <b>innreport</b> to summarize the contents of <i>news</i>, <i>news.notice</i> and <i>perl-nocem.log</i>, and to update the <i>unwanted.log</i> file amongst other things (see more information about that in <a href="/docs/linux/man/8-innreport/">innreport</a>(8)).</p> <h2>OPTIONS</h2>
<p>Only one option is currently accepted:</p>
<dl> 
<dt><b>norotate</b></dt> 
<dd>Using this option disables the rotating and cleaning aspect of the log processing: the logs files are only scanned for information and no contents are altered. If <b>scanlogs</b> is invoked more than once a day, the <b>norotate</b> option should be used to prevent premature log cleaning.</dd>
</dl> <h2>FILES</h2>
<p>See <a href="/docs/linux/man/5-newslog/">newslog</a>(5) for the list of log files processed by <b>scanlogs</b>.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innreport/">innreport</a>(8), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), <a href="/docs/linux/man/5-newslog/">newslog</a>(5), shlock(8), <a href="/docs/linux/man/8-tally-control/">tally.control</a>(8).</p>
