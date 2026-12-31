---
title: "expirerm(8)"
name: "expirerm"
section: "8"
letter: "e"
url: "/docs/linux/man/8-expirerm/"
description: "expirerm – Remove articles that have been expired"
---

<p>expirerm – Remove articles that have been expired</p> <h2>SYNOPSIS</h2>
<pre><code>expirerm file</code></pre><h2>DESCRIPTION</h2>
<p><b>expirerm</b> is a script that removes a list of files. The specified <i>file</i> lists the files to be removed. It is usually created by <b>expire -z</b>. This file is sorted, and then fed into a pipeline responsible for doing the removal, normally <b>fastrm</b>. (You may want to edit <b>expirerm</b> to change the flags passed to <b>fastrm</b>.)</p>
<p>If there seemed to be a problem removing the files, then a mail is sent to the news administrator. If there were no problems, then <i>file</i> is renamed to <i>pathlog</i>/expire.list where it is kept (for safety) until the next time expiration is done.</p> <h2>HISTORY</h2>
<p>Written by Landon Curt Noll &lt;chongo@toad.com&gt; and Rich $alz &lt;rsalz@uunet.uu.net&gt;. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-expire/">expire</a>(8), <a href="/docs/linux/man/1-fastrm/">fastrm</a>(1), <a href="/docs/linux/man/5-newslog/">newslog</a>(5).</p>
