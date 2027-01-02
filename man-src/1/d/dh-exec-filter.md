---
title: "dh-exec-filter(1)"
name: "dh-exec-filter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-exec-filter/"
description: "dh-exec-filter – Debhelper executable file filtering scripts"
---

<p>dh-exec-filter – Debhelper executable file filtering scripts</p> <h2>SYNOPSIS</h2>
<pre><code>#! /usr/bin/dh-exec
[hurd-i386 kfreebsd-any] debian/non-linux/some-file /usr/lib/my-package
&lt;stage1&gt; src/compiler1 /usr/bin</code></pre><h2>DESCRIPTION</h2>
<p>Being a sub-command of <i>dh-exec</i>(1), this program must not be ran directly, but through <i>dh-exec</i>, which automatically runs all available sub-commands if run bare; or explicitly with <b>dh-exec</b> <b>--with=subst</b>.</p>
<p>It is a wrapper around the various other filtering helpers, and will pipe the input file through all the available filtering helpers. It is up to these scripts to do the actual work.</p>
 <h2>SCRIPTS</h2>
<dl> 
<dt><b>dh-exec-filter-arch</b></dt> 
<dd> <p>Filters out lines that are not for the current host architecture (the architecture the package is being built for). A line can be pre- or post-fixed with a bracketed list of architectures, and it will be kept only if building for one of the architectures.</p> <p>The filter supports negation and wildcards, with the same syntax as <i><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></i>(1).</p> <p>Introduced in version <i>0.13</i>.</p>  </dd> 
<dt><b>dh-exec-filter-build-profiles</b></dt> 
<dd>Filters out lines that do not match the build profiles in effect. One can use the same syntax as in <i>debian/control</i> files. If any of the profiles match, the line will be kept, otherwise it gets filtered out. <p>If a profile is specified, but <b>DEB_BUILD_PROFILES</b> is unset, an error will be thrown.</p> <p>Introduced in version <i>0.13</i>.</p>  </dd> 
<dt><b>dh-exec-filter-comments</b></dt> 
<dd>Removes commented and empty lines. <p>Introduced in version <i>0.13</i>.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>DH_EXEC_SCRIPTDIR</i></p>
<p>Indicates which directory the command-specific scripts should be sought for. If not specified, scripts will be searched for in <i>/usr/share/dh-exec/</i>.</p>
 <h2>FILES</h2>
<p><i>$DH_EXEC_SCRIPTDIR/dh-exec-filter-*</i></p>
<p>The various scripts for the higher-level program.</p>
 <h2>VERSIONS</h2>
<p>The sub-command was introduced in dh-exec version <i>0.13</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>dh-exec</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
