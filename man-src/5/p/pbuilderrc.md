---
title: "pbuilderrc(5)"
name: "pbuilderrc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pbuilderrc/"
description: "pbuilderrc – configuration files for personal package builder"
---

<p>pbuilderrc – configuration files for personal package builder</p> <h2>DESCRIPTION</h2>
<p><b>/etc/pbuilderrc</b> contains default values used in the <b>pbuilder</b> program invocation.</p>
<p>The file itself is sourced by a shell script, so it is required that the file conforms to shell script conventions.</p>
<p>The environment variable <i>PBUILDER_OPERATION</i> contains the current operation mode of pbuilder, and can be used to do a conditional configuration. Possible values are <b>build</b>, <b>clean</b>, <b>create</b>, <b>debuild</b>, <b>dumpconfig</b>, <b>execute</b>, <b>login</b>, <b>update</b>.</p>
 <h2>FORMAT</h2>
<dl> 
<dt><b>APTCACHE=</b><i>/var/cache/pbuilder/aptcache</i></dt> 
<dd>Specify the location that the packages downloaded by apt should be cached. Setting this value to &quot;&quot; will cause caching to be turned off.</dd> 
<dt><b>APTCACHEHARDLINK=</b><i>yes</i></dt> 
<dd>Specify using hard links in apt cache handling. Changing this to no will disable hard linking and will copy the files. <p>It is advised to set this to <b>no</b> if you are using user-mode-linux.</p> </dd> 
<dt><b>APTCONFDIR=</b><i>/etc/apt</i></dt> 
<dd>Configures where the apt configuration files are copied from. By default, this value is empty, allowing the usual configuration options to take effect. Setting this variable overrides other options.  </dd> 
<dt><b>ARCHITECTURE=</b><i>`dpkg --print-architecture`</i></dt> 
<dd>Specifies the <b>build architecture</b> (as described in <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1)). It'll be the architecture used when creating the chroot, defaults to the <br/> system one. The supported values are the ones debootstrap supports.  </dd> 
<dt><b>AUTOCLEANAPTCACHE=</b><i>yes</i></dt> 
<dd>Always run with <b>--autocleanaptcache</b> option.</dd> 
<dt><b>AUTO_DEBSIGN=</b><i>yes</i></dt> 
<dd>When this value is set to yes, <b>pdebuild</b> will invoke debsign command after building.</dd> 
<dt><b>BASETGZ=</b><i>/var/cache/pbuilder/base.tgz</i></dt> 
<dd>Specifies the default location for the archived chroot image to be created and used. This is overridden with the option <b>--basetgz</b>.</dd> 
<dt><b>BINDMOUNTS=</b><i>directories-to-bind-mount[:internal-mountpoint]</i></dt> 
<dd>When this value is set, pbuilder will mount these directories using bind-mount. Different directories are space separated, a column can optionally specify a mount destination inside the chroot. <br/> Do not bind-mount <b>/</b>. <br/> An Example:  <pre>BINDMOUNTS=&quot;/home /mnt/test /home/joe/repo:/var/repo&quot;
    </pre> </dd> 
<dt><b>BUILDDIR=</b><i>/build</i></dt> 
<dd>The directory inside the chroot where the build happens. This directory will contain the build products; the source packages will be unpacked in a subdirectory therein contained, named <i>$srcpkg</i>-<i>$ver</i>, with <i>$ver</i> being the upstream part of the version, without epoch and debian revision. <p>Attention! Some directories — such as <b>/tmp</b> — are not safe to use since they can be world-writable, and external users can temper with the build process.</p> </dd> 
<dt><b>BUILDPLACE=</b><i>/var/cache/pbuilder/build/</i></dt> 
<dd>The default place which the chroot is constructed. <b>pbuilder</b> will use the directory <b>$BUILDPLACE$$</b>. which means, that it will use the directory and the PID to determine the directory to use. This should obtain an unique directory for concurrent runs of pbuilder in one machine. This is not guaranteed to happen on network shared drives, so be aware of this fact when playing with this option on NFS shared beowulf clusters. Change it to something like <i>/var/cache/pbuilder/build/$HOSTNAME/</i> when doing such a thing. <p><b>pbuilder clean</b> cleans up this directory.</p> </dd> 
<dt><b>BUILDRESULT=</b><i>/var/cache/pbuilder/result/</i></dt> 
<dd>Specify the default directory which the build result will be copied over to after the building. <p>Unlike the <b>--buildresult</b> command-line option the path is not canonicalized, so you should specify a full path, not a relative path.</p> </dd> 
<dt><b>EATMYDATA=</b><i>no</i></dt> 
<dd>Enable or disable the builtin eatmydata support. <br/> For this to work the library of the same architecture as the one inside the chroot has to be installed in the host.</dd> 
<dt><b>CCACHEDIR=</b><i></i></dt> 
<dd>Specifies where ccache will keep its cached compiler output. If this is specified, ccache will be installed upon pbuilder create or pbuilder update, <i>/usr/lib/ccache</i> will be prepended to the <b>PATH</b>, <b>CCACHEDIR</b> will be bind-mounted in the chroot, and <b>CCACHE_DIR</b> (ccache variable) will be set to <b>CCACHEDIR</b>. Note that files in <b>CCACHEDIR</b> are chowned to <b>BUILDUSERID</b> (1234 by default). <br/> <i>ccache</i> is disabled by default.</dd> 
<dt><b>BUILDRESULTUID=</b></dt> 
 
<dt><b>BUILDRESULTGID=</b></dt> 
<dd>Set the UID and GID of the files built as result. They probably need to be set to numeric UID values, so that it works the same inside the chroot and outside the chroot. <p>If sudo is used, the values specified by sudo is used. They are <b>SUDO_UID</b>, and <b>SUDO_GID</b>. The default value is <b>0</b></p> </dd> 
<dt><b>BUILDSOURCEROOTCMD=</b><i>fakeroot</i></dt> 
<dd>This option is used on invocation of fakeroot for <b>dpkg-buildpackage</b> in <b>pdebuild</b></dd> 
<dt><b>BUILDUSERID=</b><i>1234</i></dt> 
<dd>The uid to be used inside chroot. It should ideally not collide with user-id outside the chroot, to avoid user inside chroot having access to processes owned by the user id outside the chroot.</dd> 
<dt><b>BUILDUSERNAME=</b><i>pbuilder</i></dt> 
<dd>The user name of the user the build will run as. Specifying this will enable the use of fakeroot inside pbuilder. <p>Note that this will require fakeroot to be installed within the chroot, and fakeroot will automatically be installed. And <b>-rfakeroot</b> will be added to <b>DEBBUILDOPTS</b></p> </dd> 
<dt><b>COMPONENTS=</b><i>main</i></dt> 
<dd>Specify the default distribution components to use. This option is space-delimited, use quotes when listing multiple components. This option only affects when doing <b>pbuilder create</b> or when <b>--override-config</b> is specified for <b>pbuilder update</b> option.</dd> 
<dt><b>COMPRESSPROG=</b><i>gzip</i></dt> 
<dd>Program to use for compression of the base.tgz. The default is to use gzip, and any program that can be used to compress data using a pipe can be used. <p>If set to &quot;pigz&quot;, compression and decompression is gzip compatible but will use all available CPUs. <br/> If set to &quot;cat&quot;, there will be no compression at all (so compression/decompression will be a lot faster but takes much more space on the disk).</p> </dd> 
<dt><b>export http_proxy=</b><i>http://your-proxy:8080/</i></dt> 
<dd>Defines the proxy for http connection.</dd> 
<dt><b>export DEBIAN_BUILDARCH=</b><i>athlon</i></dt> 
<dd>Uses this variable as <b>DEBIAN_BUILDARCH</b>. This trick can be used for other environmental variables as well.</dd> 
<dt><b>DEBBUILDOPTS=</b><i></i></dt> 
<dd>The options given here will be passed on to <b>dpkg-buildpackage</b>. This can be useful e.g. for binary-only builds. The command-line option <b>--debbuildopts will be appended to any contents specified here but</b> may also be used to reset the list of options. <p>The default value is to build source and binary package.</p> </dd> 
<dt><b>DEBOOTSTRAPOPTS=</b><i>( '--variant=buildd' '--keyring' '/usr/share/keyrings/debian-archive-keyring.gpg' )</i></dt> 
<dd>When this option is set to <b>--variant=buildd</b> <b>pbuilder</b> will invoke <b>$DEBOOTSTRAP</b> with <b>--variant=buildd</b> option, which results in debootstrap creating a minimal chroot for buildd instead of trying to create a minimal installation chroot. <b>--keyring</b> is used to specify a keyring for debootstrap.</dd> 
<dt><b>APTKEYRINGS=</b><i>()</i></dt> 
<dd>Additional keyrings to use for package verification with apt, not used for debootstrap (use <b>$DEBOOTSTRAPOPTS</b>). Use this to add (local) signed repositories. By default the debian-archive-keyring package inside the chroot is used. <p>Keyrings are copied into <i>/etc/apt/trusted.gpg.d</i> in the chroot. APT supports it since version 0.7.25.1, firstly available in the Debian release codenamed &quot;squeeze&quot; (released on 2011). For older chroots, use a <b>G</b> hook to run <b>apt-key</b> manually.</p> </dd> 
<dt><b>DEBOOTSTRAP=</b><i>debootstrap</i></dt> 
<dd>Use this option to switch the implementation of debootstrap. Known implementations of debootstrap are <b>cdebootstrap</b> and <b>debootstrap</b></dd> 
<dt><b>export DEBIAN_FRONTEND=</b><i>noninteractive</i></dt> 
<dd>Sets interactiveness of pbuilder run. Setting this value to blank will cause the pbuilder run to be interactive. Change this value when noninteractive upgrades do not work.</dd> 
<dt><b>DISTRIBUTION=</b><i>sid</i></dt> 
<dd>Specify the default distribution to use. This option only affects when doing <b>pbuilder create</b> or when <b>--override-config</b> is specified for <b>pbuilder update</b> option.</dd> 
<dt><b>EXTRAPACKAGES=</b><i>&quot;ccache lintian XXX&quot;</i></dt> 
<dd>Specifies extra packages which the system should install in the chroot on <b>pbuilder create</b>. This is a space-delimited list. Also this is installed on <b>pbuilder update</b></dd> 
<dt><b>HOOKDIR=</b><i>/usr/lib/pbuilder/hooks</i></dt> 
<dd>Specifies the default location for the user hooks directory. This is overridden with the option <b>--hookdir</b>. <p>If this is specified, hooks are searched for in the chroot, when running <b>pbuilder</b>. If it is not defined, or is an empty string, hooks are not executed.</p> <p>For details, see <b>pbuilder(8)</b></p> </dd> 
<dt><b>LOGLEVEL=</b><i>I</i></dt> 
<dd>Specify how much output you want from pbuilder, valid values are <b>E</b> (errors only), <b>W</b> (errors and warnings), <b>I</b> (errors, warnings and informational) and <b>D</b> (everything including some debug messages).</dd> 
<dt><b>USECOLORS=</b><i>auto</i></dt> 
<dd>Specify whether you'd like to see colored output from pbuilder. Valid values are <b>auto</b> (to try to automatically detect whether the terminal supports them), <b>yes</b> (to always use colors), and <b>no</b> (to never use colors).</dd> 
<dt><b>MIRRORSITE=</b><i>http://www.jp.debian.org/debian</i></dt> 
<dd>Specify the mirror site which contains the main Debian distribution. <p>Note that you cannot really use <b>file:/</b> kind of URL, because the location needs to be accessible from within the chroot.</p> </dd> 
<dt><b>OTHERMIRROR=</b><i>deb http://xxx/xxx/ ./ </i><b>[|</b><i> other deb lines... </i><b>]</b></dt> 
<dd>The lines which is added to the sources.list, delimited with <b>|</b> Like: <br/> <b>deb http://local/mirror sid main|deb file:/usr/local/mirror ./</b> <p>The deb lines here are the ones that will appear at the top of the <b>sources.list</b> inside the chroot. Be sure to follow the syntax rules of <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5). These lines appear at the beginning of the constructed sources file, so this is the place to list your <b>local</b> mirror sites; apt will then use them in preference to the ones listed in <b>MIRRORSITE .</b></p> <p>To make changes on mirror site effective on <b>update</b> <b>--override-config</b> needs to be specified.</p> </dd> 
<dt><b>PDEBUILD_PBUILDER=</b><i>pbuilder</i></dt> 
<dd>Specify what pbuilder implementation to use for pdebuild. The currently possible values are <b>pbuilder</b> and <b>cowbuilder</b></dd> 
<dt><b>PKGNAME_LOGFILE_EXTENSION=</b><i>_$(dpkg --print-architecture).build</i></dt> 
<dd>The extension of filename used in pkgname-logfile option.</dd> 
<dt><b>PKGNAME_LOGFILE=</b><i>yes</i></dt> 
<dd>Always run with <b>--pkgname-logfile</b> option, and create a logfile named after the package name.</dd> 
<dt><b>PBUILDERROOTCMD=</b><i>sudo -E</i></dt> 
<dd>This option is used on invocation of <b>pbuilder build</b> in <b>pdebuild</b></dd> 
<dt><b>PBUILDERSATISFYDEPENDSCMD=</b><i>/usr/lib/pbuilder/pbuilder-satisfydepends</i></dt> 
<dd>This option is used by various parts of pbuilder to satisfy (i.e. install) the build-dependencies of a package. These are the available implementations: <p><i>pbuilder-satisfydepends-apt</i> the newest implementation, which leverage the ability of apt 1.4 to satisfy build dependencies and build conflicts from a .dsc; useful since it's pretty fast and doesn't require the installation of any non-required package in the chroot, nor of dummy packages.</p> <p><i>pbuilder-satisfydepends-experimental</i> might be useful to pull packages from repositories with a low APT Pin Priority (for example, Debian's experimental or stable-backports).</p> <p><i>pbuilder-satisfydepends-aptitude</i> will resolve build-dependencies and build-conflicts with aptitude which helps dealing with complex cases but does not support unsigned APT repositories.</p> <p><i>pbuilder-satisfydepends-gdebi</i> will resolve build-dependencies using gdebi, faster than classic implementation, and does not require installation of a dummy package like the aptitude implementation.</p> <p><i>pbuilder-satisfydepnds-classic</i> the &quot;classic&quot; implementation, which was the original implementation used by default until v0.172.</p> <p>The default is now &quot;aptitude&quot;.</p> </dd> 
<dt><b>PBUILDERSATISFYDEPENDSOPT=</b><i>()</i></dt> 
<dd>Array of flags to give to pbuilder-satisfydepends.  </dd> 
<dt><b>SOURCE_ONLY_CHANGES=</b><i>yes</i></dt> 
<dd>Specify whether to generate an additional .changes file for a source-only upload, whilst still producing a full .changes file for any binary packages built.  </dd> 
<dt><b>ALLOWUNTRUSTED=</b><i>no</i></dt> 
<dd>Allow untrusted (no key installed) and unsigned repositories. <b>Warning:</b> Enabling this option may allow remote attackers to compromise the system. Better use signed repositories and <b>$APTKEYRINGS</b> to add the key(s).  </dd> 
<dt><b>APTGETOPT=</b><i>()</i></dt> 
<dd>Extra flags to give to apt-get.  </dd> 
<dt><b>APTITUDEGETOPT=</b><i>()</i></dt> 
<dd>Extra flags to give to aptitude.  </dd> 
<dt><b>DEBDELTA=</b><i>no</i></dt> 
<dd>Enable use of debdelta to download the needed updated in the chroot, if debdelta is already installed.  </dd> 
<dt><b>REMOVEPACKAGES=</b><i>lilo</i></dt> 
<dd>Specify the packages to be removed on creation of <b>base.tgz</b> Leaving lilo in the chroot is like keeping a timebomb...</dd> 
<dt><b>TIMEOUT_TIME=</b><i>2h</i></dt> 
<dd>Sets timeout time. Build will be stopped with SIGTERM after the set time.</dd> 
<dt><b>USEDEVFS=</b><i>no</i></dt> 
<dd>Whether to mount a devfs or not. Has no effect on kFreeBSD, as a devfs (and fdescfs for <b>/dev/fd</b>) is always used.</dd> 
<dt><b>USEDEVPTS=</b><i>yes</i></dt> 
<dd>Specify <b>yes</b> when it is desired to mount <b>/dev/pts</b> interface. It is usually a good idea, since there are many software which fail miserably when there is no <b>/dev/pts</b> being mounted.</dd> 
<dt><b>USESYSFS=</b><i>yes</i></dt> 
<dd>Whether to mount a sysfs (linsysfs for kFreeBSD) in <b>/sys</b> or not. Has no effect on GNU/Hurd hosts, where sysfs is not available. It is usually a good idea, since there are several software which require <b>/sys</b> being populated.</dd> 
<dt><b>USENETWORK=</b><i>no</i></dt> 
<dd>Specify <b>yes</b> when you do not want to disable network access during build. Network is not available on a Debian buildd, so you might want to keep the default. Disabling network access currently only works on Linux.</dd> 
<dt><b>USECGROUP=</b><i>yes</i></dt> 
<dd>Specify <b>yes</b> to use a cgroup to isolate build processes, so that any stray processes from the build can be cleaned up afterwords. This currently only works on Linux systems running systemd.</dd> 
<dt><b>USESHM=</b><i>yes</i></dt> 
<dd>Specify <b>yes</b> when it is desired to mount <b>/dev/shm</b> mount point. It is usually a good idea in order to work with software that expects shm to work. <br/> <b>/run/shm</b> will be configured as a symbolic link to <b>/dev/shm</b>. <br/> This option used to be named <b>USERUNSHM</b>, for compatibility purpose the old name is still supported, and if set it'll override any <b>USESHM</b>. <br/> Has no effect on GNU/Hurd hosts due to bugs in <b>/hurd/tmpfs</b>; since /dev is always bind-mounted, the host's <b>/dev/shm</b> will be used.  </dd> 
<dt><b>USE_PDEBUILD_INTERNAL=</b><i>yes</i></dt> 
<dd>When this option is set to <i>yes</i> <b>pdebuild-internal</b> implementation of <b>pdebuild</b> is used.</dd> 
<dt><b>USEPROC=</b><i>yes</i></dt> 
<dd>Specify <b>yes</b> when it is desired to mount <b>/proc</b> interface. It is usually a good idea, since there are many software which fail miserably when there is no <b>/proc</b> being mounted.</dd> 
<dt><b>ADDITIONAL_BUILDRESULTS=</b><i>(foo &quot;bar*&quot; &quot;baz\ biz&quot;)</i></dt> 
<dd>Array of additional files to copy out of the build area. <br/> In case a wildcard is needed (e.g. <b>*.changes</b>) quote it to have the wildcard escaped and not expanded at configuration load time, but instead expanded at run time when the additional build artifacts are exported. Spaces in file names needs to be escaped by using a \ or a wildcard to match the space.  </dd> 
<dt><b>CONFDIR=</b><i>/etc/pbuilder/conf_files</i></dt> 
<dd><b>pbuilder</b> copies some configuration files (like <b>/etc/hosts</b> or <b>/etc/hostname</b>) from the host system into the chroot. If the directory specified here exists and contains one of the copied files (without the leading /etc) that file will be copied from here instead of the system one.</dd> 
<dt><b>BUILD_HOME=</b><i>/nonexistent</i></dt> 
<dd>Set the what the <b>HOME</b> environment variable points to during the builds. It defaults to a non-existing directory to prevent builds from writing to HOME, which is reserved to users. If you need a working HOME you can set it to <b>$BUILDDIR</b> instead.</dd> 
<dt><b>BINNMU_MAINTAINER=</b><i></i></dt> 
<dd>Set the value of the maintainer name and email in the changelog during binNMU. Such value is then copied to the Changed-By field of the .changes file. Can be set at run time with the <b>--bin-nmu-maintainer</b> command line option.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Initial coding, and main maintenance is done by Junichi Uekawa &lt;dancer@debian.org&gt;. User hooks code added by Dale Amon &lt;amon@vnl.com&gt;</p>
<p>The homepage is available at <b>https://pbuilder-team.pages.debian.net/pbuilder/</b></p> <h2>FILES</h2>
<p><i>/etc/pbuilderrc, $HOME/.pbuilderrc</i></p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/pbuilder/pbuilder-doc.html</b>, <b>cowbuilder</b>(8), <b>pbuilder</b>(8), <b>pdebuild</b>(1)</p>
