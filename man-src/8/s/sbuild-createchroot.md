---
title: "sbuild-createchroot(8)"
name: "sbuild-createchroot"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sbuild-createchroot/"
description: "sbuild-createchroot – create sbuild chroot"
---

<p>sbuild-createchroot – create sbuild chroot</p> <h2>SYNOPSIS</h2>
<p>sbuild-createchroot [-h|--help | -V|--version] [--verbose] [--arch=arch] [--chroot-prefix=prefix] [--chroot-suffix=suffix] [--chroot-mode=schroot|sudo|unshare] [--foreign] [--resolve-deps | --no-resolve-deps] [--merged-usr | --no-merged-usr | --auto-merged-usr] [--keep-debootstrap-dir] [--debootstrap=debootstrap] [--include=package1[,package2,[packagen]]] [--exclude=package1[,package2,[packagen]]] [--components=component1[,component2,[componentn]]] [--keyring=keyring-file] [--setup-only] [--make-sbuild-tarball=file] [--keep-sbuild-chroot-dir] [--no-deb-src] [--alias=alias] [--extra-repository=spec] [--command-prefix=prefix] SUITE TARGET-DIRECTORY [DEBIAN-MIRROR-URI [SCRIPT]]</p><p>buildd-create-chroot USER SUITE TARGET-DIRECTORY [DEBIAN-MIRROR-URI]</p><h2>DESCRIPTION</h2>
<p>Note that this tool is only useful for the schroot backend. Debian buildds have switched to the unshare backend in 2024.</p>
<p><b>sbuild-createchroot</b> runs <b>debootstrap</b>(1) to create a chroot suitable for building packages with sbuild. Note that while debootstrap may be used directly, sbuild-createchroot performs additional setup tasks such as adding additional packages and configuring various files in the chroot. Invoking sbuild-createchroot is functionally equivalent to running <b>debootstrap --variant=buildd</b> <b>--include=fakeroot,build-essential</b>, then editing <i>/etc/apt/sources.list</i> and <i>/etc/hosts</i> by hand.</p>
<p>The newly-created chroot is set up to work with <b>schroot</b>(1) by creating a chroot definition file under <i>/etc/schroot/chroot.d</i>. This should be edited to finish the chroot configuration after sbuild-createchroot has completed.</p>
<p><b>buildd-create-chroot</b>, like <b>sbuild-createchroot</b>, runs <b>debootstrap</b>(1) to create a chroot for package building. However, this creates a chroot specifically for <b>buildd</b>(1) with an additional mandatory option to specify a user who will be granted sudo access inside the chroot. This script mainly differs in its additional customisation of <i>/etc/apt/sources.list</i> to use incoming.debian.org and security-master.debian.org. It also removes some packages from the newly-created chroot. Unless you are setting up an official Debian build daemon, <b>sbuild-createchroot</b> should be used instead. The extra functionality will be merged into <b>sbuild-createchroot</b> in the future.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h3>General options</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print all messages.</dd>
</dl> <h3>Debootstrap options</h3>
<p>Note that <b>debootstrap</b>(1) is the canonical reference for the meaning of the options; they are passed directly to debootstrap.</p>
<dl> 
<dt><b>--arch=<i>arch</i></b></dt> 
<dd>Set the target architecture. This may be used if dpkg is not already installed. See also <i>--foreign</i>, below.</dd> 
<dt><b>--chroot-suffix=<i>suffix</i></b></dt> 
<dd>Add a custom suffix to the chroot name. Defaults to '-sbuild'.</dd> 
<dt><b>--chroot-prefix=<i>prefix</i></b></dt> 
<dd>Add a custom prefix to the chroot name. Defaults to SUITE. This is useful to create variants of a base suite like stretch-backports to which the backports archive can be manually added after the base chroot was created using sbuild-shell. This way, a normal stretch chroot and a stretch-backports chroot can exist side-by-side. Besides this common use case, this functionality can also be used to create chroots with any other type of customization. It is a shortcut for creating a base chroot and then having to manually copy it and edit the configuration files.</dd> 
<dt><b>--chroot-mode=<i>schroot|sudo|unshare</i></b></dt> 
<dd>The sbuild chroot backend to generate the chroot for. The autopkgtest backend is not supported by this method because of the diversity of container types it supports. To generate a chroot for schroot and sudo, sbuild-createchroot must be executed with superuser privileges (for example by using sudo). Because of backwards compatibility, choosing schroot implies sudo (but not the other way round). Choosing unshare requires the <i>--make-sbuild-tarball</i> option. Creating a chroot for the unshare backend can be done by a normal user (without sudo) but it requires Linux user namespaces to be enabled (via &quot;sysctl -w kernel.unprivileged_userns_clone=1&quot;). Chroot tarballs created for the unshare backend are also compatible with the schroot backend if a respective schroot config file is manually created by the user or by running sbuild-createchroot with the <i>--setup-only</i> option. Defaults to 'schroot'.</dd> 
<dt><b>--foreign</b></dt> 
<dd>Only perform the initial unpack phase of bootstrapping. This is required if the target and host architectures do not match. Note that debootstrap requires running by hand to complete installation; run the debootstrap <i>/debootstrap/debootstrap</i> installed in <i>TARGET-DIRECTORY</i> to complete the installation.</dd> 
<dt><b>--resolve-deps</b></dt> 
<dd>Automatically resolve missing dependencies. This is the default.</dd> 
<dt><b>--no-resolve-deps</b></dt> 
<dd>Do not automatically resolve missing dependencies.</dd> 
<dt><b>--keep-debootstrap-dir</b></dt> 
<dd>Don't delete the <i>/debootstrap</i> directory in <i>TARGET-DIRECTORY</i> after completing the installation.</dd> 
<dt><b>--debootstrap=<i>debootstrap</i></b></dt> 
<dd>Define a custom debootstrap variant. Defaults to 'debootstrap'.</dd> 
<dt><b>--include=<i>package1[,package2,[packagen]]</i></b></dt> 
<dd>Comma separated list of packages which will be added to the list of packages to download and extract.</dd> 
<dt><b>--exclude=<i>package1[,package2,[packagen]]</i></b></dt> 
<dd>Comma separated list of packages which will be removed from the list of packages to download and extract. Note that this can remove essential packages, so use with extreme care.</dd> 
<dt><b>--components=<i>component1[,component2,[componentn]]</i></b></dt> 
<dd>Comma separated list of archive components to use (e.g. ‘main’, ‘contrib’, ‘non-free’). Defaults to ‘main’.</dd> 
<dt><b>--keyring=<i>keyring-file</i></b></dt> 
<dd>Download signatures for retrieved <i>Release</i> files and check them against <i>keyring-file</i>. By default <i>/etc/apt/trusted.gpg</i> is used. Set to an empty string to disable signature checking.</dd> 
<dt><b>--merged-usr</b></dt> 
<dd>Create a chroot in which <i>/bin</i>, <i>/sbin</i> and <i>/lib*</i> are symbolic links to their counterparts in <i>/usr</i>.</dd> 
<dt><b>--no-merged-usr</b></dt> 
<dd>Create a chroot in which <i>/bin</i>, <i>/sbin</i> and <i>/lib*</i> are ordinary directories distinct from their counterparts in <i>/usr</i>.</dd> 
<dt><b>--auto-merged-usr</b></dt> 
<dd>Do not specify whether <i>/bin</i>, <i>/sbin</i> and <i>/lib*</i> are symbolic links to their counterparts in <i>/usr</i>. In this case debootstrap will use its default behaviour (which is suite-specific). This is the default.</dd> 
<dt><b>SUITE</b></dt> 
<dd>The distribution to bootstrap (e.g. ‘stretch[cq], ‘buster’, ‘bullseye’, ‘sid’). A complete list may be found in <i>/usr/share/debootstrap/scripts</i>.</dd> 
<dt><b>TARGET-DIRECTORY</b></dt> 
<dd>The directory to create the chroot in. The directory will be created if it does not already exist.</dd> 
<dt><b>DEBIAN-MIRROR-URI</b></dt> 
<dd>An http://, file:///, or ssh:/// URI pointing to a suitable archive mirror. Defaults to http://deb.debian.org/debian.</dd> 
<dt><b>SCRIPT</b></dt> 
<dd>debootstrap script to run. Not typically required.</dd>
</dl> <h3>sbuild-createchroot behaviour</h3>
<dl> 
<dt><b>--setup-only</b></dt> 
<dd>Don't run debootstrap. Only perform the setup tasks on an already existing chroot. This is useful for converting an existing chroot for use with sbuild which has already been created using a tool such as debootstrap. Some configuration steps can only be carried out on a directory chroot and thus, this option is not useful with the unshare backend.</dd> 
<dt><b>--make-sbuild-tarball=<i>file</i></b></dt> 
<dd>Create a bootstrapped file type chroot ready for use with sbuild and save it as <i>file</i>. The compression format used for the tarball is dependent on the file extension used in <i>file</i>. See the <b>TARBALL FILE</b> section for more details.</dd> 
<dt><b>--keep-sbuild-chroot-dir</b></dt> 
<dd>Don't delete the directory used for creating a file type chroot. This option does nothing if not creating a file type chroot.</dd> 
<dt><b>--no-deb-src</b></dt> 
<dd>Don't add a deb-src line to the <i>/etc/apt/sources.list</i> file in the <i>TARGET-DIRECTORY</i> after the debootstrap process. This is useful in situation when it is known that sbuild will never have to download the source package itself but is always given an already downloaded dsc. In that case, this option will help to save bandwidth and disk space because the source indices don't have to be downloaded and later continually updated.</dd> 
<dt><b>--alias=<i>alias</i></b></dt> 
<dd>Add an alternative name that the chroot will be known by. This option can be given multiple times to add more than one alias. Using an alias is useful for chroots of distributions that are known by more than one name. For example Debian unstable is also known as sid. Additionally, sbuild chooses the distribution by the latest changelog entry which could list <i>UNRELEASED</i> for packages that the maintainer is currently working on. For Debian it thus makes sense to add <i>UNRELEASED</i> as an alias for a Debian unstable chroot. This option is only allowed when choosing <i>--chroot-mode=schroot</i>. For similar functionality with <i>--chroot-mode=unshare</i> you can work with symlinks. See the EXAMPLES section for how to use this option in practice.</dd> 
<dt><b>--extra-repository=<i>spec</i></b></dt> 
<dd>Add a repository to the list of apt sources. The repository specification is a line suitable for an apt <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) file. For instance, you might use <b>--extra-repository=&quot;deb http://deb.debian.org/debian experimental main&quot;</b> to allow packages in the experimental distribution to fulfill build-dependencies. Note that the build chroot must already trust the key of this repository. See the EXAMPLES section for how to combine this option with --chroot-prefix and --alias.</dd> 
<dt><b>--command-prefix=<i>prefix</i></b></dt> 
<dd>Set the chroot <i>command-prefix</i> option as specified. A common use-case is to specify eatmydata, thereby preventing all commands executed in the chroot from syncing data to disk. This option is only allowed when choosing <i>--chroot-mode=schroot</i>. See <b>schroot.conf</b>(5) for more details.</dd>
</dl> <h2>TARBALL FILE</h2>
<p>When creating an sbuild tarball <i>file</i>, the compression format used to generate the tarball depends on the entension used in <i>file</i>. Here is a listing of the extensions that will be detected and what format the tarball will be generated as.</p>
<dl> 
<dt><b>*.tar</b></dt> 
<dd>Generates an uncompressed tarball.</dd> 
<dt><b>*.tar.gz|*.tgz</b></dt> 
<dd>Generates a compressed tarball using gzip.</dd> 
<dt><b>*.tar.bz2|*.tbz</b></dt> 
<dd>Generates a compressed tarball using bzip2.</dd> 
<dt><b>*.tar.lz|*.tlz</b></dt> 
<dd>Generates a compressed tarball using lzip.</dd> 
<dt><b>*.tar.xz|*.txz</b></dt> 
<dd>Generates a compressed tarball using xz.</dd>
</dl>
<p>If no extension is specified, sbuild-createchroot will rename <i>file</i> to <i>file.tar.gz</i> and generate <i>file.tar.gz</i> as a compressed tarball using gzip.</p> <h2>EXAMPLES</h2>
<p>To create a bootstrapped file type sid (unstable) chroot ready for use with sbuild and schroot (the default backend), saved in <i>/srv/chroot/unstable-amd64.tar.gz</i> using the <i>deb.debian.org</i> Debian http mirror redirector service and using a temporary directory as the target:</p>
<p>% <b>sudo sbuild-createchroot </b><b>\</b> <br/> <b> --make-sbuild-tarball=/srv/chroot/unstable-amd64.tar.gz </b><b>\</b> <br/> <b> unstable `mktemp -d` </b><b>\</b> <br/> <b> http://deb.debian.org/debian</b>↵</p>
<p>To create a plain type sid (unstable) schroot chroot in <i>/srv/chroot/unstable</i> using the <i>deb.debian.org</i> Debian http mirror redirector service and with aliases for <i>unstable</i> and <i>UNRELEASED</i>:</p>
<p>% <b>sudo sbuild-createchroot unstable /srv/chroot/unstable-amd64 </b><b>\</b> <br/> <b> --alias=sid --alias=UNRELEASED </b><b>\</b> <br/> <b> http://deb.debian.org/debian</b>↵</p>
<p>To create a schroot chroot to build for stretch backports:</p>
<p>% <b>sudo sbuild-createchroot </b><b>\</b> <br/> <b> --extra-repository=&quot;deb http://deb.debian.org/debian stretch-backports main&quot; </b><b>\</b> <br/> <b> --chroot-prefix=stretch-backports </b><b>\</b> <br/> <b> stretch /srv/chroot/stretch-backports-amd64 </b><b>\</b> <br/> <b> http://deb.debian.org/debian</b>↵</p>
<p>To create a schroot chroot to build for experimental using a custom chroot prefix:</p>
<p>% <b>sudo sbuild-createchroot </b><b>\</b> <br/> <b> --extra-repository=&quot;deb http://deb.debian.org/debian experimental main&quot; </b><b>\</b> <br/> <b> --chroot-prefix=experimental </b><b>\</b> <br/> <b> unstable /srv/chroot/unstable-experimental-amd64 </b><b>\</b> <br/> <b> http://deb.debian.org/debian</b>↵</p>
<p>Creating a chroot for the unshare backend does not require superuser privileges (no sudo). The path for the tarball is the default path expected by sbuild for the unshare backend:</p>
<p>% <b>sbuild-createchroot --chroot-mode=unshare \</b> <br/> <b> --make-sbuild-tarball ~/.cache/sbuild/unstable-amd64.tar.gz \</b> <br/> <b> unstable `mktemp -d` http://deb.debian.org/debian</b>↵</p> <h2>HISTORY</h2>
<p>sbuild-createchroot was previously known as <b>buildd.chroot</b>. buildd.chroot performed exactly the same tasks, but additionally created a number of directories in the chroot for use by sbuild. This is now done by <b>schroot</b>(1).</p> <h2>AUTHORS</h2>
<pre>Roger Leigh.
Francesco P. Lovergine.
Andres Mejia.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2004 Francesco P. Lovergine &lt;frankie@debian.org&gt;.
Copyright © 2007-2008 Roger Leigh &lt;rleigh@debian.org&gt;.
Copyright © 2010 Andres Mejia &lt;mcitadel@gmail.com&gt;.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-debootstrap/">debootstrap</a></b>(8), <b>schroot</b>(1), <b>sbuild</b>(1), <b>sbuild-setup</b>(7).</p>
