---
title: "d-shlibmove(1)"
name: "d-shlibmove"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-shlibmove/"
description: "d-shlibmove – Move shared library files around in Debian package creation process"
---

<p>d-shlibmove – Move shared library files around in Debian package creation process</p> <h2>SYNOPSIS</h2>
<pre><code>d-shlibmove [options] shared-library.so</code></pre><h2>DESCRIPTION</h2>
<p>Call this program in <b>debian/rules</b> as a replacement of <b>dh_movefiles</b> for shared library packages.</p>
<p>It also checks debian/control for validity.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--movedev [</b><i>filename</i><b>] [</b><i>relative dir-path</i><b>]</b></dt> 
<dd>Install file into relative directory path within the <b>-dev</b> package. The dir will be created with <b>install -d</b> and the file will be moved.  </dd> 
<dt><b>--moveshl [</b><i>filename</i><b>] [</b><i>relative dir-path</i><b>]</b></dt> 
<dd>Install file into relative directory path within the shared library runtime package. The dir will be created with <b>install -d</b> and the file will be moved.  </dd> 
<dt><b>--movedevdoc [</b><i>filename</i><b>] </b></dt> 
<dd>Install file into the documentation directory of <b>-dev</b> package. The dir will be created with <b>install -d</b> and the file will be moved. <p>Added in version 0.4</p>  </dd> 
<dt><b>--extralib [</b><i>shared-library.so</i><b>]</b></dt> 
<dd>Install the shared library in the same package as the main shared library.  </dd> 
<dt><b>--multiarch</b></dt> 
<dd> <p>By default <b>d-shlibmove</b> installs the shared library and any extralibs into /usr/lib. Add this flag to install them into /usr/lib/&lt;architecture-tripplet&gt; instead.</p> <p>Added in version 0.48</p>  </dd> 
<dt><b>--commit</b></dt> 
<dd> <p>By default <b>d-shlibmove</b> runs in a dry-run mode. Add this flag to make the moving actually happen.</p>  </dd> 
<dt><b>--suffix [</b><i>suffix to add to shared library package</i><b>]</b></dt> 
<dd> <p>Add a suffix to shared library package. This is a workaround when binary interface to package changed, and some fixup to Debian packaging needs to be done.</p> <p>Added in version 0.3</p>  </dd> 
<dt><b>--devsuffix [</b><i>suffix to add to development package</i><b>]</b></dt> 
<dd> <p>Add a suffix to development package. For making incompatible development package.</p>  </dd> 
<dt><b>--shlibs-local [</b><i>current-version</i><b>]</b></dt> 
<dd> <p>Create a debian/shlibs.local file to use, and specify current-version of shared library package. You need to remove debian/shlibs.local, because this only appends to, not overwrite.</p> <p>Added in version 0.3</p>  </dd> 
<dt><b>--devunversioned</b></dt> 
<dd> <p>Install into unversioned development package.</p> <p>Added in version 0.42</p>  </dd> 
<dt><b>--ignorelibdep</b></dt> 
<dd> <p>Suppress shlib dependency. Useful when dynamically resolved e.g. using CDBS.</p> <p>Added in version 0.42</p>  </dd> 
<dt><b>--c102</b></dt> 
<dd> <p>Add c102 suffix to package names, for C++ ABI transition.</p> <p>Added in version 0.8</p>  </dd> 
<dt><b>--ldbl</b></dt> 
<dd> <p>Add dbl suffix to package names.</p> <p>Added in version 0.35</p>  </dd> 
<dt><b>--v5</b></dt> 
<dd> <p>Add v5 suffix to package names.</p> <p>Added in version 0.61</p>  </dd> 
<dt><b>--t64</b></dt> 
<dd> <p>Add t64 suffix to package names.</p> <p>Added in version 0.106</p>  </dd> 
<dt><b>--include-a</b></dt> 
<dd> <p>Install the *.a files. This is the default behavior.</p> <p>Added in version 0.51</p>  </dd> 
<dt><b>--exclude-a</b></dt> 
<dd> <p>Avoid installing *.a files.</p> <p>Added in version 0.51</p>  </dd> 
<dt><b>--include-la</b></dt> 
<dd> <p>Install the *.la files. This is the default behavior.</p> <p>Added in version 0.45</p>  </dd> 
<dt><b>--exclude-la</b></dt> 
<dd> <p>Avoid installing *.la files.</p> <p>Added in version 0.45</p>  </dd> 
<dt><b>--override [</b><i>override statement</i><b>]</b></dt> 
<dd>Add an overriding sed expression, which looks like <i>--override s/libshared1-dev/libshared-dev/</i>. This expression is executed after the other rules. <p>Multiple <b>--override</b> can be specified.</p> <p>Added in version 0.30</p>  </dd>
</dl> <h2>EXIT CODE</h2>
<p>Return 1 on error.</p>
<p>Return 2 on dry-run.</p>
<p>Return 0 on success.</p>
 <h2>EXAMPLES</h2>
<p>The following is a sample command-line of a hypothetical package installation.</p>
<p><b>d-shlibmove --commit --movedev &quot;debian/tmp/usr/include/*&quot; usr/include --extralib debian/tmp/usr/lib/libhomeman-pthread.so debian/tmp/usr/lib/libhomeman.so</b></p>
 <h2>AUTHOR</h2>
<p>Junichi Uekawa &lt;dancer@debian.org&gt; &lt;dancer@netfort.gr.jp&gt;</p> <h2>SEE ALSO</h2>
<p>d-devlibdeps (<i>1</i>)</p>
