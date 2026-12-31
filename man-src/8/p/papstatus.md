---
title: "papstatus(8)"
name: "papstatus"
section: "8"
letter: "p"
url: "/docs/linux/man/8-papstatus/"
description: "papstatus – get the status of an AppleTalk-connected printer"
---

<p>papstatus – get the status of an AppleTalk-connected printer</p> <h2>Synopsis</h2>
<pre><code>papstatus [-d] [-p printer] [retrytime]</code></pre><h2>Description</h2>
<p><b>papstatus</b> is used to obtain the current status message from an AppleTalk connected printer. It uses the Printer Access Protocol (PAP) to obtain the status information.</p>
<p>If no printer is specified on the command line, <b>papstatus</b> looks for a file called <i>.paprc</i> in the current directory and reads it to obtain the name of a printer. The <i>.paprc</i> file should contain a single line of the form <i>object:type@zone</i> where each of <i>object</i>, <i>:type,</i> and <i>@zone</i> are optional. <i>type</i> and <i>zone</i> must be proceeded by `<i>:</i>’ and `<i>@</i>’ respectively. Blank lines and lines the begin with a `<i>#</i>’ are ignored. <i>type</i> and <i>zone</i> default to <i>LaserWriter</i> and the zone of the local host, respectively.</p> <h2>Options</h2>
<p><b>-d</b></p> <p>Turns on a debugging mode that prints some extra information to standard error.</p> <p><b>-p</b> <i>printer</i></p> <p>Get status from <i>printer</i> (do not consult any <i>.paprc</i> files to find a printer name). The syntax for <i>printer</i> is the same as discussed above for the <i>.paprc</i> file.</p> <p><i>retrytime</i></p> <p>Normally, <b>papstatus</b> only gets the status from the printer once. If <i>retrytime</i> is specified, the status is obtained repeatedly, with a sleep of <i>retrytime</i> seconds between inquiring the printer.</p> <h2>Files</h2>
<p><i>.paprc</i></p> <p>file that contains printer name</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/1-nbp/">nbp</a>(1), <a href="/docs/linux/man/1-pap/">pap</a>(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
