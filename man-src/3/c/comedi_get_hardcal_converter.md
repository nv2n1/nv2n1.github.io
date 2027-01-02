---
title: "comedi_get_hardcal_converter(3)"
name: "comedi_get_hardcal_converter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_get_hardcal_converter/"
description: "comedi_get_hardcal_converter – get converter for hardware-calibrated subdevice"
---

<p>comedi_get_hardcal_converter – get converter for hardware-calibrated subdevice</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_get_hardcal_converter(comedi_t * device, unsigned subdevice, unsigned channel, unsigned range, enum comedi_conversion_direction direction, comedi_polynomial_t * converter);</code></pre><h2>STATUS</h2>
<p>alpha</p> <h2>DESCRIPTION</h2>
<p>The function <b>comedi_get_hardcal_converter</b> initializes the <b>comedi_polynomial_t</b> pointed to by <i>converter</i> so it can be passed to either <b>comedi_to_physical</b>, or <b>comedi_from_physical</b>. The result can be used to convert data from the specified <i>subdevice</i>, <i>channel</i>, and <i>range</i>. The <i>direction</i> parameter specifies whether <i>converter</i> will be passed to <b>comedi_to_physical</b> or <b>comedi_from_physical</b>.</p>
<p>This function initializes the <b>comedi_polynomial_t</b> pointed to by <i>converter</i> as a simple linear function with no calibration information, appropriate for boards which do their gain/offset/nonlinearity corrections in hardware. If your board needs calibration to be performed in software by the host computer, use <b>comedi_get_softcal_converter</b> instead. A subdevice will advertise the fact that it depends on a software calibration with the <b>SDF_SOFT_CALIBRATED</b> subdevice flag.</p>
<p>The result of this function will only depend on the <i>channel</i> parameter if either <b>comedi_range_is_chan_specific</b> or <b>comedi_maxdata_is_chan_specific</b> returns true for the specified <i>subdevice</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -1 on failure.</p> <h2>AUTHORS</h2>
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
