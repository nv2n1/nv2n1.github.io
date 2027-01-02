---
title: "comedi_get_subdevice_flags(3)"
name: "comedi_get_subdevice_flags"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_get_subdevice_flags/"
description: "comedi_get_subdevice_flags – properties of subdevice"
---

<p>comedi_get_subdevice_flags – properties of subdevice</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_get_subdevice_flags(comedi_t * device, unsigned int subdevice);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>comedi_get_subdevice_flags</b> returns a bitfield describing the capabilities of the specified subdevice <i>subdevice</i> of the Comedi device <i>device</i>. If there is an error, -1 is returned, and the Comedilib error value is set.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Subdevice Flag</b></td> <td><b>Value (hex)</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>SDF_BUSY</b></td> <td>0x00000001</td> <td>The subdevice is busy performing an asynchronous command. A subdevice being “busy” is slightly different from the “running” state flagged by <b>SDF_RUNNING</b>. A “running” subdevice is always “busy”, but a “busy” subdevice is not necessarily “running”. For example, suppose an analog input command has been completed by the hardware, but there are still samples in Comedi's buffer waiting to be read out. In this case, the subdevice is not “running”, but is still “busy” until all the samples are read out or <b>comedi_cancel</b> is called.</td> </tr> <tr> <td><b>SDF_BUSY_OWNER</b></td> <td>0x00000002</td> <td>The subdevice is “busy”, and the command it is running was started by the current process.</td> </tr> <tr> <td><b>SDF_LOCKED</b></td> <td>0x00000004</td> <td>The subdevice has been locked by <b>comedi_lock</b>.</td> </tr> <tr> <td><b>SDF_LOCK_OWNER</b></td> <td>0x00000008</td> <td>The subdevice is locked, and was locked by the current process.</td> </tr> <tr> <td><b>SDF_MAXDATA</b></td> <td>0x00000010</td> <td>The maximum data value for the subdevice depends on the channel.</td> </tr> <tr> <td><b>SDF_FLAGS</b></td> <td>0x00000020</td> <td>The subdevice flags depend on the channel (unfinished/broken support in library).</td> </tr> <tr> <td><b>SDF_RANGETYPE</b></td> <td>0x00000040</td> <td>The range type depends on the channel.</td> </tr> <tr> <td><b>SDF_CMD</b></td> <td>0x00001000</td> <td>The subdevice supports asynchronous commands.</td> </tr> <tr> <td><b>SDF_SOFT_CALIBRATED</b></td> <td>0x00002000</td> <td>The subdevice relies on the host to do calibration in software. Software calibration coefficients are determined by the <b>comedi_soft_calibrate</b> utility. See the description of the <b>comedi_get_softcal_converter</b> function for more information.</td> </tr> <tr> <td><b>SDF_READABLE</b></td> <td>0x00010000</td> <td>The subdevice can be read (e.g. analog input).</td> </tr> <tr> <td><b>SDF_WRITABLE</b></td> <td>0x00020000</td> <td>The subdevice can be written to (e.g. analog output).</td> </tr> <tr> <td><b>SDF_INTERNAL</b></td> <td>0x00040000</td> <td>The subdevice does not have externally visible lines.</td> </tr> <tr> <td><b>SDF_GROUND</b></td> <td>0x00100000</td> <td>The subdevice supports analog reference <b>AREF_GROUND</b>.</td> </tr> <tr> <td><b>SDF_COMMON</b></td> <td>0x00200000</td> <td>The subdevice supports analog reference <b>AREF_COMMON</b>.</td> </tr> <tr> <td><b>SDF_DIFF</b></td> <td>0x00400000</td> <td>The subdevice supports analog reference <b>AREF_DIFF</b>.</td> </tr> <tr> <td><b>SDF_OTHER</b></td> <td>0x00800000</td> <td>The subdevice supports analog reference <b>AREF_OTHER</b></td> </tr> <tr> <td><b>SDF_DITHER</b></td> <td>0x01000000</td> <td>The subdevice supports dithering (via the <b>CR_ALT_FILTER</b> chanspec flag).</td> </tr> <tr> <td><b>SDF_DEGLITCH</b></td> <td>0x02000000</td> <td>The subdevice supports deglitching (via the <b>CR_ALT_FILTER</b> chanspec flag).</td> </tr> <tr> <td><b>SDF_RUNNING</b></td> <td>0x08000000</td> <td>An asynchronous command is running. You can use this flag to poll for the completion of an output command.</td> </tr> <tr> <td><b>SDF_LSAMPL</b></td> <td>0x10000000</td> <td>The subdevice uses the 32-bit <b>lsampl_t</b> type instead of the 16-bit <b>sampl_t</b> for asynchronous command data.</td> </tr> <tr> <td><b>SDF_PACKED</b></td> <td>0x20000000</td> <td>The subdevice uses bitfield samples for asynchronous command data, one bit per channel (otherwise it uses one <b>sampl_t</b> or <b>lsampl_t</b> per channel). Commonly used for digital subdevices.</td> </tr>
</table>
 <h2>AUTHORS</h2>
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
