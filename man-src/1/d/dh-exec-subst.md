---
title: "dh-exec-subst(1)"
name: "dh-exec-subst"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-exec-subst/"
description: "dh-exec-subst – Debhelper executable file substition scripts"
---

<p>dh-exec-subst – Debhelper executable file substition scripts</p> <h2>SYNOPSIS</h2>
<pre><code>#! /usr/bin/dh-exec
src/libfoo-*.so.* debian/foo-plugins/usr/lib/foo/${DEB_HOST_MULTIARCH}/</code></pre><h2>DESCRIPTION</h2>
<p>Being a sub-command of <b>dh-exec</b>(1), this program must not be ran directly, but through <i>dh-exec</i>, which automatically runs all available sub-commands if run bare; or explicitly with <b>dh-exec</b> <b>--with=subst</b>.</p>
<p>It is a wrapper around the various other substitution helpers, and will pipe the input file through all the available substitution helpers. It is up to these scripts to do the actual work.</p>
<p>When a helper fails to expand a variable within its input, it will leave it as-is, so that later in the pipeline it can perhaps be expanded by another program.</p>
 <h2>SCRIPTS</h2>
<dl> 
<dt><b>dh-exec-subst-env</b></dt> 
<dd>Substitutes any of the available, exported environment variables into its input. It does not do any kind of filtering: whatever is available in the environment, will be available for substitution, however unsafe that may be. <p><b>${FOO}</b> and <b>${env:FOO}</b> both will expand to the environment variable <i>FOO</i>. Only the <b>env</b> form will error if the variable is unset, in keeping with <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) convention.</p> <p>Introduced in version <i>0.1</i>, with the <b>env:</b> format added in <i>0.29</i>.</p>  </dd> 
<dt><b>dh-exec-subst-multiarch</b></dt> 
<dd>Attempts to expand any of the variables known to <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), mostly useful for multi-arch support. <p>The command will query <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1) directly, and does not rely on environment variables set (as the called program will prefer already set environment variables anyway).</p> <p>Introduced in version <i>0.1</i>.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>DH_EXEC_SCRIPTDIR</i></p>
<p>Indicates which directory the command-specific scripts should be sought for. If not specified, scripts will be searched for in <i>/usr/share/dh-exec/</i>.</p>
 <h2>FILES</h2>
<p><i>$DH_EXEC_SCRIPTDIR/dh-exec-subst-*</i></p>
<p>The various scripts for the higher-level program.</p>
 <h2>VERSIONS</h2>
<p>The sub-command was introduced in dh-exec version <i>0.1</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>dh-exec</b>(1), <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
