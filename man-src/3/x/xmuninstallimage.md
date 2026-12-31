---
title: "xmuninstallimage(3)"
name: "xmuninstallimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmuninstallimage/"
description: "XmUninstallImage – A pixmap caching function that removes an image from the image cache \"XmUninstallImage\" \"pixmaps\""
---

<p><b>XmUninstallImage</b> – A pixmap caching function that removes an image from the image cache &quot;XmUninstallImage&quot; &quot;pixmaps&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmUninstallImage(
XImage * image);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmUninstallImage</b> removes an image from the image cache.</p>
<dl> 
<dt><i>image</i></dt> 
<dd>Points to the image structure given to the XmInstallImage() routine</dd>
</dl> <h2>RETURN</h2>
<p>Returns True when successful; returns False if the <i>image</i> is NULL, or if it cannot be found to be uninstalled.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xminstallimage/">XmInstallImage</a></b>(3), <b><a href="/docs/linux/man/3-xmgetpixmap/">XmGetPixmap</a></b>(3), and <b><a href="/docs/linux/man/3-xmdestroypixmap/">XmDestroyPixmap</a></b>(3).</p>
