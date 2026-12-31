---

title: "winecfg-stable(1)"
name: "winecfg-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winecfg-stable/"
description: "winecfg – Wine Configuration Editor"
---

<p>winecfg – Wine Configuration Editor</p> <h2>SYNOPSIS</h2>
<pre><code>winecfg [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>winecfg</b> is the Wine configuration editor. It allows you to change several settings, such as DLL load order (native versus builtin), enable a virtual desktop, setup disk drives, and change the Wine audio driver, among others. Many of these settings can be made on a per application basis, for example, preferring native riched20.dll for wordpad.exe, but not for notepad.exe.</p>
<p>If no option is given launch the graphical version of <b>winecfg</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v </b>[<i>version</i>], <b>/v </b>[<i>version</i>]</dt> 
<dd>Set global Windows version to <i>version</i> and exit. If <i>version</i> is not specified, display the current global Windows version and exit.</dd> 
<dt><b>-?</b>, <b>/?</b></dt> 
<dd>Display help, valid versions for <i>version</i> and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>winecfg</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
