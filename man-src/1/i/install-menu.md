---
title: "install-menu(1)"
name: "install-menu"
section: "1"
letter: "i"
url: "/docs/linux/man/1-install-menu/"
description: "install-menu – Process a menu method and generate the menu files for a window manager or a menu-aware application."
---

<p>install-menu – Process a menu method and generate the menu files for a window manager or a menu-aware application.</p> <h2>DESCRIPTION</h2>
<p><b>update-menus(1)</b> computes the list of menu entries and passes it in turn to the menu methods in <i>/etc/menu-methods/</i>. The task of a menu methods is to generate menus for a specific window manager. <b>install-menu</b> provides a generic and customizable way to do that. The documentation of the <b>install-menu</b> definition language is available in the Debian Menu manual, a local copy being available in <b>/usr/share/doc/menu/html.</b></p> <h2>SYNOPSIS</h2>
<p>install-menu [-vh] [--remove] &lt;menu-method&gt;</p><p>Read menu entries from stdin in update-menus --stdout format and generate menu files using the specified menu-method.</p><p>Normally used in menu method scripts as #! /usr/bin/install-menu.</p><h2>OPTIONS</h2>
<dl> 
<dt>-h,--help</dt> 
<dd>Show the help message and exit.</dd> 
<dt>--remove</dt> 
<dd>Remove the menu files instead of generating them.</dd> 
<dt>-v,--verbose</dt> 
<dd>Output messages about what the program is doing.</dd>
</dl> <h2>COPYING</h2>
<p><b>install-menu</b> is distributed under the term of the GNU General Public License version 2, or (at your option) any later version.</p> <h2>AUTHOR</h2>
<p>Written by Joost Witteveen &lt;joostje@debian.org&gt;. Now maintained by Bill Allombert &lt;ballombe@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>update-menus</b>(1), <b>menufile</b>(5), <b>/usr/share/doc/menu/html</b></p>
