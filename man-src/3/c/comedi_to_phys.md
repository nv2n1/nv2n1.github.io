---
title: "comedi_to_phys(3)"
name: "comedi_to_phys"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_to_phys/"
description: "comedi_to_phys – convert sample to physical units"
---

<p>comedi_to_phys – convert sample to physical units</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
double comedi_to_phys(lsampl_t data, comedi_range * range, lsampl_t maxdata);</code></pre><h2>DESCRIPTION</h2>
<p>Converts parameter <i>data</i> given in sample values (<b>lsampl_t</b>, between 0 and <i>maxdata</i>) into physical units (<b>double</b>). The parameter <i>range</i> represents the conversion information to use, and the parameter <i>maxdata</i> represents the maximum possible data value for the channel that the data was read. The mapping between physical units is linear and assumes ideal converter characteristics.</p>
<p>Conversion of endpoint sample values, that is, sample values equal to 0 or <i>maxdata</i>, is affected by the Comedilib out-of-range behavior (see function <b>comedi_set_global_oor_behavior</b>). If the out-of-range behavior is set to <b>COMEDI_OOR_NAN</b>, endpoint values are converted to <b>NAN</b>. If the out-of-range behavior is set to <b>COMEDI_OOR_NUMBER</b>, the endpoint values are converted similarly to other values.</p>
<p>If there is an error, <b>NAN</b> is returned.</p> <h2>AUTHORS</h2>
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
