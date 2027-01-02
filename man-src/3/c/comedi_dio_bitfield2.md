---
title: "comedi_dio_bitfield2(3)"
name: "comedi_dio_bitfield2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_dio_bitfield2/"
description: "comedi_dio_bitfield2 – read/write multiple digital channels"
---

<p>comedi_dio_bitfield2 – read/write multiple digital channels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_dio_bitfield2(comedi_t * device, unsigned int subdevice, unsigned int write_mask, unsigned int * bits, unsigned int base_channel);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>comedi_dio_bitfield2</b> allows multiple channels to be read or written together on a digital input, output, or configurable digital I/O device. The parameter <i>write_mask</i> and the value pointed to by <i>bits</i> are interpreted as bit fields, with the least significant bit representing channel <i>base_channel</i>. For each bit in <i>write_mask</i> that is set to 1, the corresponding bit in *<i>bits</i> is written to the digital output channel. After writing all the output channels, each channel is read, and the result placed in the approprate bits in *<i>bits</i>. The result of reading an output channel is the last value written to the output channel.</p>
<p>All the channels might not be read or written at the exact same time. For example, the driver may need to sequentially write to several registers in order to set all the digital channels specified by the <i>write_mask</i> and <i>base_channel</i> parameters.</p> <h2>RETURN VALUE</h2>
<p>If successful, 0 is returned, otherwise -1.</p> <h2>AUTHORS</h2>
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
