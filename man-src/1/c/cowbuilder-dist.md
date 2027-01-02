---
title: "cowbuilder-dist(1)"
name: "cowbuilder-dist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cowbuilder-dist/"
description: "pbuilder-dist, cowbuilder-dist – multi-distribution pbuilder/cowbuilder wrapper"
---

<p>pbuilder-dist, cowbuilder-dist – multi-distribution pbuilder/cowbuilder wrapper</p>
 <h2>SYNOPSIS</h2>
<p>pbuilder-dist distribution [architecture] operation [options] [...]</p><p>cowbuilder-dist distribution [architecture] operation [options] [...]</p><h2>DESCRIPTION</h2>
<p><b>pbuilder-dist</b> is a wrapper that makes it easy to use pbuilder with many different versions of Ubuntu and/or Debian.</p>
<p>It is common to symlink this script in order to give it many names in the form of <b>pbuilder-</b><i>distribution</i><b></b> or <b>pbuilder-</b><i>distribution</i>-<i>architecture</i>, like for example <b>pbuilder-feisty</b>, <b>pbuilder-sid</b>, <b>pbuilder-gutsy-i386</b>, etc.</p>
<p>The same applies to <b>cowbuilder-dist</b>, which uses cowbuilder. The main difference between both is that pbuilder compresses the created chroot as a tarball, thus using less disc space but needing to uncompress (and possibly compress) its contents again on each run, and cowbuilder doesn't do this.</p>
 <h2>USAGE</h2>
<p>There are many arguments listed on the synopsis; each of them, if used, has to be used exactly in the same order as it appears there. In case you renamed the script to <b>pbuilder-</b><i>distribution</i><b></b>, do not use the <b>distribution</b> parameter; same with <b>i386</b> / <b>amd64</b> if the name also contains -<i>architecture</i>.</p>
<dl> 
<dt><b>distribution</b></dt> 
<dd>Replace this with the codename of the version of Ubuntu or Debian you want to use.</dd> 
<dt><b>architecture</b></dt> 
<dd>This optional parameter will attempt to construct a chroot in a foreign architecture. For some architecture pairs (e.g. i386 on an amd64 install), the chroot will be created natively. For others (e.g. arm64 on an amd64 install), qemu-user-static will be used. Note that some combinations (e.g. amd64 on an i386 install) require special separate kernel handling, and may break in unexpected ways.</dd> 
<dt><b>operation</b></dt> 
<dd>Replace this with the action you want <b>pbuilder</b> to do (create, update, build, clean, login or execute). If you don't specify any action, but the next argument is a .dsc file, it will assume that it should build. Check its manpage for more details.</dd> 
<dt><b>[...]</b></dt> 
<dd>Replace this with other parameters, if needed. For example, if <b>build</b> is the option, you will need to also specify a .dsc file. As a special feature, if you specify a .dsc file you can skip the <b>build</b> option and this script will automatically assume that building is the action you want to do.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--main-only</b> (deprecated: <b>mainonly</b>)</dt> 
<dd>If you specify this option, only packages from the <i>main</i> (in Debian) or <i>main</i> and <i>restricted</i> (in Ubuntu) components will be used. By default, all official components are enabled. This only has effect when creating a new environment.</dd> 
<dt><b>--debug-echo</b></dt> 
<dd>The generated <b>pbuilder</b>/<b>cowbuilder</b> command will be printed to the standard output instead of being executed. This is useful for debugging.</dd> 
<dt><b>--buildresult</b> <b>DIRECTORY</b> (pbuilder-dist only)</dt> 
<dd>If this option is specified, the resultant files of the <b>pbuilder</b> build are placed in <b>DIRECTORY</b>.</dd> 
<dt><b>--release-only</b></dt> 
<dd>Only use the release pocket. Default for development releases.</dd> 
<dt><b>--security-only</b></dt> 
<dd>Only use the release and security pockets. Suitable environment for preparing security updates.</dd> 
<dt><b>--updates-only</b></dt> 
<dd>Only use the release, security, and updates pocket. Not the proposed-updates pocket.</dd> 
<dt><b>--backports</b></dt> 
<dd>Also use the backports archive..  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pbuilder-dist gutsy create</dt> 
<dd>Creates a <b>pbuilder</b> environment for Ubuntu Gutsy, with all components enabled.</dd> 
<dt>pbuilder-sid --main-only create</dt> 
<dd>Creates a <b>pbuilder</b> environment for Debian Sid, with only the main component.</dd> 
<dt>pbuilder-feisty build ./sample_1.0-0ubuntu1.dsc</dt> 
<dd>Builds the specified package on an already existing Ubuntu Feisty environment.</dd> 
<dt>pbuilder-dist feisty withlog build ./sample_1.0-0ubuntu1.dsc</dt> 
<dd>Same as above, but stores <b>pbuilder</b>'s output on a file.</dd> 
<dt>pbuilder-etch i386 update</dt> 
<dd>Updates an existing i386-architecture Debian Etch environment on an amd64 system.</dd> 
<dt>cowbuilder-experimental create</dt> 
<dd>Creates a <b>cowbuilder</b> environment for Debian Experimental.  </dd>
</dl> <h2>FILES AND ENVIRONMENT VARIABLES</h2>
<p>By default, <b>pbuilder-dist</b> will store all the files it generates in <b>~/pbuilder/</b>. This can be changed by setting the <b>PBUILDFOLDER</b> environment variable. If the directory doesn't exist, it will be created on the run.</p>
<p>A file with the log of the last operation, called last_operation.log, will be saved in the results subdirectory of each build environment.</p>
<p>The default authentication method is <b>sudo</b>. You can change this by setting the <b>PBUILDAUTH</b> variable.</p>
<p>By default, <b>pbuilder-dist</b> use the master Debian and Ubuntu mirrors. The pbuilder <b>MIRRORSITE</b> and <b>OTHERMIRROR</b> variables are supported, as are the standard ubuntu-dev-tools variables: <b>UBUNTUTOOLS_DEBIAN_MIRROR</b>, <b>PBUILDER_DIST_DEBIAN_MIRROR</b>, <b>UBUNTUTOOLS_DEBSEC_MIRROR</b>, <b>PBUILDER_DIST_DEBSEC_MIRROR</b>, <b>UBUNTUTOOLS_UBUNTU_MIRROR</b>, <b>PBUILDER_DIST_UBUNTU</b>, <b>UBUNTUTOOLS_UBUNTU_PORTS_MIRROR</b>, and <b>PBUILDER_DIST_UBUNTU_PORTS_MIRROR</b>. See <b>ubuntu-dev-tools</b> (5) for details.</p>
<p>You may also want to know that <b>pbuilder-dist</b> exports <b>DIST</b> and <b>ARCH</b> environment variables to the invoked process, containing the name of the distribution and the architecture targeted by the current build. You can make use of them, for example, in <b>pbuilderrc</b>.</p>
 <h2>BUGS</h2>
<p>If you experience any problem with this script contact me on rainct@ubuntu.com or file a bug at https://bugs.launchpad.net/ubuntu/+source/ubuntu-dev-tools.</p>
<p>Please ensure first that the problem is really this script and not an issue with <b>pbuilder</b> or <b>cowbuilder</b> themselves.</p>
 <h2>SEE ALSO</h2>
<p><b>pbuilder</b>(1), <b>pbuilderrc</b>(5), <b>cowbuilder</b>(1), <b>ubuntu-dev-tools</b>(5).</p>
 <h2>AUTHORS</h2>
<p><b>pbuilder-dist</b> and this manual page were written by Siegfried-A. Gevatter &lt;rainct@ubuntu.com&gt;, with contributions from Iain Lane &lt;iain@orangesquash.org.uk&gt;, Emmet Hikory &lt;persia@ubuntu.com&gt; and others.</p>
<p><b>pbuilder-dist</b> is released under the GNU General Public License, version 2 or later.</p>
