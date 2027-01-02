---
title: "ubuntu-build(1)"
name: "ubuntu-build"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubuntu-build/"
description: "ubuntu-build – command-line interface to Launchpad build operations"
---

<p>ubuntu-build – command-line interface to Launchpad build operations</p>
 <h2>SYNOPSIS</h2>
<pre><code>ubuntu-build &lt;srcpackage&gt; &lt;release&gt; &lt;operation&gt;
ubuntu-build --batch [--retry] [--rescore PRIORITY] [--arch ARCH [...]]
             [--series SERIES] [--state BUILD-STATE]
             [-A ARCHIVE] [pkg]...</code></pre><h2>DESCRIPTION</h2>
<p><b>ubuntu-build</b> provides a command line interface to the Launchpad build operations.</p>
 <h2>OPERATIONS</h2>
<p>Listed below are the available operations for <b>ubuntu-build</b>:</p>
<dl> 
<dt><b>status</b></dt> 
<dd>Outputs the build status of the package on Launchpad on all architectures.</dd> 
<dt><b>retry</b></dt> 
<dd>Requests that the package has another attempt at rebuilding from source. This will only work if the package has <i>Failed to build</i> on Launchpad.</dd> 
<dt><b>rescore</b></dt> 
<dd>Requests that the package's build priority be raised in the build queue. Only members of the Launchpad build administrators may issue this operation, and it may only be performed on packages which <i>Need building</i>.  </dd>
</dl> <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>ubuntu-build</b>:</p>
<dl> 
<dt><b>-h or --help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt>Retry and rescore options:</dt> 

<dd>These options may only be used with the 'retry' and 'rescore' operations.</dd> 
 
<dd><b>-a</b> ARCHITECTURE, <b>--arch</b>=<i>ARCHITECTURE</i> Rebuild or rescore a specific architecture. Valid architectures are: armhf, arm64, amd64, amd64v3, i386, powerpc, ppc64el, riscv64, s390x.</dd></dl>
<dl> 
<dt>Batch processing:</dt> 

<dd>These options and parameter ordering is only available in <b>--batch</b> mode. Usage: ubuntu-build <b>--batch</b> [options] &lt;package&gt;...</dd> 
 
<dd><b>--batch</b> Enable batch mode</dd> 
 
<dd><b>--series</b>=<i>SERIES</i> Selects the Ubuntu series to operate on (default: current development series)</dd> 
 
<dd><b>--retry</b> Retry builds (give-back).</dd> 
 
<dd><b>--rescore</b>=<i>PRIORITY</i> Rescore builds to &lt;priority&gt;.</dd> 
 
<dd><b>--arch</b>=<i>ARCHITECTURE</i> Affect only 'architecture' (can be used several times). Valid architectures are: armhf, arm64, amd64, amd64v3, i386, powerpc, ppc64el, riscv64, s390x.</dd> 
 
<dd><b>-A=</b><i>ARCHIVE</i> Act on the named archive (ppa) instead of on the main Ubuntu archive.  </dd></dl> <h2>AUTHORS</h2>
<p><b>ubuntu-build</b> was written by Martin Pitt &lt;martin.pitt@canonical.com&gt;, and this manual page was written by Jonathan Patrick Davies &lt;jpds@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 3.</p>
