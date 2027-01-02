---
title: "disk_allocator(1)"
name: "disk_allocator"
section: "1"
letter: "d"
url: "/docs/linux/man/1-disk_allocator/"
description: "disk_allocator – tool for creating and deleting loop device allocations of a given size."
---

<p><b>disk_allocator</b> - tool for creating and deleting loop device allocations of a given size.</p>
 <h2>SYNOPSIS</h2>
<pre><code>disk_allocator [options] &lt;create|delete&gt; &lt;target directory&gt; &lt;size&gt; &lt;filesystem&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>disk_allcator</b> is a tool for creating and deleting loop device allocations of a given size in order to sandbox an application. For creating an allocation, it accepts a desired location for the device, the size for the sandbox, and the filesystem to mount. For deleting an allocation, <b>disk_allocator</b> needs only the directory of the mounted loop device which is to be removed.</p>

<p>You will need superuser priveleges to run <b>disk_allocator</b> on your local machine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Create a disk allocation:</p>
<dl> 
 
<dd> <pre>disk_allocator create /tmp/test 100MB ext2</pre> </dd>
</dl>
<p>Delete a disk allocation:</p>
<dl> 
 
<dd> <pre>disk_allocator delete /tmp/test</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
