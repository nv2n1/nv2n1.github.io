---
title: "ytnefprocess(1)"
name: "ytnefprocess"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ytnefprocess/"
description: "ytnefprocess – process TNEF MIME parts in standard input"
---

<p>ytnefprocess – process TNEF MIME parts in standard input</p> <h2>SYNOPSIS</h2>
<pre><code>ytnefprocess &lt; mailfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ytnefprocess</b> program.</p>
<p>This manual page was written for the Debian™ distribution because the original program does not have a manual page.</p>
<p><b>ytnefprocess</b> is a command line utility which allows processing of TNEF attachments (also known as <i>winmail.dat</i> attachments) contained in MIME parts read from standard input.</p>
<p>This can be useful to process messages from a mail reader which has no native TNEF support, but is able to pipe messages to other tools.</p>
<p>The TNEF attachments found are replaced by the attached files existing in the <i>winmail.dat</i> cointainer.</p> <h2>FILES</h2>
<dl> 
<dt>~/.ytnef/<i>pid</i></dt> 
<dd>Temporary directory for processing MIME parts of stdin.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Ricardo Mones</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
