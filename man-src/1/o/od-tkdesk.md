---
title: "od-tkdesk(1)"
name: "od-tkdesk"
section: "1"
letter: "o"
url: "/docs/linux/man/1-od-tkdesk/"
description: "od-tkdesk – remotely open a directory using TkDesk"
---

<p>od-tkdesk – remotely open a directory using TkDesk</p> <h2>SYNOPSIS</h2>
<pre><code>od-tkdesk [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p>If invoked with no argument, od-tkdesk will open a new TkDesk file browser or list window displaying the contents of the current working directory. Whether a browser or list window will be opened is determined by the menu entry &quot;Always In Browser&quot; in TkDesk's &quot;Options&quot; menu.</p>
<p>If <i>directory</i> is given to od-tkdesk, its contents will be displayed in a new TkDesk window.</p>
<p>Od-tkdesk communicates with TkDesk through a TCP/IP server that needs to be started from within TkDesk using the menu entry &quot;TkDesk Server&quot; from TkDesk's &quot;Options&quot; menu.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>directory</i></dt> 
<dd>The directory whose contents is to be displayed.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>tkdeskclient</dt> 
<dd>Usually in &quot;/usr/local/bin&quot;, this program is used to perform the actual communication with TkDesk.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tkdesk(1), cd-tkdesk(1), ed-tkdesk(1)</p> <h2>AUTHOR</h2>
<p>Christian Bolik (Christian.Bolik@mainz.netsurf.de)</p>
