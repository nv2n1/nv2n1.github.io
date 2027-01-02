---
title: "comedi_data_read(3)"
name: "comedi_data_read"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_data_read/"
description: "comedi_data_read – read single sample from channel"
---

<p>comedi_data_read – read single sample from channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_data_read(comedi_t * device, unsigned int subdevice, unsigned int channel, unsigned int range, unsigned int aref, lsampl_t * data);</code></pre><h2>DESCRIPTION</h2>
<p>Reads a single sample on the channel specified by the Comedi device <i>device</i>, the subdevice <i>subdevice</i>, and the channel <i>channel</i>. For the A/D conversion (if appropriate), the device is configured to use range specification <i>range</i> and (if appropriate) analog reference type <i>aref</i>. Analog reference types that are not supported by the device are silently ignored.</p>
<p>The function <b>comedi_data_read</b> reads one data value from the specified channel and stores the value in *<i>data</i>.</p>
<p>WARNING: <b>comedi_data_read</b> does not do any pausing to allow multiplexed analog inputs to settle before starting an analog to digital conversion. If you are switching between different channels and need to allow your analog input to settle for an accurate reading, use <b>comedi_data_read_delayed</b>, or set the input channel at an earlier time with <b>comedi_data_read_hint</b>.</p>
<p>Data values returned by this function are unsigned integers less than or equal to the maximum sample value of the channel, which can be determined using the function <b>comedi_get_maxdata</b>. Conversion of data values to physical units can be performed by the functions <b>comedi_to_phys</b> (linear conversion) or <b>comedi_to_physical</b> (non-linear polynomial conversion).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>comedi_data_read</b> returns 1 (the number of samples read). If there is an error, -1 is returned.</p> <h2>AUTHORS</h2>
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
