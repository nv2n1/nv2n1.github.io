---
title: "comedi_digital_trigger_enable_edges(3)"
name: "comedi_digital_trigger_enable_edges"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_digital_trigger_enable_edges/"
description: "comedi_digital_trigger_enable_edges – set digital trigger edge detection"
---

<p>comedi_digital_trigger_enable_edges – set digital trigger edge detection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_digital_trigger_enable_edges(comedi_t * device, unsigned int subdevice, unsigned int trigger_id, unsigned int base_input, unsigned int rising_edge_inputs, unsigned int falling_edge_inputs);</code></pre><h2>STATUS</h2>
<p>alpha</p> <h2>DESCRIPTION</h2>
<p>This function enables edge detection for a digital trigger on a subdevice. If the subdevice supports several digital triggers, the <i>trigger_id</i> selects one. The <i>rising_edge_inputs</i> and <i>falling_edge_inputs</i> parameters are bit fields that enable (1) or disable (0) rising and falling edge detection on a set of (up to) 32 inputs. The least-significant bit corresponds to the input specified by the <i>base_input</i> parameter, with subsequent bits corresponding to subsequent inputs.</p>
<p>Successive calls to this function have an cumulative effect, which allows digital triggers to be set up for more than 32 inputs. There may also be a cumulative effect with calls to <b>comedi_digital_trigger_enable_levels</b> if the digital trigger supports a combination of edge and level triggering. Due to the cumulative effect, it may be necessary to call <b>comedi_digital_trigger_disable</b> to clear the old settings before reconfiguring the digital trigger inputs.</p>
<p>A digital trigger may support edge detection, level detection, both at different times, or both at the same time. If it supports both but not at the same time, configuring edge triggers will disable any previous level triggers, or vice versa.</p>
<p>This function is only useable on subdevices that provide support for the <b>INSN_CONFIG_DIGITAL_TRIG</b> configuration instruction, and only if the digital trigger supports edge detection.</p> <h2>RETURN VALUE</h2>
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
