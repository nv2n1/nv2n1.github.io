---
title: "update-dlocatedb(8)"
name: "update-dlocatedb"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-dlocatedb/"
description: "update-dlocatedb – generate text database of installed files for dlocate"
---

<p>update-dlocatedb – generate text database of installed files for dlocate</p> <h2>SYNOPSIS</h2>
<pre><code>update-dlocatedb [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>update-dlocatedb</b> generates a plain text package contents listing from the files <i>/var/lib/dpkg/info/*.list</i>.</p>
<p>This program is usually called from <i>cron.daily</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Update the packages list only.</dd> 
<dt><b>-j</b></dt> 
<dd>Update the files list only.</dd> 
<dt><b>-b</b></dt> 
<dd>Update both (default).</dd> 
<dt><b>-h</b></dt> 
<dd>This help message.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/default/dlocate</i></dt> 
<dd>Configuration file with default options. Currently the only option is to enable/disable gzip compression of the dlocatedb file.</dd> 
<dt><i>/var/lib/dpkg/info</i></dt> 
<dd>Directory containing dpkg file lists.</dd> 
<dt><i>/var/lib/dlocate/dlocatedb</i></dt> 
<dd>Plain text listing of all files belonging to all packages (optionally compressed).</dd> 
<dt><i>/var/lib/dlocate/dpkg-list</i></dt> 
<dd>Listing of all packages known to dpkg. <p>This contains the reformatted output output of &quot;dpkg -l&quot;. The file format is four fields separated by tabs:</p>  <pre>  status&lt;TAB&gt;package-name&lt;TAB&gt;installed-version&lt;TAB&gt;synopsis
    </pre> <p>The &quot;installed-version&quot; field may contain an architecture, e.g. &quot;:arch&quot;.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dlocate</b>(1).</p>
