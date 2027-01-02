---
title: "comedi_parse_calibration_file(3)"
name: "comedi_parse_calibration_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_parse_calibration_file/"
description: "comedi_parse_calibration_file – load contents of calibration file"
---

<p>comedi_parse_calibration_file – load contents of calibration file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
comedi_calibration_t * comedi_parse_calibration_file(const char * file_path);</code></pre><h2>STATUS</h2>
<p>alpha</p> <h2>DESCRIPTION</h2>
<p>This function parses a calibration file (produced by the <b>comedi_calibrate</b> or <b>comedi_soft_calibrate</b> programs) and returns a pointer to a <b>comedi_calibration_t</b> which can be passed to the <b>comedi_apply_parsed_calibration</b> or <b>comedi_get_softcal_converter</b> functions. When you are finished using the <b>comedi_calibration_t</b>, you should call <b>comedi_cleanup_calibration</b> to free the resources associated with the <b>comedi_calibration_t</b>.</p>
<p>The <b>comedi_get_default_calibration_path</b> function may be useful in conjunction with this function.</p> <h2>RETURN VALUE</h2>
<p>A pointer to parsed calibration information on success, or <b>NULL</b> on failure.</p> <h2>AUTHORS</h2>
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
