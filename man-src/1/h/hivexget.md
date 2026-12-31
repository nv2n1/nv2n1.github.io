---

title: "hivexget(1)"
name: "hivexget"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hivexget/"
description: "hivexget – Get subkey from a Windows Registry binary \"hive\" file"
---

<p>hivexget – Get subkey from a Windows Registry binary &quot;hive&quot; file</p> <h2>SYNOPSIS</h2>
<pre><code> hivexget hivefile '\Path\To\SubKey'
 hivexget hivefile '\Path\To\SubKey' name</code></pre><h2>NOTE</h2>
<p>This is a low-level tool. For a more convenient way to navigate the Windows Registry in Windows virtual machines, see <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1). For proper regedit formatting, use <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1).</p> <h2>DESCRIPTION</h2>
<p>This program navigates through a Windows Registry binary &quot;hive&quot; file and extracts <i>either</i> all the (key, value) data pairs stored in that subkey <i>or</i> just the single named data item.</p>
<p>In the first form:</p>

<pre> hivexget hivefile '\Path\To\SubKey'
</pre>
<p>&quot;hivefile&quot; is some Windows Registry binary hive, and &quot;\Path\To\Subkey&quot; is a path within that hive. <i>NB</i> the path is relative to the top of this hive, and is <i>not</i> the full path as you would use in Windows (eg. &quot;HKEY_LOCAL_MACHINE\SYSTEM&quot; is not a valid path).</p>
<p>If the subkey exists, then the output lists all data pairs under this subkey, in a format similar to &quot;regedit&quot; in Windows.</p>
<p>In the second form:</p>

<pre> hivexget hivefile '\Path\To\SubKey' name
</pre>
<p>&quot;hivefile&quot; and path are as above. &quot;name&quot; is the name of the value of interest (use &quot;@&quot; for the default value).</p>
<p>The corresponding data item is printed &quot;raw&quot; (ie. no processing or escaping) except:</p>
<dl> 
<dt>1.</dt> 
<dd>If it's a string we will convert it from Windows UTF-16 to UTF-8, if this conversion is possible. The string is printed with a single trailing newline.</dd> 
<dt>2.</dt> 
<dd>If it's a multiple-string value, each string is printed on a separate line.</dd> 
<dt>3.</dt> 
<dd>If it's a numeric value, it is printed as a decimal number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexml/">hivexml</a></b>(1), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1), <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), <b>guestfs</b>(3), &lt;http://libguestfs.org/&gt;, <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Red Hat Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
