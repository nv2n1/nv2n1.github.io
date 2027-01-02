---
title: "comedi_dio_read(3)"
name: "comedi_dio_read"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_dio_read/"
description: "comedi_dio_read – read single bit from digital channel"
---

<p>comedi_dio_read – read single bit from digital channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_dio_read(comedi_t * device, unsigned int subdevice, unsigned int channel, unsigned int * bit);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>comedi_dio_read</b> reads the channel <i>channel</i> belonging to the subdevice <i>subdevice</i> of device <i>device</i>. The data value that is read is stored in the *<i>bit</i>. This function is equivalent to:</p>
 <pre>comedi_data_read(device, subdevice, channel, 0, 0, bit);</pre> <p>This function does not require a digital subdevice or a subdevice with a maximum data value of 1 to work properly.</p>
<p>If you wish to read multiple digital channels at once, it is more efficient to use <b>comedi_dio_bitfield2</b> than to call this function multiple times.</p> <h2>RETURN VALUE</h2>
<p>Return values and errors are the same as <b>comedi_data_read</b>.</p> <h2>AUTHORS</h2>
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
