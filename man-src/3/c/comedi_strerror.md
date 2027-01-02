---
title: "comedi_strerror(3)"
name: "comedi_strerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_strerror/"
description: "comedi_strerror – return string describing Comedilib error code"
---

<p>comedi_strerror – return string describing Comedilib error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
const char * comedi_strerror(int errnum);</code></pre><h2>DESCRIPTION</h2>
<p>When a Comedilib function fails, it usually returns -1 or <b>NULL</b>, depending on the return type. An internal library variable stores an error number, which can be retrieved with <b>comedi_errno</b>. This error number can be converted to a human-readable form by the functions <b>comedi_perror</b> or <b>comedi_strerror</b>.</p>
<p>These functions are intended to mimic the behavior of the standard C library functions <b>perror</b>, <b>strerror</b>, and <i>errno</i>. In particular, Comedilib functions sometimes return an error that is generated inside the C library; the comedi error message in this case is the same as the C library.</p>
<p>The function <b>comedi_strerror</b> returns a pointer to a character string describing the Comedilib error <i>errnum</i>. The returned string may be modified by a subsequent call to a <b>strerr</b> or <b>perror</b> function (either the libc or Comedilib versions). An unrecognized error number will return a pointer to the string “undefined error”, or similar.</p> <h2>AUTHORS</h2>
<p><b>David Schleef</b> &lt;ds@schleef.org&gt;</p>
<p>Author.</p>
<p><b>Frank Mori Hess</b> &lt;fmhess@users.sourceforge.net&gt;</p>
<p>Author.</p>
<p><b>Herman Bruyninckx</b> &lt;Herman.Bruyninckx@mech.kuleuven.ac.be&gt;</p>
<p>Author.</p>
<p><b>Bernd Porr</b> &lt;tech@linux-usb-daq.co.uk&gt;</p>
<p>Author.</p>
<p><b>Ian Abbott</b> &lt;abbotti@mev.co.uk&gt;</p>
<p>Author.</p>
<p><b>Éric Piel</b> &lt;piel@delmic.com&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998-2003 David Schleef <br/> Copyright © 2001-2003, 2005, 2008 Frank Mori Hess <br/> Copyright © 2002-2003 Herman Bruyninckx <br/> Copyright © 2012 Bernd Porr <br/> Copyright © 2012 Ian Abbott <br/> Copyright © 2012, 2015 Éric Piel <br/>
</p>
<p>This document is part of Comedilib. In the context of this document, the term &quot;source code&quot; as defined by the license is interpreted as the XML source.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, version 2.1 of the License.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA.</p>
