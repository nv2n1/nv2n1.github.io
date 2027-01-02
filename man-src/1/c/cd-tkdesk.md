---
title: "cd-tkdesk(1)"
name: "cd-tkdesk"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-tkdesk/"
description: "cd-tkdesk – change directory of TkDesk's current file browser or list window"
---

<p>cd-tkdesk – change directory of TkDesk's current file browser or list window</p> <h2>SYNOPSIS</h2>
<pre><code>cd-tkdesk [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p>If invoked with no argument, cd-tkdesk returns the path of the directory currently displayed in TkDesk's active window. The active window is the file browser or list window that the mouse pointer was last in.</p>
<p>If <i>directory</i> is given to cd-tkdesk, it will change the directory of TkDesk's currently active window to its value.</p>
<p>Cd-tkdesk communicates with TkDesk through a TCP/IP server that needs to be started from within TkDesk using the menu entry &quot;TkDesk Server&quot; from TkDesk's &quot;Options&quot; menu.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>directory</i></dt> 
<dd>The directory the currently active window of TkDesk should switch to.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>tkdeskclient</dt> 
<dd>Usually in &quot;/usr/local/bin&quot;, this program is used to perform the actual communication with TkDesk.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tkdesk(1), ed-tkdesk(1), od-tkdesk(1)</p> <h2>AUTHOR</h2>
<p>Christian Bolik (Christian.Bolik@mainz.netsurf.de)</p>
