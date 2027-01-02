---
title: "comedi_get_cmd_generic_timed(3)"
name: "comedi_get_cmd_generic_timed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_get_cmd_generic_timed/"
description: "comedi_get_cmd_generic_timed – streaming input/output capabilities"
---

<p>comedi_get_cmd_generic_timed – streaming input/output capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_get_cmd_generic_timed(comedi_t * device, unsigned int subdevice, comedi_cmd * command, unsigned int chanlist_len, unsigned int scan_period_ns);</code></pre><h2>DESCRIPTION</h2>
<p>The command capabilities of the subdevice indicated by the parameters <i>device</i> and <i>subdevice</i> are probed, and the results placed in the command structure pointed to by the parameter <i>command</i>. The command structure pointed to by <i>command</i> is modified to be a valid command that can be used as a parameter to <b>comedi_command</b> (after the command has additionally been assigned a valid <i>chanlist</i> array). The command measures scans consisting of <i>chanlist_len</i> channels at a scan rate that corresponds to a period of <i>scan_period_ns</i> nanoseconds. The rate is adjusted to a rate that the device can handle.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned.</p> <h2>AUTHORS</h2>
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
