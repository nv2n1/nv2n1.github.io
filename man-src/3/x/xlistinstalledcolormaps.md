---
title: "xlistinstalledcolormaps(3)"
name: "xlistinstalledcolormaps"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xlistinstalledcolormaps/"
description: "XInstallColormap, XUninstallColormap, XListInstalledColormaps – control colormaps"
---

<p>XInstallColormap, XUninstallColormap, XListInstalledColormaps – control colormaps</p> <h2>SYNTAX</h2>
<p>int XInstallColormap(Display *<i>display</i>, Colormap <i>colormap</i>);</p>
<p>int XUninstallColormap(Display *<i>display</i>, Colormap <i>colormap</i>);</p>
<p>Colormap *XListInstalledColormaps(Display *<i>display</i>, Window <i>w</i>, int *<i>num_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>num_return</i></dt> 
<dd>Returns the number of currently installed colormaps.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window that determines the screen.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XInstallColormap</b> function installs the specified colormap for its associated screen. All windows associated with this colormap immediately display with true colors. You associated the windows with this colormap when you created them by calling <b>XCreateWindow</b>, <b>XCreateSimpleWindow</b>, <b>XChangeWindowAttributes</b>, or <b>XSetWindowColormap</b>.</p>
<p>If the specified colormap is not already an installed colormap, the X server generates a <b>ColormapNotify</b> event on each window that has that colormap. In addition, for every other colormap that is installed as a result of a call to <b>XInstallColormap</b>, the X server generates a <b>ColormapNotify</b> event on each window that has that colormap.</p>
<p><b>XInstallColormap</b> can generate a <b>BadColor</b> error.</p>
<p>The <b>XUninstallColormap</b> function removes the specified colormap from the required list for its screen. As a result, the specified colormap might be uninstalled, and the X server might implicitly install or uninstall additional colormaps. Which colormaps get installed or uninstalled is server dependent except that the required list must remain installed.</p>
<p>If the specified colormap becomes uninstalled, the X server generates a <b>ColormapNotify</b> event on each window that has that colormap. In addition, for every other colormap that is installed or uninstalled as a result of a call to <b>XUninstallColormap</b>, the X server generates a <b>ColormapNotify</b> event on each window that has that colormap.</p>
<p><b>XUninstallColormap</b> can generate a <b>BadColor</b> error.</p>
<p>The <b>XListInstalledColormaps</b> function returns a list of the currently installed colormaps for the screen of the specified window. The order of the colormaps in the list is not significant and is no explicit indication of the required list. When the allocated list is no longer needed, free it by using <b>XFree</b>.</p>
<p><b>XListInstalledColormaps</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
