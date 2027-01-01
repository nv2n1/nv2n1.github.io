---
title: "m17nGUI(3)"
name: "m17ngui"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ngui/"
description: "m17nGUI_-_GUI – – API provided by libm17n-gui.so"
---

<p>m17nGUI_-_GUI – - API provided by libm17n-gui.so</p>

 <h2>SYNOPSIS</h2>
<h3>Modules</h3><p>Frame A frame is an object corresponding to the graphic device. Font Fontset A fontset is an object that maps a character to fonts. Face A face is an object to control appearance of M-text. Drawing Drawing M-texts on a window. Input Method (GUI) Input method support on window systems.</p><h2>Detailed Description</h2>
<p>API provided by libm17n-gui.so</p>

<p>GUI support for a window system.</p>
<p>This section defines the m17n GUI API concerning M-text drawing and inputting under a window system.</p>
<p>All the definitions here are independent of window systems. An actual library file, however, can depend on a specific window system. For instance, the library file m17n-X.so is an example of implementation of the m17n GUI API for the X Window System.</p>
<p>Actually the GUI API is mainly for toolkit libraries or to implement XOM, not for direct use from application programs.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
