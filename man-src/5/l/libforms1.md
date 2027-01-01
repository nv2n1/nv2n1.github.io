---
title: "libforms1(5)"
name: "libforms1"
section: "5"
letter: "l"
url: "/docs/linux/man/5-libforms1/"
description: "xforms – A GUI Toolkit for X Window Systems"
---

<p>xforms – A GUI Toolkit for X Window Systems</p> <h2>SYNOPSIS</h2>
<p>Forms Library for X (xforms) is a GUI toolkit and builder for the X Window Systems and runs on all major UNIX platforms as well as OpenVMS and OS2. Forms Library is too complex to be described in the "man" page format. Ask your system administrator for the location of the HTML, PDF or PostScript document or follow the links on the Forms Library's home page for an online version of the documentation.</p><h2>DESCRIPTION</h2>
<p><b>Forms Library</b> is a graphical user interface toolkit based on Xlib for X Window Systems. It comes with a rich set of objects such as buttons, browsers, sliders and menus integrated into an elegant event/object callback execution model that allows fast and easy construction of X applications. In addition, the library has support for image read and write, format conversion and simple image processing. The library consists of a flexible set of C-routines that can be used in C and C++ programs (As of this writing, perl, ada95, pascal, scheme and Fortran bindings to the <b>Forms Library</b> are in beta.)</p>
<p>The library is efficient and portable and runs on all major Unix platforms, including Sun, SGI, HP, DEC Alpha/OSF, IBM RS6000, Convex, Cray, Linux, FreeBSD, NetBSD, SCO, Unixware, OpenBSD , BSDi, DecSystem(mips)/Ultrix and others. Non-unix platforms include OpenVMS, OS/2, and Window/NT.</p>
<p>Bundled with the library is also a Form designer, <i>fdesign,</i> which can be used to build interaction forms in a WYSIWYG (what you see is what you get) way and to generate the corresponding C (or any of the binding languages) code for you. 50+ demos in source code are distributed with the library.</p> <h2>OPTIONS</h2>
<p>All programs written using the <b>Forms Library</b> recognize the following command line options</p>
<dl> 
<dt><b>-display</b><i> host:dpy</i></dt> 
<dd>specifies the server to connect to.</dd> 
<dt><b>-bw</b><i> borderwidth</i></dt> 
<dd>specifies the border width to use for built-in objects.</dd> 
<dt><b>-flversion</b></dt> 
<dd>prints the xforms version information.</dd> 
<dt><b>-visual</b><i> visualName</i></dt> 
<dd>requests a visual by name such as TrueColor etc. By default the <b>Forms Library</b> always selects the visual that has the most depth.</dd> 
<dt><b>-depth</b><i> depth</i></dt> 
<dd>requests a specific depth.</dd> 
<dt><b>-fldebug</b><i> level</i></dt> 
<dd>generates some info about the state of the <b>XForms.</b> where <i>level</i> is an integer between 1-5 and controls the amount of information to output. Depending on the options used when the <b>Forms Library</b> was built, a level more than 3 might not be available.</dd> 
<dt><b>-sync</b></dt> 
<dd>runs the application in synchronous mode with debug level set to 4.</dd> 
<dt><b>-private</b></dt> 
<dd>requests a private colormap for the application.</dd> 
<dt><b>-shared</b></dt> 
<dd>requests a shared colormap even if the application needs more colors than available. For those colors that can't be allocated in the shared colormap, substitutions are made so the closest matching color is used.</dd> 
<dt><b>-stdcmap</b></dt> 
<dd>requests a standard colormap.</dd> 
<dt><b>-name newname</b></dt> 
<dd>specifies the application name under which resources are to be obtained, rather than the default executable file name.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdesign(1L), fd2ps(1L)</p>
 <h2>AUTHOR</h2>
<p>Copyright (c) 1996-2002 T.C. Zhao, Mark Overmars and Steve Lamont <br/> Since 2002: GNU Lesser General Public License <br/> Maintainers: Jean-Marc Lasgouttes, Angus Leeming, Jens Thoms Toerring &lt;jt@toerring.de&gt;</p>
 <h2>HOME PAGE</h2>
<p>http://xforms-toolkit.org <br/> http://savannah.nongnu.org/projects/xforms/</p>
