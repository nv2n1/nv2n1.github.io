---
title: "writelog(8)"
name: "writelog"
section: "8"
letter: "w"
url: "/docs/linux/man/8-writelog/"
description: "writelog – Write or mail a log entry"
---

<p>writelog – Write or mail a log entry</p> <h2>SYNOPSIS</h2>
<pre><code>writelog name text</code></pre><h2>DESCRIPTION</h2>
<p>The <b>writelog</b> script is used to write a log entry or send it as mail.</p>
<p>The <i>name</i> parameter specifies the name of the log file where the entry should be written. If it is the word &quot;mail&quot;, then the entry is sent as the subject of a mail to the newsmaster address specified with <b>--with-news-master</b> at configure time (the default address is &quot;usenet&quot;).</p>
<p>If <i>name</i> is &quot;/dev/null&quot;, the script does nothing and exits.</p>
<p>The data that is written to a log file consists of the <i>text</i> given on the command line, followed by standard input indented by four spaces. When sent by mail, the subject is <i>text</i> and the body is standard input without indentation.</p>
<p>shlock(8) is used to avoid simultaneous updates to a single log file.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/8-innstat/">innstat</a>(8), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8), <a href="/docs/linux/man/5-newslog/">newslog</a>(5), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/8-scanlogs/">scanlogs</a>(8).</p>
