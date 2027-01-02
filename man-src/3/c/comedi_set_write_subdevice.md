---
title: "comedi_set_write_subdevice(3)"
name: "comedi_set_write_subdevice"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_set_write_subdevice/"
description: "comedi_set_write_subdevice – set streaming output subdevice"
---

<p>comedi_set_write_subdevice – set streaming output subdevice</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_set_write_subdevice(comedi_t * device, unsigned int subdevice);</code></pre><h2>STATUS</h2>
<p>Works for Linux &quot;in-tree&quot; Comedi since kernel version 3.19.</p> <h2>DESCRIPTION</h2>
<p>The function <b>comedi_set_write_subdevice</b> sets <i>subdevice</i> as the current “write” subdevice if the subdevice supports streaming output commands.</p>
<p>No action is performed if <i>subdevice</i> is already the current “write” subdevice.</p>
<p>Changes are local to the <i>open file description</i> for this <i>device</i> and have no effect on other open file descriptions for the underlying device node.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned.</p> <h2>AUTHORS</h2>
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
