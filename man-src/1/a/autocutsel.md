---
title: "autocutsel(1)"
name: "autocutsel"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autocutsel/"
description: "autocutsel – keep the X clipboard and the cutbuffer in sync"
---

<p>autocutsel – keep the X clipboard and the cutbuffer in sync</p> <h2>SYNOPSIS</h2>
<pre><code>autocutsel [-selection selection_name] [-cutbuffer number] [-debug] [-verbose] [-fork] [-pause milliseconds] [-buttonup]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>autocutsel</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>autocutsel</b> tracks changes in the server's cutbuffer and clipboard selection. When the clipboard is changed, it updates the cutbuffer. When the cutbuffer is changed, it owns the clipboard selection. The cutbuffer and clipboard selection are always synchronized. Since the VNC client synchronizes the Windows' clipboard and the server's cutbuffer, all three &quot;clipboards&quot; are always kept synchronized. When you copy some text in Windows, the cutbuffer and the clipboard selection are updated. When you copy text on the server using either the cutbuffer or the clipboard selection, the Windows's clipboard is always updated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-selection, -select, -sel, -s {CLIPBOARD|PRIMARY}</b></dt> 
<dd>Specify which selection to use. Default is CLIPBOARD.  </dd> 
<dt><b>-cutbuffer &lt;number&gt;</b></dt> 
<dd>(Details of this parameter unknown.)  </dd> 
<dt><b>-debug, -d</b></dt> 
<dd>Run with debugging mode.  </dd> 
<dt><b>-verbose, -v</b></dt> 
<dd>Be more verbose. Reports the version and announces synchronizations.  </dd> 
<dt><b>-fork, -f</b></dt> 
<dd>Run as a daemon program in the background. This is recommended when used from an X startup script.  </dd> 
<dt><b>-pause, -p &lt;milliseconds&gt;</b></dt> 
<dd>Wait some milliseconds before owning the selection.  </dd> 
<dt><b>-buttonup</b></dt> 
<dd>Get the selection only when the button 1 is not pressed. This may help with OpenOffice Writer.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Elmar S. Heeb &lt;elmar@heebs.ch&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
