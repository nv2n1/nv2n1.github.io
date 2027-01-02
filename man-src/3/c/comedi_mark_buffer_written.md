---
title: "comedi_mark_buffer_written(3)"
name: "comedi_mark_buffer_written"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_mark_buffer_written/"
description: "comedi_mark_buffer_written – streaming buffer control"
---

<p>comedi_mark_buffer_written – streaming buffer control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_mark_buffer_written(comedi_t * device, unsigned int subdevice, unsigned int num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>comedi_mark_buffer_written</b> is used on a subdevice that has a Comedi output command in progress. It should only be used if you are using a <b>mmap</b> mapping to write data to Comedi's buffer (as opposed to calling <b>write</b> on the device file descriptor), since Comedi will automatically keep track of how many bytes have been transferred via <b>write</b> calls. This function is used to indicate that the next <i>num_bytes</i> bytes in the buffer are valid and may be sent to the device.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>comedi_mark_buffer_written</b> returns the number of bytes successfully marked as written. The return value may be less than the <i>num_bytes</i>. On failure, -1 is returned.</p> <h2>AUTHORS</h2>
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
