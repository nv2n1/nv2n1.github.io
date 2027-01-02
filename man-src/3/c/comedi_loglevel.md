---
title: "comedi_loglevel(3)"
name: "comedi_loglevel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comedi_loglevel/"
description: "comedi_loglevel – change Comedilib logging properties"
---

<p>comedi_loglevel – change Comedilib logging properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;comedilib.h&gt;
int comedi_loglevel(int loglevel);</code></pre><h2>DESCRIPTION</h2>
<p>This function affects the output of debugging and error messages from Comedilib. By increasing the log level <i>loglevel</i>, additional debugging information will be printed. Error and debugging messages are printed to the standard error output stream <i>stderr</i>.</p>
<p>The default loglevel can be set by using the environment variable <b>COMEDI_LOGLEVEL</b>. The default log level is 1.</p>
<p>In order to conserve resources, some debugging information is disabled by default when Comedilib is compiled.</p>
<p>The meaning of the log levels is as follows:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Loglevel</b></td> <td><b>Behavior</b></td> </tr> <tr> <td>0</td> <td>Comedilib prints nothing.</td> </tr> <tr> <td>1</td> <td>(default) Comedilib prints error messages when there is a self-consistency error (i.e., an internal bug.)</td> </tr> <tr> <td>2</td> <td>Comedilib prints an error message when an invalid parameter is passed.</td> </tr> <tr> <td>3</td> <td>Comedilib prints an error message whenever an error is generated in the Comedilib library or in the C library, when called by Comedilib.</td> </tr> <tr> <td>4</td> <td>Comedilib prints a lot of junk.</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>This function returns the previous log level.</p> <h2>AUTHORS</h2>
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
