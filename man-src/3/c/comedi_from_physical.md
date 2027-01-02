---
title: "comedi_from_physical(3)"
name: "comedi_from_physical"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_from_physical/"
description: "comedi_from_physical – convert physical units to sample using calibration data"
---

<p>comedi_from_physical – convert physical units to sample using calibration data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
lsampl_t comedi_from_physical(double data, const comedi_polynomial_t * conversion_polynomial);</code></pre><h2>DESCRIPTION</h2>
<p>Converts <i>data</i> given in physical units into Comedi's integer sample values (<b>lsampl_t</b>, between 0 and maxdata — see <b>comedi_get_maxdata</b>). The <i>conversion_polynomial</i> parameter is obtained from either <b>comedi_get_hardcal_converter</b> or <b>comedi_get_softcal_converter</b>. The allows non linear and board specific correction. The result will be rounded using the C library's current rounding direction. No range checking of the input <i>data</i> is performed. It is up to you to ensure your data is within the limits of the output range you are using.</p> <h2>RETURN VALUE</h2>
<p>Comedi sample value corresponding to input physical value.</p> <h2>AUTHORS</h2>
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
