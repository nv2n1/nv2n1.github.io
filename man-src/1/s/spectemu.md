---
title: "spectemu(1)"
name: "spectemu"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spectemu/"
description: "xspect, vgaspect – ZX Spectrum emulator"
---

<p>xspect, vgaspect – ZX Spectrum emulator</p> <h2>SYNOPSIS</h2>
<p>xspect [options] [[filetype] filename]</p><p>vgaspect [options] [[filetype] filename]</p><h2>DESCRIPTION</h2>
<p>Spectemu is a 48k Sinclair ZX Spectrum emulator for Linux and other UNIX operating systems.</p>
<p>The program <i>xspect</i> can be started in X11, and opens up a window to display the screen of the Spectrum. Do not start <i>xspect</i> in the background, because it uses the terminal to read filenames, and to print information on the state of the emulator.</p>
<p>The <i>vgaspect</i> program can only be started on a Linux console, and uses the SVGALIB library. On non linux systems this program is not available.</p> <h2>OPERANDS</h2>
<p>For both <i>xspect</i> and <i>vgaspect</i> a snapshot file or a tape file can be specified on the command line. The file can have the extension <i>.z80</i> , <i>.sna</i> , <i>.tap</i> or <i>.tzx</i> (the extension can be ommitted).</p>
<p>The option <i>-help</i> displays a list of available options. For a more complete list, and description see the file README.</p>
<p>For <i>xspect</i> The following options also have meaning:</p>
<dl> 
<dt><b>-display DISPLAYNAME</b></dt> 
<dd>Open the window on DISPLAYNAME instead of the default</dd> 
<dt><b>-name WINDOWNAME</b></dt> 
<dd>Change the title of the window to WINDOWNAME</dd>
</dl> <h2>KEYS</h2>
<p>You can press Ctrl-H to get help on what keys to use.</p>
<p>For more information on the features available in Spectemu see the file README distributed with the emulator.</p> <h2>SEE ALSO</h2>
<p>tapeout(1)</p>
<p>http://www.inf.bme.hu/~mszeredi/spectemu/spectemu.html</p> <h2>BUGS</h2>
<p>I try to keep nasty bugs like &quot;Segmentation Fault&quot; out of Spectemu, so if you notice one, STEP ON IT! There are some cuter and gentler bugs, which are kept in Spectemu to amuse the user (see TODO).</p> <h2>AUTHOR</h2>
<p>Miklos Szeredi (EMAIL: mszeredi@inf.bme.hu)</p>
<p>Spectemu is copyright (C) 1996-1998 Miklos Szeredi</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. See the file COPYING.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
