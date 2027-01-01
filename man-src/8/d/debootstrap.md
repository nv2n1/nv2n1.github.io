---
title: "debootstrap(8)"
name: "debootstrap"
section: "8"
letter: "d"
url: "/docs/linux/man/8-debootstrap/"
description: "debootstrap – Bootstrap a basic Debian system"
---

<p>debootstrap – Bootstrap a basic Debian system</p> <h2>SYNOPSIS</h2>
<p>debootstrap [OPTION...] SUITE TARGET [MIRROR [SCRIPT]]</p><p>debootstrap [OPTION...] --second-stage</p><h2>DESCRIPTION</h2>
<p><b>debootstrap</b> bootstraps a basic Debian system of <i>SUITE</i> into <i>TARGET</i> from <i>MIRROR</i> by running <i>SCRIPT</i>. <i>MIRROR</i> can be an http:// or https:// URL, a file:/// URL, or an ssh:/// URL.</p>
<p>The <i>SUITE</i> may be a release code name (eg, sid, stretch, jessie) or a symbolic name (eg, unstable, testing, stable, oldstable)</p>
<p>Notice that file:/ URLs are translated to file:/// (correct scheme as described in RFC1738 for local filenames), and file:// will <b>not</b> work. ssh://USER@HOST/PATH URLs are retrieved using <b>scp</b>; use of <b>ssh-agent</b> or similar is strongly recommended.</p>
<p><b>Debootstrap</b> can be used to install Debian in a system without using an installation disk but can also be used to run a different Debian flavor in a <b>chroot</b> environment. This way you can create a full (minimal) Debian installation which can be used for testing purposes (see the <b>EXAMPLES</b> section). If you are looking for a chroot system to build packages please take a look at <b>pbuilder</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--arch=ARCH</b></dt> 
<dd>Set the target architecture (use if dpkg isn't installed). See also --foreign.</dd> 
<dt><b>--include=alpha,beta</b></dt> 
<dd>Comma separated list of packages which will be added to download and extract lists.</dd> 
<dt><b>--exclude=alpha,beta</b></dt> 
<dd>Comma separated list of packages which will be removed from download and extract lists. WARNING: you can and probably will exclude essential packages, be careful using this option.</dd> 
<dt><b>--extra-suites=alpha,beta</b></dt> 
<dd>Also use packages from the listed suites of the archive.</dd> 
<dt><b>--components=alpha,beta</b></dt> 
<dd>Use packages from the listed components of the archive.</dd> 
<dt><b>--no-resolve-deps</b></dt> 
<dd>By default, debootstrap will attempt to automatically resolve any missing dependencies, warning if any are found. Note that this is not a complete dependency resolve in the sense of dpkg or apt, and that it is far better to specify the entire base system than rely on this option. With this option set, this behaviour is disabled.</dd> 
<dt><b>--log-extra-deps</b></dt> 
<dd>If you want to record additional dependencies when resolving package dependencies, set this option to track them through debootstrap.log.</dd> 
<dt><b>--variant=minbase|buildd|fakechroot</b></dt> 
<dd>Name of the bootstrap script variant to use. Currently, the variants supported are minbase, which only includes <i>required</i> packages and apt; buildd, which installs the build-essential packages and fakechroot, which installs the packages without root privileges. The default, with no <b>--variant=X</b> argument, is to create a base Debian installation with all packages of priority <i>required</i> and <i>important</i>, including apt.</dd> 
<dt><b>--merged-usr</b></dt> 
<dd>Create /{bin,sbin,lib}/ symlinks pointing to their counterparts in /usr/. (Default for most variants and suites.)</dd> 
<dt><b>--no-merged-usr</b></dt> 
<dd>Do not create /{bin,sbin,lib}/ symlinks pointing to their counterparts in /usr/. (Default for the buildd variant of Debian 12 'bookworm' or older, and all variants of Debian 9 'stretch' or older.)</dd> 
<dt><b>--keyring=KEYRING</b></dt> 
<dd>Override the default keyring for the distribution being bootstrapped, and use <i>KEYRING</i> to check signatures of retrieved Release files.</dd> 
<dt><b>--no-check-sig</b></dt> 
<dd>Disables checking OpenPGP signatures of retrieved Release files. Supported since 1.0.139.</dd> 
<dt><b>--no-check-gpg</b></dt> 
<dd>Deprecated alias for &quot;<b>--no-check-sig</b>&quot;.</dd> 
<dt><b>--force-check-sig</b></dt> 
<dd>Forces checking OpenPGP Release file signatures, disabling automatic fallback to HTTPS in case of a missing keyring. Incompatible with the previous option. Supported since 1.0.139.</dd> 
<dt><b>--force-check-gpg</b></dt> 
<dd>Deprecated alias for &quot;<b>--force-check-sig</b>&quot;.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Produce more info about downloading.</dd> 
<dt><b>--print-debs</b></dt> 
<dd>Print the packages to be installed, and exit. Note that an empty or non-existing TARGET directory must be specified so that debootstrap can download Packages files to determine which packages should be installed, and to resolve dependencies. The TARGET directory will be deleted unless --keep-debootstrap-dir is specified.</dd> 
<dt><b>--download-only</b></dt> 
<dd>Download packages, but don't perform installation.</dd> 
<dt><b>--foreign</b></dt> 
<dd>Do the initial unpack phase of bootstrapping only, for example if the target architecture does not match the host architecture. A copy of debootstrap sufficient for completing the bootstrap process will be installed as /debootstrap/debootstrap in the target filesystem. You can run it with the <b>--second-stage</b> option to complete the bootstrapping process.</dd> 
<dt><b>--second-stage</b></dt> 
<dd>Complete the bootstrapping process. Other arguments are generally not needed.</dd> 
<dt><b>--second-stage-target=DIR</b></dt> 
<dd>Run second stage in a subdirectory instead of root. (can be used to create a foreign chroot) (requires --second-stage)</dd> 
<dt><b>--keep-debootstrap-dir</b></dt> 
<dd>Don't delete the /debootstrap directory in the target after completing the installation.</dd> 
<dt><b>--cache-dir=DIR</b></dt> 
<dd>Cache .deb files under directory. It should be an absolute path.</dd> 
<dt><b>--unpack-tarball=FILE</b></dt> 
<dd>Acquire .debs from gzipped tarball FILE (specified with absolute path) instead of downloading via HTTP(S).</dd> 
<dt><b>--make-tarball=FILE</b></dt> 
<dd>Instead of bootstrapping, make a gzipped tarball (written to FILE) of the downloaded packages. The resulting tarball may be passed to a later <b>--unpack-tarball</b>. Note that an empty or non-existing TARGET directory must be specified so that debootstrap can download packages to prepare the tarball. The TARGET directory will be deleted unless --keep-debootstrap-dir is specified.</dd> 
<dt><b>--debian-installer</b></dt> 
<dd>Used for internal purposes by the debian-installer</dd> 
<dt><b>--extractor=TYPE</b></dt> 
<dd>Override automatic .deb extractor selection to <i>TYPE</i>. Supported extractors are: dpkg-deb and ar.</dd> 
<dt><b>--no-check-certificate</b></dt> 
<dd>Do not check certificate against certificate authorities</dd> 
<dt><b>--ca-certificate</b></dt> 
<dd>Verify the server against the certificate stored in file (PEM)</dd> 
<dt><b>--certificate=FILE</b></dt> 
<dd>Use the client certificate stored in file (PEM)</dd> 
<dt><b>--private-key=FILE</b></dt> 
<dd>Read the private key from file</dd> 
<dt><b>--inrelease-path</b></dt> 
<dd>Determine the path to the InRelease file of the suite relative to the normal position of an InRelease file</dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>To setup a <i>stretch</i> system:</p>
<p> <br/> debootstrap stretch ./stretch-chroot http://deb.debian.org/debian</p>
<p> <br/> debootstrap stretch ./stretch-chroot file:///LOCAL_MIRROR/debian</p>
<p>Full process to create a complete Debian installation of <i>sid</i> (unstable) in a chroot:</p>
<p> <br/> main # debootstrap sid sid-root http://deb.debian.org/debian/ <br/> [ ... watch it download the whole system ] <br/> main # echo &quot;proc sid-root/proc proc defaults 0 0&quot; &gt;&gt; /etc/fstab <br/> main # mount proc sid-root/proc -t proc <br/> main # echo &quot;sysfs sid-root/sys sysfs defaults 0 0&quot; &gt;&gt; /etc/fstab <br/> main # mount sysfs sid-root/sys -t sysfs <br/> main # cp /etc/hosts sid-root/etc/hosts <br/> main # chroot sid-root /bin/bash</p> <h2>AUTHOR</h2>
<p><b>debootstrap</b> was written by Anthony Towns &lt;ajt@debian.org&gt;. This manpage was written by Matt Kraai &lt;kraai@debian.org&gt;.</p>
