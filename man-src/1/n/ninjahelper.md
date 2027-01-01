---

title: "ninjahelper(1)"
name: "ninjahelper"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ninjahelper/"
description: "NINJAHELPER – A menu driven curses-based interface to walk you through backupninja configuration."
---

<p>NINJAHELPER – A menu driven curses-based interface to walk you through backupninja configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>ninjahelper</code></pre><h2>DESCRIPTION</h2>
<p><b>Ninjahelper</b> is an helper script to walk you through configuration of the backup tasks for backupninja. It is a curses based &quot;wizard&quot; with an intuitive menu-driven interface.</p> <h2>ADDING NEW HELPERS</h2>
<p>To add an additional 'wizard' to ninjahelper, follow these steps:</p>
<dl> 
<dt>(1)</dt> 
<dd>create a file in the handlers directory (eg. /usr/share/backupninja) using the .helper extension. For example, if you wish to create a helper for the handler &quot;blue&quot;, create the file /usr/share/backupninja/blue.helper.</dd> 
<dt>(2)</dt> 
<dd>next, add your helper to the global HELPERS variable and define the main function for your helper (the function name is always &lt;helper&gt;_wizard). To use the blue.helper as an example: HELPERS=&quot;$HELPERS blue:description_of_this_helper&quot; <br/> blue_wizard() { <br/> ... do work here ... <br/> }</dd> 
<dt>(3)</dt> 
<dd>look at the existing helpers to see how they are written. Try to re-use functions, such as the dialog functions that are defined in easydialog.sh.</dd> 
<dt>(4)</dt> 
<dd>test, re-test, and test again. Try to break the helper by going backwards, try to think like someone who has no idea how to configure your handler would think, try to make your helper as simple as possible. Walk like a cat, become your shadow, don't let your senses betray you.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-backupninja/">backupninja</a></b>(1), <b><a href="/docs/linux/man/5-backupninja-conf/">backupninja.conf</a></b>(5), <b><a href="/docs/linux/man/5-backup-d/">backup.d</a></b>(5),</p> <h2>AUTHOR</h2>
<p>BACKUPNINJA was written by the riseup.net collective.</p>
