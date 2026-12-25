---
title: "notifier(7)"
name: "notifier"
section: "7"
letter: "n"
url: "/docs/linux/man/7-notifier/"
description: "notifier – cups notification interface"
---

<p>notifier – cups notification interface</p> <h2>SYNOPSIS</h2>
<pre><code>notifier recipient [ user-data ]</code></pre><h2>DESCRIPTION</h2>
<p>The CUPS notifier interface provides a standard method for adding support for new event notification methods to CUPS. Each notifier delivers one or more IPP events from the standard input to the specified recipient.</p>
<p>Notifiers <b>MUST</b> read IPP messages from the standard input using the <b>ippNew</b>() and <b>ippReadFile</b>() functions and exit on error. Notifiers are encouraged to exit after a suitable period of inactivity, however they may exit after reading the first message or stay running until an error is seen. Notifiers inherit the environment and can use the logging mechanism documented in <b><a href="/docs/linux/man/7-filter/">filter</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b><a href="/docs/linux/man/7-filter/">filter</a></b>(7), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
