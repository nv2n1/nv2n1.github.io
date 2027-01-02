---
title: "impose(1)"
name: "impose"
section: "1"
letter: "i"
url: "/docs/linux/man/1-impose/"
description: "impose – impose is used for two-up printing of DSC complient postscript. It makes an effort to remove white space from the printout by probing the original postscript for the bounding box of the printed area. This..."
---

<p>impose – impose is used for two-up printing of DSC complient postscript. It makes an effort to remove white space from the printout by probing the original postscript for the bounding box of the printed area. This makes the output much more esthetic than does a simplistic layout of non-cropped original papers.</p> <h2>SYNOPSIS</h2>
<pre><code>impose [-help] [-letter] [-height h] [-width w] [-scale s ] [-noscale ] [-pages p ] [-xm x ] [-xrm x ] [-xlm x ] [-ym y ] [-gutter ] [-noglue ] [-bbox b1,b2,b3,b4 ] [-noevenodd ] [-evenbbox b1,b2,b3,b4 ] [-oddbbox b1,b2,b3,b4 ] [-lastbbox ] [-stdout ] [-rtl ] postscript.file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>impose</b>. Run it with '-help' to see description of options</p>
<p>This manual page was written for the Debian(TM) distribution because the original program does not have a manual page.</p> <h2>SEE ALSO</h2>
<p>bboxx (1), fixtd (1), psbl (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Yaroslav Halchenko &lt;debian@onerussian.com&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>AUTHOR</h2>
<p><b>Yaroslav Halchenko</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 Yaroslav Halchenko</p>
