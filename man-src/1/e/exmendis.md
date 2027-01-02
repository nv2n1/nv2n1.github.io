---
title: "exmendis(1)"
name: "exmendis"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exmendis/"
description: "exmenen, exmendis – enable or disable extra menus for GNOME, KDE and other XDG menu-spec compliant desktops"
---

<p>exmenen, exmendis – enable or disable extra menus for GNOME, KDE and other XDG menu-spec compliant desktops</p> <h2>SYNOPSIS</h2>
<p>exmenen (--system | --local) [ module ]</p><p>exmendis (--system | --local) [ module ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>exmenen</b> and <b>exmendis</b> commands.</p>
<p><b>exmenen</b> is a script that enables the specified extra applications menu on either a system, or per-user basis. It does this by creating symlinks within <b>/etc/xdg/menus/applications-merged/</b> (system wide), or <b>${XDG_CONFIG_HOME}/menus/applications-merged/</b> (per-user). If the XDG_CONFIG_HOME environment variable is unset, its default is taken to be ${HOME}/.config .</p>
<p>Likewise, <b>exmendis</b> disables an extra applications menu by removing those symlinks. It is not an error to enable a menu which is already enabled, or to disable one which is already disabled.</p> <h2>EXAMPLES</h2>
<p><b>exmendis --system electronics</b>
<br/>
<b>exmenen --local electronics</b></p>
<p>Disables the system wide extra <b>electronics</b> menu, enables it for the current user.</p> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/extra-xdg-menus</b></dt> 
<dd>Directory with .menu files defining the available extra modules.</dd> 
<dt><b>/etc/xdg/menus/applications-merged</b></dt> 
<dd>Directory with links to the files in <b>extra-xdg-menus</b> for system-wide enabled extra menus.</dd> 
<dt><b>${XDG_CONFIG_HOME}/menus/applications-merged</b></dt> 
<dd>Directory with links to the files in <b>extra-xdg-menus</b> for per-user enabled extra menus. If XDG_CONFIG_HOME is unset, the directory used will be <b>${HOME}/.config/menus/applications-merged</b>  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Peter Clifton &lt;pcjc2@cam.ac.uk&gt; for the Debian GNU/Linux distribution, as it is a Debian-specific script with the package.</p>
<p>exmenen, exmendis and this manpage were derived from scripts and documentation written by Daniel Stone for the apache2 Debian package.</p>
