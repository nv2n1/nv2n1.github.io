---
title: "pdebuild(1)"
name: "pdebuild"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdebuild/"
description: "pdebuild – pbuilder way of doing debuild"
---

<p>pdebuild – pbuilder way of doing debuild</p> <h2>SYNOPSIS</h2>
<pre><code>pdebuild [pdebuild options] -- [pbuilder options]</code></pre><h2>DESCRIPTION</h2>
<p>A convenience program for <b>pbuilder</b> which invokes pbuilder after obtaining appropriate root privilege in a Debian source directory. One must be inside the source tree containing the <b>debian</b> directory.</p>
<p>By default, build log file is stored in ../&lt;package&gt;_&lt;version&gt;_&lt;arch&gt;.build.</p>

 <h2>PDEBUILD OPTIONS</h2>
<p>The options have the form <b>--</b><i>option name</i> which modify the operation semantics as explained below. They are applied from left to right, and when options conflict, the option that appear later take precedence.</p>

<dl> 
<dt><b>--buildsourceroot [</b><i>fakeroot</i><b>]</b></dt> 
<dd>The command used to gain root privilege for invoking <b>debian/rules clean</b>  </dd> 
<dt><b>--pbuilderroot [</b><i>sudo -E</i><b>]</b></dt> 
<dd>The command used to gain root privilege for invoking pbuilder.  </dd> 
<dt><b>--pbuildersatisfydepends [</b><i>/usr/lib/pbuilder/pbuilder-satisfydepends</i><b>]</b></dt> 
<dd>The command used to satisfy (i.e. install) build-dependencies.  </dd> 
<dt><b>--architecture</b></dt> 
<dd> <p>Set architecture. This is currently required when it doesn't match the host architecture.</p>  </dd> 
<dt><b>--auto-debsign</b></dt> 
<dd> <p>Invoke debsign at the end of pdebuild process.</p>  </dd> 
<dt><b>--debsign-k [</b><i>key-id</i><b>]</b></dt> 
<dd>Pass <b>-k</b> option to debsign to specify which key-id to sign with.  </dd> 
<dt><b>--buildresult [</b><i>Directory for build results</i><b>]</b></dt> 
<dd> <p>The place where the build result is stored.</p> <p>Note that for pdebuild, buildresult needs to be specified as a pdebuild option on the command-line, not as a pbuilder option.</p> <p>Note that the default value for buildresult is what is defined for pbuilder, which is <b>/var/cache/pbuilder/result</b> and not <b>..</b></p>  </dd> 
<dt><b>--configfile [</b><i>Extra config file to use</i><b>]</b></dt> 
<dd> <p>The configuration file is used, and passed on to <b>pbuilder</b>.</p>  </dd> 
<dt><b>--debbuildopts [</b><i>options to pass to dpkg-buildpackage</i><b>]</b></dt> 
<dd> <p>The space-delimited list of options are passed to dpkg-buildpackage. This option appends to pbuilder option <b>--debbuildopts</b> and may also be used to reset the list of options by passing the empty string.</p> <p>Multiple options are delimited with spaces.</p> <p>Note that for pdebuild, <b>dpkg-source</b> is used to build the source package which is given to pbuilder. This option has no effect on the arguments used to build this source package, but will control whether the <b>clean</b> target is run first as usual, and any options for dpkg-genchanges will be passed on.</p>  </dd> 
<dt><b>--use-pdebuild-internal</b></dt> 
<dd>Uses a different implementation of pdebuild, which calls clean and build inside the chroot, using bind-mounts. <p><b>pdebuild-internal</b> tries to run debian/rules clean inside the chroot. To do so, the working directory is passed on inside the chroot, in the form of bind-mounting and <b>debuild</b> is run.</p> <p>This option will not protect the working directory and its parent directories from the build scripts.</p>  </dd> 
<dt><b>--logfile [</b><i>file to log</i><b>]</b></dt> 
<dd>Specifies the build logfile to create. The messages generated during execution will be written to the file, as well as standard output.  </dd> 
<dt><b>--pbuilder [</b><i>pbuilder</i><b>]</b></dt> 
<dd>Specifies which command to invoke as pbuilder.  </dd> 
<dt><b>--help</b></dt> 
<dd> <p>Show a brief help message.</p>  </dd> 
<dt><b>-- [</b><i>pbuilder options</i><b>]</b></dt> 
<dd> <p>After the <b>--</b> symbol, an arbitrary number of pbuilder options can be specified. See pbuilder(8) for a full list of options.</p>  <p>There is an exception that <b>--buildresult</b> needs to be specified as a pdebuild option before the <b>--</b> in order to be effective.</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/pbuilderrc</i></dt> 
<dd>The configuration file for pbuilder, used in pdebuild.  </dd> 
<dt><i>/usr/share/pbuilder/pbuilderrc</i></dt> 
<dd>The default configuration file for pbuilder, used in pdebuild.  </dd> 
<dt><i>${HOME}/.pbuilderrc</i></dt> 
<dd>Configuration file for pbuilder, used in pdebuild. It overrides <b>/etc/pbuilderrc</b>   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>pdebuild</b></dt> 
<dd>  <pre>$ pwd
/home/dancer/DEBIAN/cowdancer/cowdancer
$ ls debian/rules
debian/rules
$ pdebuild
dh clean
   dh_testdir
   dh_auto_clean
   dh_autoreconf_clean
   dh_clean
	.
	.
	.
dpkg-source: info: using source format '3.0 (native)'
dpkg-source: info: building cowdancer in cowdancer_0.84.tar.xz
dpkg-source: info: building cowdancer in cowdancer_0.84.dsc
	.
	.
	.
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>pdebuild will accept all options that pbuilder accepts as pdebuild option. However, unless the option is documented in the manual page, it may be ignored.</p>
 <h2>AUTHOR</h2>
<p>Initial coding and main maintenance is done by Junichi Uekawa &lt;dancer@debian.org&gt;.</p>
<p>The homepage is <b>http://pbuilder.alioth.debian.org</b></p>
 <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/pbuilder/pbuilder-doc.html</b>, <b>pbuilder</b>(8), <b>pbuilderrc</b>(5)</p>
