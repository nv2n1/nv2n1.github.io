---

title: "hivexml(1)"
name: "hivexml"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hivexml/"
description: "hivexml – Convert Windows Registry binary \"hive\" into XML"
---

<p>hivexml – Convert Windows Registry binary &quot;hive&quot; into XML</p> <h2>SYNOPSIS</h2>
<pre><code> hivexml [-dk] hivefile &gt; output.xml</code></pre><h2>DESCRIPTION</h2>
<p>This program converts a single Windows Registry binary &quot;hive&quot; file into a self-describing XML format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable lots of debug messages. If you find a Registry file that this program cannot parse, please enable this option and post the complete output <i>and</i> the Registry file in your bug report.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep going even if we find errors in the Registry file. This skips over any parts of the Registry that we cannot read.</dd> 
<dt><b>-u</b></dt> 
<dd>Use heuristics to tolerate certain levels of corruption within hives. <p>This is unsafe but may allow to export/merge valid keys/values in an othewise corrupted hive.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexget/">hivexget</a></b>(1), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1), <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), <b>guestfs</b>(3), &lt;http://libguestfs.org/&gt;, <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Red Hat Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
