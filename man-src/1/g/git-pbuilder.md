---
title: "git-pbuilder(1)"
name: "git-pbuilder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pbuilder/"
description: "git-pbuilder – Wrapper around cowbuilder/qemubuilder for gbp buildpackage"
---

<p>git-pbuilder – Wrapper around cowbuilder/qemubuilder for gbp buildpackage</p> <h2>SYNOPSIS</h2>
<p>DIST=distribution ARCH=architecture [BUILDER=(pbuilder|qemubuilder)] \ git-pbuilder debbuild-options</p><p>DIST=distribution ARCH=architecture [BUILDER=(pbuilder|qemubuilder)] \ git-pbuilder (update | create | login) cowbuilder-options</p><h2>DESCRIPTION</h2>
<p><b>git-pbuilder</b> is a wrapper around <b>pdebuild</b> intended for use by <b>gbp buildpackage</b>. It configures <b>pdebuild</b> to use <b>cowbuilder</b> by default, passes appropriate options to <b>debbuild</b>, and sets the base path for <b>cowbuilder</b> based on the environment variable DIST and, if set, the environment variable ARCH. <b>qemubuilder</b> can be selected instead by setting the environment variable BUILDER to &quot;qemubuilder&quot;, and <b>pbuilder</b> can be selected by setting BUILDER to &quot;pbuilder&quot;.</p>
<p>By default, <b>git-pbuilder</b> assumes the target distribution is &quot;sid&quot;, the same architecture as the <b>cowbuilder</b> default, and uses <i>/var/cache/pbuilder/base-sid.cow</i> if it exists. If it doesn't, <i>/var/cache/pbuilder/base.cow</i> is tried. If DIST is set, its value is the target distribution and <i>/var/cache/pbuilder/base-dist.cow</i> is used instead. If DIST is &quot;etch&quot; or &quot;ebo&quot;, <b>--debian-etch-workaround</b> is also passed to <b>cowbuilder</b>. If ARCH is set, its value is the target architecture and <i>/var/cache/pbuilder/base-dist-arch.cow</i> is used, with <i>dist</i> being set to &quot;sid&quot; if DIST was not set.</p>
<p>If <b>qemubuilder</b> is used as the builder, no base directory is used. Instead, <b>qemubuilder</b> is invoked with the <b>--config</b> option pointing to the file <i>/var/cache/pbuilder/qemubuilder-arch-dist.conf</i></p>
<p>If <b>pbuilder</b> is used as the builder, <b>git-pbuilder</b> instead looks for <i>/var/cache/pbuilder/base-sid.tgz</i> by default and <i>/var/cache/pbuilder/base.tgz</i> if it doesn't exist. If DIST or ARCH are set, they are used to form the expected name of the tgz file in the same way as they're used to form the expected base directory for <b>cowbuilder</b>. Similar to <b>cowbuilder</b>, <b>--debian-etch-workaround</b> is passed to <b>pbuilder</b> if from the DIST setting it looks like the target distribution is etch.</p>
<p>If <b>git-pbuilder</b> is invoked via a name that starts with &quot;git-*-&quot;, the part between the hyphens is taken to be the default name of the builder to use. However, &quot;pbuilder&quot; is mapped to <b>cowbuilder</b> for backward compatibility; if you want to use <b>pbuilder</b>, you have to explicitly set BUILDER. The part after the last hyphen is taken to be the default distribution (if it contains no additional hyphen) or the default distribution followed by the default architecture (if it contains a hyphen). One can therefore create symlinks like &quot;git-pbuilder-squeeze&quot; pointing to <b>git-pbuilder</b> and use that name when wanting to use a distribution of &quot;squeeze&quot;, or &quot;git-qemubuilder-sid-armel&quot; to use <b>qemubuilder</b> to build for the &quot;armel&quot; architecture and the &quot;sid&quot; distribution. Explicit settings of BUILDER, DIST, or ARCH always override any guesses from the command name. (But note that <b>gbp buildpackage</b> does not pass on environment variables when run with <b>--git-pbuilder</b>; see below.)</p>
<p>Any arguments are passed as-is to <b>dpkg-buildpackage</b> via the <b>--debbuildopts</b> option to <b>pdebuild</b>. To pass arguments to the builder instead, put them in the environment variable GIT_PBUILDER_OPTIONS.</p>
<p>To disable all attempts to discover the base path, tarball, or configuration file and set up the pbuilder options and instead rely on the settings in .pbuilderrc, set GIT_PBUILDER_AUTOCONF to &quot;no&quot;.</p>
<p>Normally, one does not run this script directly. Instead, it's used as the builder script for <b>gbp buildpackage</b> via the <b>--git-pbuilder</b> command-line option. When run this way, you should use the <b>--git-dist</b>, <b>--git-arch</b>, <b>--git-qemubuilder</b>, <b>--git-pbuilder-autoconf</b>, and <b>--git-pbuilder-options</b> flags instead of setting the DIST, ARCH, BUILDER, GIT_PBUILDER_AUTOCONF, and GIT_PBUILDER_OPTIONS environment variables. See <b>gbp-buildpackage</b>(1) for more information.</p>
<p>Alternately, <b>git-pbuilder</b> may be called with an argument of &quot;update&quot;, &quot;create&quot;, or &quot;login&quot;. In this case, it calls <b>cowbuilder</b> (or the configured builder as described above) using <b>sudo</b> and passes the corresponding command to the builder, using the same logic as above to determine the base directory and distribution. If the distribution (set in DIST) ends in &quot;-backports&quot;, one of the following will be added as an <b>--othermirror</b> parameter to the builder:</p>

<pre>    deb http://ftp.debian.org/debian $DIST main
    deb http://backports.debian.org/debian-backports $DIST main
</pre>
<p>The first will be used for most distributions, and the second for &quot;squeeze-backports&quot;. If the distribution ends in &quot;-lts&quot;, the following will be added as an <b>--othermirror</b> parameter to the builder:</p>

<pre>    deb http://ftp.debian.org/debian $DIST main
</pre>
<p>to support building for Long Term Support releases.</p>
<p>Any additional arguments to <b>git-pbuilder</b> are passed along to the builder. Due to how <b>sudo</b> works, invoking the builder with an action will not read the user's <i>.pbuilderrc</i> by default, so in this case <b>git-pbuilder</b> will add an explicit <b>--configfile</b> option pointing to the user's <i>.pbuilderrc</i> if it exists.</p>
<p>If you use <b>git-pbuilder</b> with one of these arguments, you must have the &quot;sudo&quot; package installed, and you must configure <b>sudo</b> to let the current user run the appropriate builder command.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ARCH</dt> 
<dd>Sets the target architecture. For a <b>cowbuilder</b> builder, this sets the base path and it is also passed as the <b>--architecture</b> option. With <b>qemubuilder</b>, this controls the path to the configuration file. With <b>pbuilder</b>, this sets the tgz path and is passed as <b>--architecture</b>.</dd> 
<dt>BUILDER</dt> 
<dd>Sets the builder to use. The only supported settings are &quot;cowbuilder&quot; (the default), &quot;qemubuilder&quot;, and &quot;pbuilder&quot;.</dd> 
<dt>COWBUILDER_BASE</dt> 
<dd>Set this environment variable to change the default location for the cowbuilder base directories (<i>/var/cache/pbuilder</i>).</dd> 
<dt>DIST</dt> 
<dd>Sets the target distribution. This is used primarily to determine the base path for <b>cowbuilder</b> or <b>pbuilder</b> or the configuration file path for <b>qemubuilder</b>, but it's also used to determine whether to pass <b>--debian-etch-workaround</b> to <b>cowbuilder</b> or <b>pbuilder</b>.</dd> 
<dt>GIT_PBUILDER_AUTOCONF</dt> 
<dd>If set to &quot;no&quot;, disable the logic that constructs the base path, tarball, or configuration file and all other logic to determine the options to pass to the builder. Instead, just run the configured builder and assume its configuration is handled elsewhere (such as in <i>.pbuilderrc</i>). This also suppresses setting <b>--buildresult</b>, so the user will need to ensure that the configuration still puts packages where <b>gbp buildpackage</b> expects them.</dd> 
<dt>GIT_PBUILDER_DEBUG</dt> 
<dd>Set this environment variable to get additional debugging output like how cowbuilder is invoked.</dd> 
<dt>GIT_PBUILDER_OPTIONS</dt> 
<dd>Add additional options for the builder. These options are passed as-is to <b>cowbuilder</b>, <b>qemubuilder</b>, or <b>pbuilder</b> via <b>pdebuild</b>. The contents of this variable will undergo shell expansion, so any arguments containing shell metacharacters or whitespace need to be quoted in the value of the environment variable.</dd> 
<dt>GIT_PBUILDER_OUTPUT_DIR</dt> 
<dd>Where to put the result of the build. The default is &quot;..&quot; (the parent directory). This setting is ignored if GIT_PBUILDER_AUTOCONF is set to &quot;no&quot;.</dd> 
<dt>GIT_PBUILDER_PDEBUILDOPTIONS</dt> 
<dd>Add additional options for <b>pdebuild</b> itself (such as <b>--use-pdebuild-internal</b>). The contents of this variable will undergo shell expansion, so any arguments containing shell metacharacters or whitespace need to be quoted in the value of the environment variable.</dd> 
<dt>PBUILDER_BASE</dt> 
<dd>Set this environment variable to change the default location for the pbuilder tgz files (<i>/var/cache/pbuilder</i>) when BUILDER is set to &quot;pbuilder&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/cache/pbuilder/base-sid.cow</dt> 
 
<dt>/var/cache/pbuilder/base.cow</dt> 
<dd>The default &quot;cowbuilder --basepath&quot; directories, searched for in that order, if neither DIST nor ARCH is set.</dd> 
<dt>/var/cache/pbuilder/base-sid-$ARCH.cow</dt> 
<dd>The &quot;cowbuilder --basepath&quot; directory used if ARCH is set and DIST is not set.</dd> 
<dt>/var/cache/pbuilder/base-$DIST.cow</dt> 
<dd>The &quot;cowbuilder --basepath&quot; directory used if DIST is set and ARCH is not.</dd> 
<dt>/var/cache/pbuilder/base-$DIST-$ARCH.cow</dt> 
<dd>The &quot;cowbuilder --basepath&quot; directory used if DIST and ARCH are both set.</dd> 
<dt>/var/cache/pbuilder/base-sid.tgz</dt> 
 
<dt>/var/cache/pbuilder/base.tgz</dt> 
 
<dt>/var/cache/pbuilder/base-sid-$ARCH.tgz</dt> 
 
<dt>/var/cache/pbuilder/base-$DIST.tgz</dt> 
 
<dt>/var/cache/pbuilder/base-$DIST-$ARCH.tgz</dt> 
<dd>Similar to the above, the &quot;pbuilder --basetgz&quot; path used for various settings of DIST and ARCH if BUILDER is set to &quot;pbuilder&quot;.</dd> 
<dt>/var/cache/pbuilder/qemubuilder-$ARCH-$DIST.conf</dt> 
<dd>The &quot;qemubuilder --config&quot; file used. $ARCH defaults to &quot;armel&quot; and $DIST defaults to &quot;sid&quot; if not set.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cowbuilder</b>(8), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b>gbp-buildpackage</b>(1), <b>pbuilder</b>(8), <b>pdebuild</b>(1), <b>qemubuilder</b>(8), <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8)</p>
<p>The latest version of this script is available from &lt;http://www.eyrie.org/~eagle/software/scripts/&gt;.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p>
