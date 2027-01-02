---
title: "dch-repeat(1)"
name: "dch-repeat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dch-repeat/"
description: "dch-repeat – repeats a changelog entry into an older release"
---

<p>dch-repeat – repeats a changelog entry into an older release</p>
 <h2>SYNOPSIS</h2>
<pre><code>dch-repeat --build-tree &lt;PATH&gt;
dch-repeat --source-release &lt;RELEASE&gt;
dch-repeat --target-release &lt;RELEASE&gt;
dch-repeat --devel-release &lt;RELEASE&gt;
dch-repeat --pocket &lt;POCKET&gt;
dch-repeat -h</code></pre><h2>DESCRIPTION</h2>
<p><b>dch-repeat</b> is used to repeat a changelog into an older release. It expects that --build-tree is laid out with each Ubuntu release as a separate directory (&quot;feisty&quot;, &quot;edgy&quot;, etc).</p>
<p>For example, if gimp had a security update prepared for Feisty in $TREE/feisty/gimp-2.2.13, running <b>dch-repeat</b> in $TREE/edgy/gimp-2.2.13 would pull in the latest changelog from the Feisty build.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>dch-repeat</b>:</p>
<dl> 
<dt><b>-h or --help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>--build-tree PATH</b></dt> 
<dd>Base of build trees. Default is /scratch/ubuntu/build.</dd> 
<dt><b>-s or --source-release RELEASE</b></dt> 
<dd>Which release to take changelog from.</dd> 
<dt><b>--target-release RELEASE</b></dt> 
<dd>Which release to build into.</dd> 
<dt><b>--devel-release RELEASE</b></dt> 
<dd>Which release is the development release.</dd> 
<dt><b>--pocket POCKET</b></dt> 
<dd>Which pocket to use.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>dch-repeat</b> was written by Kees Cook &lt;kees@ubuntu.com&gt;. This manual page was written by Jonathan Patrick Davies &lt;jpds@ubuntu.com&gt;.</p>
<p>Both are released under the GNU General Public License, version 2.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dch/">dch</a>(1).</b></p>
