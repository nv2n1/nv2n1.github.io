---
title: "vcard2pal(1)"
name: "vcard2pal"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcard2pal/"
description: "vcard2pal – convert vcard contacts into a pal calendar file"
---

<p>vcard2pal – convert vcard contacts into a pal calendar file</p> <h2>SYNOPSIS</h2>
<pre><code>vcard2pal [filenames ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>vcard2pal</b> is a small <b>awk</b> script to convert vcard contacts into a calendar file for the <b>pal</b> calendar program.</p> <h2>USAGE</h2>
<p>Using <b>vcard2pal</b> is really simple, as it doesn't have any options.</p>
<p>You feed it some vcard formatted contacts either on stdin or give it the filenames of files which it should read and put the output of the script into a file which you then give to <b>pal</b>.</p>
<p>As <b>vcard2pal</b> needs no interactive input, you can also call it from <b>cron</b> or a makefile to always have an uptodate <b>pal</b> file generated from your contacts.</p> <h2>BUGS</h2>
<p>Please report bugs or fixes to Uli Martens &lt;uli@youam.net&gt;.</p> <h2>COPYING</h2>
<p><b>vcard2pal</b> is released under the example BSD license given in <i>http://www.debian.org/misc/bsd.license</i>. The full legalese can be found in <b>vcard2pal</b>.</p>
<p>The author is not responsible for any missed birthdays and subsequent family feuds, nor anything else.</p> <h2>AUTHOR</h2>
<p><b>vcard2pal</b> was written by Uli Martens. This manpage has been written by Uli Martens and Carsten Hey and is published under the same terms as <b>vcard2pal</b> itself.</p>
