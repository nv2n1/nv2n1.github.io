---
title: "comedi_set_other_source(3)"
name: "comedi_set_other_source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_set_other_source/"
description: "comedi_set_other_source – select source signal for something other than a gate or clock"
---

<p>comedi_set_other_source – select source signal for something other than a gate or clock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_set_other_source(comedi_t * device, unsigned int subdevice, unsigned int channel, unsigned int other, unsigned int source);</code></pre><h2>STATUS</h2>
<p>alpha</p> <h2>DESCRIPTION</h2>
<p>This function allows selection of a source signal for something on a subdevice other than a gate (which uses <b>comedi_set_gate_source</b>) or a clock (which uses <b>comedi_set_clock_source</b>). The <i>other</i> parameter selects which “other” we are configuring, and is driver-dependent. The <i>source</i> parameter selects the source we which to use for the “other”. If the subdevice does not support configuring its “other” sources on a per-channel basis, then the <i>channel</i> parameter will be ignored.</p>
<p>As an example, this function is used to select which PFI digital input channels should be used as the A/B/Z signals when running a counter on an NI M-Series board as a quadrature encoder. The <i>other</i> parameter selects either the A, B, or Z signal, and the <i>source</i> parameter is used to specify which PFI digital input channel the external A, B, or Z signal is physically connected to.</p>
<p>This function is only useable on subdevices that provide support for the <b>INSN_CONFIG_SET_OTHER_SRC</b> configuration instruction.</p> <h2>RETURN VALUE</h2>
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
