---
title: "pbuilder-dist-simple(1)"
name: "pbuilder-dist-simple"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbuilder-dist-simple/"
description: "pbuilder-dist-simple – simple multi-release pbuilder wrapper"
---

<p>pbuilder-dist-simple – simple multi-release pbuilder wrapper</p>
 <h2>SYNOPSIS</h2>
<pre><code>pbuilder-&lt;dist&gt; operation [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pbuilder-dist-simple</b> is a wrapper that makes it easy to use pbuilder with chroots for many different Ubuntu distributions. If you need more features than <b>pbuilder-dist-simple</b> provides, have a look at <b>pbuilder-dist</b>(1).</p>
 <h2>USAGE</h2>
<p>Create one symlink to <b>pbuilder-dist-simple</b> for each distribution for which you want a build environment, naming them like &quot;pbuilder-lucid&quot;, &quot;pbuilder-natty&quot;, etc.</p>
<p>Replace <i>operation</i> with the action you want <b>pbuilder-dist-simple</b> to do (create, update, build, clean, login or execute).</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>pbuilder-natty create</dt> 
<dd>Creates a <b>pbuilder</b> environment for Ubuntu Natty.</dd> 
<dt>pbuilder-lucid update</dt> 
<dd>Updates an existing Ubuntu Lucid environment.</dd> 
<dt>pbuilder-lucid build ./sample_1.0-0ubuntu1.dsc</dt> 
<dd>Builds the specified package on an already existing Ubuntu Lucid environment.  </dd>
</dl> <h2>FILES</h2>
<p>By default, <b>pbuilder-dist-simple</b> will store all the files it generates in <b>~/pbuilder/</b>. This can be changed by modifying the BASE_DIR value on the top of the script to any other directory you want. If the directory doesn't exit, it will be created at runtime.</p>
 <h2>SEE ALSO</h2>
<p><b>pbuilder</b>(1), <b>pbuilderrc</b>(5), <b>pbuilder-dist</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>pbuilder-dist</b> was originally written by Jamin W. Collins &lt;jcollins@asgardsrealm.net&gt; and Jordan Mantha &lt;mantha@ubuntu.com&gt;, and this manpage by Siegfried-A. Gevatter &lt;rainct@ubuntu.com&gt;.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
