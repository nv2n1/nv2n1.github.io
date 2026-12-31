---
title: "makedeltarpm(8)"
name: "makedeltarpm"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makedeltarpm/"
description: "makedeltarpm – create a deltarpm from two rpms"
---

<p>makedeltarpm – create a deltarpm from two rpms</p>
 <h2>SYNOPSIS</h2>
<pre><code>makedeltarpm [-v] [-V version] [-z compression] [-m mbytes] [-s seqfile] [-r] [-u] oldrpm newrpm deltarpm
makedeltarpm [-v] [-V version] [-z compression] [-s seqfile] [-u] -p oldrpmprint oldpatchrpm oldrpm newrpm deltarpm</code></pre><h2>DESCRIPTION</h2>
<p>makedeltarpm creates a deltarpm from two rpms. The deltarpm can later be used to recreate the new rpm from either filesystem data or the old rpm. Use the <b>-v</b> option to make makedeltarpm more verbose about its work (use it twice to make it even more verbose).</p>
<p>If you want to create a smaller and faster to combine &quot;rpm-only&quot; deltarpm which does not work with filesystem data, specify the <b>-r</b> option.</p>
<p>makedeltarpm normally produces a V3 format deltarpm, use the <b>-V</b> option to specify a different version if desired. The <b>-z</b> option can be used to specify a different compression method, the default is to use the same compression method as used in the new rpm.</p>
<p>The <b>-s</b> option makes makedeltarpm write out the sequence id to the specified file <i>seqfile</i>.</p>
<p>If you also use patch rpms you should use the <b>-p</b> option to specify the rpm-print of <i>oldrpm</i> and the created patch rpm. This option tells makedeltarpm to exclude the files that were not included in the patch rpm but are not bytewise identical to the ones in oldrpm.</p>
<p>makedeltarpm can also create an &quot;identity&quot; deltarpm by adding the <b>-u</b> switch. In this case only one rpm has to be specified. An identity deltarpm can be useful to just replace the signature header of a rpm or to reconstruct a rpm from the filesystem.</p>
 <h2>MEMORY CONSIDERATIONS</h2>
<p>makedeltarpm normally needs about three to four times the size of the rpm's uncompressed payload. You can use the <b>-m</b> option to enable a sliding block algorithm that needs <i>mbytes</i> megabytes of memory. This trades memory usage for the size of the created deltarpm. Furthermore, the uncompressed deltarpm payload is currently also stored in memory when this option is used, but it tends to be small in most cases.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-applydeltarpm/">applydeltarpm</a></b>(8) <b><a href="/docs/linux/man/8-combinedeltarpm/">combinedeltarpm</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
