---
title: "debdiff-apply(1)"
name: "debdiff-apply"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debdiff-apply/"
description: "debdiff-apply – apply a debdiff to a Debian source package"
---

<p>debdiff-apply – apply a debdiff to a Debian source package</p>
 <h2>SYNOPSIS</h2>
<pre><code>debdiff-apply [options] [orig_dsc_or_dir] [patch_file]
debdiff-apply [options] &lt; [patch_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>debdiff-apply</b> takes a <i>patchfile</i> that describes the differences between two Debian source packages <i>old</i> and <i>new</i>, and applies it to a target Debian source package <i>orig</i>.</p>
<p><i>orig</i> could either be the same as <i>old</i> or it could be different. <i>patchfile</i> is expected to be a unified diff between two Debian source trees, as what <b>debdiff</b>(1) normally generates.</p>
<p>Any changes to <i>debian/changelog</i> are dealt with specially, to avoid the conflicts that changelog diffs typically produce when applied naively. The exact behaviour may be tweaked in the future, so one should not rely on it.</p>
<p>If <i>patchfile</i> does not apply to <i>orig</i>, even after the special-casing of <i>debian/changelog</i>, no changes are made and <b>debdiff-apply</b>(1) will exit with a non-zero error code.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>orig_dsc_or_dir</dt> 
<dd>Target to apply the patch to. This can either be an unpacked source tree, or a .dsc file. In the former case, the directory is modified in-place; in the latter case, a second .dsc is created. Default: <i>.</i></dd> 
<dt>patch_file</dt> 
<dd>Patch file to apply, in the format output by <b>debdiff</b>(1). Default: <i>/dev/stdin</i>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output more information</dd> 
<dt><b>-c</b> CHANGELOG, <b>--changelog</b> CHANGELOG</dt> 
<dd>Path to debian/changelog; default: debian/changelog</dd> 
<dt><b>-D</b> DISTRIBUTION, <b>--distribution</b> DISTRIBUTION</dt> 
<dd>Distribution to use, if the patch doesn't already contain a changelog; default: experimental</dd> 
<dt><b>--repl</b></dt> 
<dd>Run the python REPL after processing.</dd> 
<dt><b>--source-version</b></dt> 
<dd>Don't apply the patch; instead print out the version of the package that it is supposed to be applied to, or nothing if the patch does not specify a source version.</dd> 
<dt><b>--target-version</b></dt> 
<dd>Don't apply the patch; instead print out the new version of the package <b>debdiff-apply</b>(1) would generate, when the patch is applied to the the given target package, as specified by the other arguments.</dd>
</dl> <h3>For .dsc patch targets:</h3>
<dl> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean temporary directories after a failure, so you can examine what failed.</dd> 
<dt><b>--quilt-refresh</b></dt> 
<dd>If the building of the new source package fails, try to refresh patches using <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1) then try building it again.</dd> 
<dt><b>-d</b> DIRECTORY, <b>--directory</b> DIRECTORY</dt> 
<dd>Extract the .dsc into this directory, which won't be cleaned up after <b>debdiff-apply</b>(1) exits. If not given, then it will be extracted to a temporary directory.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>debdiff-apply</b> and this manual page were written by Ximin Luo &lt;infinity0@debian.org&gt;</p>
<p>Both are released under the GNU General Public License, version 3 or later.</p>
 <h2>SEE ALSO</h2>
<p><b>debdiff</b>(1)</p>
