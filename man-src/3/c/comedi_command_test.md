---
title: "comedi_command_test(3)"
name: "comedi_command_test"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_command_test/"
description: "comedi_command_test – test streaming input/output configuration"
---

<p>comedi_command_test – test streaming input/output configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_command_test(comedi_t * device, comedi_cmd * command);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>comedi_command_test</b> tests the command structure pointed to by the parameter <i>command</i> and returns an integer describing the testing stages that were successfully passed. In addition, if elements of the <b>comedi_cmd</b> structure are invalid, they may be modified. Source elements are modified to remove invalid source triggers. Argument elements are adjusted or rounded to the nearest valid value.</p> <h2>RETURN VALUE</h2>
<p>The meanings of the return value are as follows:</p>

<p>•0 indicates a valid command.</p>

<p>•1 indicates that one of the <i>..._src</i> members of the command contained an unsupported trigger. The bits corresponding to the unsupported triggers are zeroed.</p>

<p>•2 indicates that the particular combination of <i>..._src</i> settings is not supported by the driver, or that one of the <i>..._src</i> members has the bit corresponding to multiple trigger sources set at the same time.</p>

<p>•3 indicates that one of the <i>..._arg</i> members of the command is set outside the range of allowable values. For instance, an argument for a <b>TRIG_TIMER</b> source which exceeds the board's maximum speed. The invalid <i>..._arg</i> members will be adjusted to valid values.</p>

<p>•4 indicates that one of the <i>..._arg</i> members required adjustment. For instance, the argument of a <b>TRIG_TIMER</b> source may have been rounded to the nearest timing period supported by the board.</p>

<p>•5 indicates that some aspect of the command's <i>chanlist</i> is unsupported by the board. For example, some analog input boards require that all channels in the chanlist use the same input range.</p>
<p>On failure, -1 is returned.</p> <h2>AUTHORS</h2>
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
