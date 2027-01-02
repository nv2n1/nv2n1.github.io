---
title: "ed-tkdesk(1)"
name: "ed-tkdesk"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ed-tkdesk/"
description: "ed-tkdesk – edit a file using TkDesk's editor"
---

<p>ed-tkdesk – edit a file using TkDesk's editor</p> <h2>SYNOPSIS</h2>
<pre><code>ed-tkdesk [-q] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>If invoked with no argument, ed-tkdesk will open a new TkDesk editor window without loading any file into it.</p>
<p>If one or more <i>file</i> arguments are given to ed-tkdesk, they will be loaded into a new TkDesk editor window.</p>
<p>Ed-tkdesk communicates with TkDesk through a TCP/IP server that needs to be started from within TkDesk using the menu entry &quot;TkDesk Server&quot; from TkDesk's &quot;Options&quot; menu.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-q</dt> 
<dd>Load files in the background, i.e. don't wait until associated editor window is closed but return immediately.</dd> 
<dt><i>file</i></dt> 
<dd>The file that should be opened using TkDesk's editor.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>tkdeskclient</dt> 
<dd>Usually in &quot;/usr/local/bin&quot;, this program is used to perform the actual communication with TkDesk.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tkdesk(1), cd-tkdesk(1), od-tkdesk(1)</p> <h2>AUTHOR</h2>
<p>Christian Bolik (Christian.Bolik@mainz.netsurf.de)</p>
