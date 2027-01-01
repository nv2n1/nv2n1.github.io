---

title: "virt-index-validate(1)"
name: "virt-index-validate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-index-validate/"
description: "virt-index-validate – Validate virt-builder index file"
---

<p>virt-index-validate – Validate virt-builder index file</p> <h2>SYNOPSIS</h2>
<pre><code> virt-index-validate index</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) uses an index file to store metadata about templates that it knows how to use. This index file has a specific format which virt-index-validate knows how to validate.</p>
<p>Note that virt-index-validate can validate either the signed or unsigned index file (ie. either <i>index</i> or <i>index.asc</i>). It can only validate a local file, not a URL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--compat-1.24.0</b></dt> 
<dd>Check for compatibility with virt-builder 1.24.0. (Using this option implies <i>--compat-1.24.1</i>, so you don't need to use both.) <p>In particular:</p> </dd>
</dl> <ul> <li>This version of virt-builder could not handle &quot;[...]&quot; (square brackets) in field names (eg. &quot;checksum[sha512]=...&quot;).</li> <li>It required detached signatures (&quot;sig=...&quot;).</li>
</ul> 
<dl> 
<dt><b>--compat-1.24.1</b></dt> 
<dd>Check for compatibility with virt-builder ≥ 1.24.1. <p>In particular:</p> </dd>
</dl> <ul> <li>This version of virt-builder could not handle &quot;.&quot; (period) in field names or &quot;,&quot; (comma) in subfield names.</li> <li>It could not handle comments appearing in the file.</li>
</ul> 
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>This program returns 0 if the index file validates, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
