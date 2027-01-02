---
title: "gbp-pristine-tar(1)"
name: "gbp-pristine-tar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-pristine-tar/"
description: "gbp-pristine-tar – Manage pristine-tar commits in a git repository"
---

<p>gbp-pristine-tar – Manage pristine-tar commits in a git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp pristine-tar
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--upstream-tag= tag-format] [--upstream-signatures=[auto|on|off]] [--component= component]... commit filename</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp pristine-tar</b> adds the pristine-tar commit for a given upstream tarball to a Git repository. This command is typically not invoked manually, as creating new pristine-tar commits is done automatically by e.g. <b>gbp import-orig</b>. This command may howeer be useful if a original tarball has been already imported and the pristine-tar commits should be added at a later time or if you're tracking upstream git and want to create pristine-tar commits nevertheless.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--upstream-tag=</b><i>tag-format</i></dt> 
<dd>use this tag format when tagging upstream versions, default is <i>upstream/%(version)s</i></dd> 
<dt><b>--upstream-signatures=</b>[auto|on|off]</dt> 
<dd>Whether upstream signatures should be imported as well. <i>off</i> turns this off completely while <i>on</i> always tries to import a signature (which can be useful if you want to fail if e.g. <b>uscan</b> did not fetch a signature). The default <i>auto</i> means to import a signature file if present but do nothing otherwise.</dd> 
<dt><b>--component=</b><i>COMPONENT</i></dt> 
<dd>When creating the pristine-tar commits also look for an additional tarball with component name <i>COMPONENT</i>. E.g. in <i>hello-debhelper_1.0.orig-foo.tar.gz</i> the component name would be <i>foo</i>. The additional tarball is expected to be in the same directory than the upstream tarball and to use the same compression type. This option can be given multiple times to add multiple additional tarballs. <p>Using additional original tarballs is a feature of the 3.0 (quilt) source format. See the <b>dpkg-source</b> manpage for details. This is currently considered an experimental feature and might change incompatibly.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Add pristine-tar commits for an upstream tarball:</p>

<pre>      <b>gbp pristine-tar</b> commit ../upstream-tarball-0.1.tar.gz</pre>
<p>Same as above with an additional tarball <i>../upstream-tarball-foo-0.1.tar.gz:</i></p>

<pre>      <b>gbp pristine-tar</b> --component-tarball=foo commit ../upstream-tarball-0.1.tar.gz</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-import-orig</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
