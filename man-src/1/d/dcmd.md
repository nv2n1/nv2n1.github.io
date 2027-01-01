---
title: "dcmd(1)"
name: "dcmd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcmd/"
description: "dcmd – expand file lists of .dsc/.changes files in the command line"
---

<p>dcmd – expand file lists of .dsc/.changes files in the command line</p> <h2>SYNOPSIS</h2>
<pre><code>dcmd [options] [command] [changes-file|dsc-file] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dcmd</b> replaces any reference to a <i>.dsc</i> or <i>.changes</i> file in the command line with the list of files in its 'Files' section, plus the file itself. It allows easy manipulation of all the files involved in an upload (for <i>.changes</i> files) or a source package (for <i>.dsc</i> files).</p>
<p>If <i>command</i> is omitted (that is the first argument is an existing <i>.dsc</i> or <i>.changes</i> file), the expanded list of files is printed to stdout, one file by line. Useful for usage in backticks.</p> <h2>OPTIONS</h2>
<p>There are a number of options which may be used in order to select only a subset of the files listed in the <i>.dsc</i> or <i>.changes</i> file. If a requested file is not found, an error message will be printed.</p>
<dl> 
<dt><b>--dsc</b></dt> 
<dd>Select the <i>.dsc</i> file.</dd> 
<dt><b>--buildinfo</b></dt> 
<dd>Select the <i>.buildinfo</i> file.</dd> 
<dt><b>--schanges</b></dt> 
<dd>Select <i>.changes</i> files for the 'source' architecture.</dd> 
<dt><b>--bchanges</b></dt> 
<dd>Select <i>.changes</i> files for binary architectures.</dd> 
<dt><b>--changes</b></dt> 
<dd>Select <i>.changes</i> files. Implies <b>--schanges</b> and <b>--bchanges</b>.</dd> 
<dt><b>--archdeb</b></dt> 
<dd>Select architecture-dependent binary packages (<i>.deb</i> files).</dd> 
<dt><b>--indepdeb</b></dt> 
<dd>Select architecture-independent binary packages (<i>.deb</i> files).</dd> 
<dt><b>--deb</b></dt> 
<dd>Select binary packages (<i>.deb</i> files). Implies <b>--archdeb</b> and <b>--indepdeb</b>.</dd> 
<dt><b>--archudeb</b></dt> 
<dd>Select architecture-dependent <i>.udeb</i> binary packages.</dd> 
<dt><b>--indepudeb</b></dt> 
<dd>Select architecture-independent <i>.udeb</i> binary packages.</dd> 
<dt><b>--udeb</b></dt> 
<dd>Select <i>.udeb</i> binary packages. Implies <b>--archudeb</b> and <b>--indepudeb</b>.</dd> 
<dt><b>--tar</b>, <b>--orig</b></dt> 
<dd>Select the upstream <i>.tar</i> file.</dd> 
<dt><b>--diff</b>, <b>--debtar</b></dt> 
<dd>Select the Debian <i>.debian.tar</i> or <i>.diff</i> file.</dd>
</dl>
<p>Each option may be prefixed by <b>--no</b> to indicate that all files <i>not</i> matching the specification should be selected.</p>
<p>It is not possible to combine positive filtering options (e.g. <b>--dsc</b>) and negative filtering options (e.g. <b>--no-changes</b>) in the same <b>dcmd</b> invocation.</p>
<dl> 
<dt><b>--no-fail-on-missing, <b>-r</b></b></dt> 
<dd>If any of the requested files were not found, do not output an error.</dd> 
<dt><b>--package, <b>-p</b></b></dt> 
<dd>Output package name part only.</dd> 
<dt><b>--sort, <b>-s</b></b></dt> 
<dd>Sort output alphabetically.</dd> 
<dt><b>--tac, <b>-t</b></b></dt> 
<dd>Reverse output order.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Copy the result of a build to another machine:</p>

<pre>$ dcmd scp rcs_5.7-23_amd64.changes elegiac:/tmp
rcs_5.7-23.dsc                  100%  490     0.5KB/s   00:00
rcs_5.7-23.diff.gz              100%   12KB  11.7KB/s   00:00
rcs_5.7-23_amd64.deb            100%  363KB 362.7KB/s   00:00
rcs_5.7-23_amd64.changes        100% 1095     1.1KB/s   00:00
$
$ dcmd --diff --deb scp rcs_5.7-23_amd64.changes elegiac:/tmp
rcs_5.7-23.diff.gz              100%   12KB  11.7KB/s   00:00
rcs_5.7-23_amd64.deb            100%  363KB 362.7KB/s   00:00
$</pre>
<p>Check the contents of a source package:</p>

<pre>$ dcmd md5sum rcs_5.7-23.dsc
8fd09ea9654cda128f8d5c337d3b8de7  rcs_5.7.orig.tar.gz
f0ceeae96603e823eacba6721a30b5c7  rcs_5.7-23.diff.gz
5241db1e231b1f43ae5514b63d2523f8  rcs_5.7-23.dsc
$
$ dcmd --no-diff md5sum rcs_5.7-23.dsc
8fd09ea9654cda128f8d5c337d3b8de7  rcs_5.7.orig.tar.gz
5241db1e231b1f43ae5514b63d2523f8  rcs_5.7-23.dsc
$</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-genchanges/">dpkg-genchanges</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This program was written by Romain Francoise &lt;rfrancoise@debian.org&gt; and is released under the GPL, version 2 or later.</p>
