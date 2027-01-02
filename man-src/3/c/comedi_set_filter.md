---
title: "comedi_set_filter(3)"
name: "comedi_set_filter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_set_filter/"
description: "comedi_set_filter – select a filter for a subdevice"
---

<p>comedi_set_filter – select a filter for a subdevice</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_set_filter(comedi_t * device, unsigned int subdevice, unsigned int channel, unsigned int filter);</code></pre><h2>STATUS</h2>
<p>alpha</p> <h2>DESCRIPTION</h2>
<p>This function selects a filter for a subdevice. For instance, a digital input subdevice may provide deglitching filters with varying cutoff frequencies. The filters are used to prevent high-frequency noise from causing unwanted transitions on the digital inputs. This function can tell the hardware which deglitching filter to use, or to use none at all.</p>
<p>The <i>filter</i> parameter selects which of the subdevice's filters to use, and is driver-dependant.</p>
<p>This function is only useable on subdevices that provide support for the <b>INSN_CONFIG_FILTER</b> configuration instruction.</p> <h2>RETURN VALUE</h2>
<p>0 on success, -1 on error.</p> <h2>AUTHORS</h2>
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
