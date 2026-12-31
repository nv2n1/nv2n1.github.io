---
title: "xmdestroypixmap(3)"
name: "xmdestroypixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdestroypixmap/"
description: "XmDestroyPixmap – A pixmap caching function that removes a pixmap from the pixmap cache \"XmDestroyPixmap\" \"pixmaps\""
---

<p><b>XmDestroyPixmap</b> – A pixmap caching function that removes a pixmap from the pixmap cache &quot;XmDestroyPixmap&quot; &quot;pixmaps&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmDestroyPixmap(
Screen * screen,
Pixmap pixmap);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDestroyPixmap</b> removes pixmaps that are no longer used. Pixmaps are completely freed only when there is no further reference to them.</p>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the display screen for which the pixmap was requested</dd> 
<dt><i>pixmap</i></dt> 
<dd>Specifies the pixmap to be destroyed</dd>
</dl> <h2>RETURN</h2>
<p>Returns True when successful; returns False if there is no matching screen and pixmap in the pixmap cache.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xminstallimage/">XmInstallImage</a></b>(3), <b><a href="/docs/linux/man/3-xmuninstallimage/">XmUninstallImage</a></b>(3), and <b><a href="/docs/linux/man/3-xmgetpixmap/">XmGetPixmap</a></b>(3).</p>
