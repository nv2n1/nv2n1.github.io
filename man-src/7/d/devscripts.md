---
title: "devscripts(7)"
name: "devscripts"
section: "7"
letter: "d"
url: "/docs/linux/man/7-devscripts/"
description: "devscripts – scripts to ease the lives of Debian developers"
---

<p>devscripts – scripts to ease the lives of Debian developers</p> <h2>DESCRIPTION</h2>
<p>The <b>devscripts</b> package provides a collection of scripts which may be of use to Debian developers and others wishing to build Debian packages. For a summary of the available scripts, please see the file <i>/usr/share/doc/devscripts/README.gz</i>, and for full details, please see the individual manpages. They are contributed by multiple developers; for details of the authors, please see the code or manpages.</p>
<p>Also, the directory <i>/usr/share/doc/devscripts/examples</i> contains an example <b>exim</b> script for sorting mail arriving to Debian mailing lists.</p> <h2>ENVIRONMENT</h2>
<p>Several scripts of the devscripts suite use the following environment variables. Check the man pages of individual scripts for more details on how the variables are used.</p>
<dl> 
<dt>DEBEMAIL</dt> 
<dd>Email of the person acting on a given Debian package via devscripts.</dd> 
<dt>DEBFULLNAME</dt> 
<dd>Full name (first + family) of the person acting on a given Debian package via devscripts.</dd>
</dl> <h2>SCRIPTS</h2>
<p>Here is the complete list of available devscripts. See their man pages for additional documentation.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-annotate-output/">annotate-output</a></i>(1)</dt> 
<dd>run a command and prepend time and stream (O for stdout, E for stderr) for every line of output.</dd> 
<dt><i><a href="/docs/linux/man/1-archpath/">archpath</a></i>(1)</dt> 
<dd>Prints arch (tla/Bazaar 1.x) package names. Also supports calculating the package names for other branches. [tla]</dd> 
<dt><i><a href="/docs/linux/man/1-bts/">bts</a></i>(1)</dt> 
<dd>Comprehensive CLI for the Debian Bug Tracking System (BTS). Supports 1) reading and finding bugs in CLI email clients (MUAs) or a web-browser, 2) changing bugs non-interactively, 3) submitting and replying to bugs efficiently from your shell or MUA and finally 4) fetching bug information directly from the BTS SOAP interface. [www-browser, libauthen-sasl-perl, libsoap-lite-perl, liburi-perl, libwww-perl, default-mta | mail-transport-agent]</dd> 
<dt><i><a href="/docs/linux/man/1-build-rdeps/">build-rdeps</a></i>(1)</dt> 
<dd>Searches for all packages that build-depend on a given package. [dctrl-tools, dose-extra, libdpkg-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-chdist/">chdist</a></i>(1)</dt> 
<dd>tool to easily play with several distributions. [dctrl-tools]</dd> 
<dt><i><a href="/docs/linux/man/1-checkbashisms/">checkbashisms</a></i>(1)</dt> 
<dd>check whether a /bin/sh script contains any common bash-specific constructs.</dd> 
<dt><i><a href="/docs/linux/man/1-cowpoke/">cowpoke</a></i>(1)</dt> 
<dd>upload a Debian source package to a cowbuilder host and build it, optionally also signing and uploading the result to an incoming queue. [ssh-client]</dd> 
<dt><i><a href="/docs/linux/man/1-dcmd/">dcmd</a></i>(1)</dt> 
<dd>run a given command replacing the name of a .changes or .dsc file with each of the files referenced therein. *</dd> 
<dt><i><a href="/docs/linux/man/1-dd-list/">dd-list</a></i>(1)</dt> 
<dd>given a list of packages, pretty-print it ordered by maintainer. *</dd> 
<dt><i><a href="/docs/linux/man/1-debbisect/">debbisect</a></i>(1)</dt> 
<dd>bisect snapshot.debian.org to find which change in the archive introduced a certain problem. [debvm, mmdebstrap, python3-debian]</dd> 
<dt><i><a href="/docs/linux/man/1-debc/">debc</a></i>(1)</dt> 
<dd>List contents of current package. Do this after a successful &quot;debuild&quot; to see if the package looks all right.</dd> 
<dt><i>debchange (abbreviation dch)</i>(1)</dt> 
<dd>Modifies debian/changelog and manages version numbers for you. It will either increment the version number or add an entry for the current version, depending upon the options given to it. [libdistro-info-perl, libsoap-lite-perl]*</dd> 
<dt><i><a href="/docs/linux/man/1-debcheckout/">debcheckout</a></i>(1)</dt> 
<dd>checkout the development repository of a Debian package. *</dd> 
<dt><i><a href="/docs/linux/man/1-debclean/">debclean</a></i>(1)</dt> 
<dd>Clean a Debian source tree. Debclean will clean all Debian source trees below the current directory, and if requested, also remove all files that were generated from these source trees (that is .deb, .dsc and .changes files). It will keep the .diffs and original files, though, so that the binaries and other files can be rebuilt if necessary. *</dd> 
<dt><i><a href="/docs/linux/man/1-debcommit/">debcommit</a></i>(1)</dt> 
<dd>Commits changes to cvs, darcs, svn, svk, tla, bzr, git, or hg, using new entries in debian/changelog as the commit message. Also supports tagging Debian package releases. [cvs | darcs | subversion | svk | tla | bzr | git-core | mercurial, libtimedate-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-debdiff/">debdiff</a></i>(1)</dt> 
<dd>A program which examines two .deb files or two .changes files and reports on any difference found in their file lists. Useful for ensuring that no files were inadvertently lost between versions. Can also examine two .dsc files and report on the changes between source versions. For a deeper comparison one can use the diffoscope package. [wdiff, patchutils]*</dd> 
<dt><i><a href="/docs/linux/man/1-debdiff-apply/">debdiff-apply</a></i>(1)</dt> 
<dd>Apply unified diffs of two Debian source packages, such as those generated by debdiff, to a target Debian source package. Any changes to debian/changelog are dealt with specially, to avoid the conflicts that changelog diffs typically produce when applied naively. May be used to check that old patches still apply to newer versions of those packages. [python3-debian, python3-unidiff, quilt]</dd> 
<dt><i><a href="/docs/linux/man/1-debftbfs/">debftbfs</a></i>(1)</dt> 
<dd>list source packages which have FTBFS bugs filed against them and print them with the bug number and title. [postgresql-client, python3-debian, python3-debianbts]</dd> 
<dt><i><a href="/docs/linux/man/1-debi/">debi</a></i>(1)</dt> 
<dd>Installs the current package by using dpkg. It assumes that the current package has just been built (for example by debuild), and the .deb lives in the parent directory, and will effectively run dpkg -i on the .deb. The ability to install the package with a very short command is very useful when troubleshooting packages.</dd> 
<dt><i><a href="/docs/linux/man/1-debootsnap/">debootsnap</a></i>(1)</dt> 
<dd>Combines debootstrap and snapshot.debian.org to create a chroot containing exactly the requested selection of packages. This can be used to re-create a chroot from the past, for example to reproduce a bug. The tool is also used by debrebuild to build a package in a chroot with build dependencies in the same version as recorded in the buildinfo file. [apt-utils, equivs, mmdebstrap, python3-debian, python3-pycurl, python3-requests]</dd> 
<dt><i><a href="/docs/linux/man/1-debrelease/">debrelease</a></i>(1)</dt> 
<dd>A wrapper around dupload or dput which figures out which version to upload, and then calls dupload or dput to actually perform the upload. [dupload | dput, ssh-client]</dd> 
<dt><i><a href="/docs/linux/man/1-debrebuild/">debrebuild</a></i>(1)</dt> 
<dd>Given a buildinfo file, builds the referenced source package in an environment documented in the provided buildinfo file. The build can be performed by sbuild or other builders in a chroot environment created by debootsnap. The generated artifacts will be verified against the hashes from the buildinfo file. [sbuild | mmdebstrap, python3-pycurl, libdpkg-perl, libstring-shellquote-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-debrepro/">debrepro</a></i>(1)</dt> 
<dd>A script that tests reproducibility of Debian packages. It will build a given source directory twice, with a set of variation between the first and second build, and compare the binary packages produced. If diffoscope is installed, it is used to compare non-matching binaries. If disorderfs is installed, it is used during the build to inject non-determinism in filesystem listing operations. [faketime, diffoscope, disorderfs]</dd> 
<dt><i><a href="/docs/linux/man/1-debrsign/">debrsign</a></i>(1)</dt> 
<dd>This transfers a .changes/.dsc pair to a remote machine for signing, and runs debsign on the remote machine over an SSH connection. [gnupg, debian-keyring, ssh-client]</dd> 
<dt><i><a href="/docs/linux/man/1-debsign/">debsign</a></i>(1)</dt> 
<dd>Use GNU Privacy Guard to sign the changes (and possibly dsc) files created by running dpkg-buildpackage with no-sign options. Useful if you are building a package on a remote machine and wish to sign it on a local one. This script is capable of automatically downloading the .changes and .dsc files from a remote machine. [gnupg, debian-keyring, ssh-client]*</dd> 
<dt><i><a href="/docs/linux/man/1-debsnap/">debsnap</a></i>(1)</dt> 
<dd>grab packages from https://snapshot.debian.org [libwww-perl, libjson-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-debuild/">debuild</a></i>(1)</dt> 
<dd>A wrapper for building a package (i.e., dpkg-buildpackage) to avoid problems with insufficient permissions and wrong paths etc. Debuild will set up the proper environment for building a package. Debuild will also run lintian to check that the package does not have any major policy violations. [lintian, gnupg]*</dd> 
<dt><i><a href="/docs/linux/man/1-deb-check-file-conflicts/">deb-check-file-conflicts</a></i>(1)</dt> 
<dd>Check (using apt-file) if a Debian package installs files in the exact same path as any other package, and if there are Breaks/Replaces (or Conflicts) defined in debian/control to avoid the package installation failing on file conflicts.</dd> 
<dt><i><a href="/docs/linux/man/1-deb-janitor/">deb-janitor</a></i>(1)</dt> 
<dd>command-line client for interacting with the Debian Janitor.</dd> 
<dt><i><a href="/docs/linux/man/1-deb-reversion/">deb-reversion</a></i>(1)</dt> 
<dd>increases a binary package version number and repacks the package, useful for porters and the like.</dd> 
<dt><i><a href="/docs/linux/man/1-deb-why-removed/">deb-why-removed</a></i>(1)</dt> 
<dd>shows the reason a package was removed from the archive. [libdpkg-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-deb2apptainer/">deb2apptainer</a></i>(1)</dt> 
<dd>build a Singularity/Apptainer image with given Debian packages.</dd> 
<dt><i><a href="/docs/linux/man/1-deb2docker/">deb2docker</a></i>(1)</dt> 
<dd>build a docker image with given Debian packages. [docker.io]</dd> 
<dt><i><a href="/docs/linux/man/1-dep3changelog/">dep3changelog</a></i>(1)</dt> 
<dd>generate a changelog entry from a DEP3-style patch header.</dd> 
<dt><i><a href="/docs/linux/man/1-dep-14-convert-git-branch-names/">dep-14-convert-git-branch-names</a></i>(1)</dt> 
<dd>Convert git branches to follow DEP-14.</dd> 
<dt><i><a href="/docs/linux/man/1-dget/">dget</a></i>(1)</dt> 
<dd>Downloads Debian source and binary packages. Point at a .changes or .dsc to download all references files. Specify a package name to download it from the configured apt repository. [wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-diff2patches/">diff2patches</a></i>(1)</dt> 
<dd>extracts patches from a .diff.gz file placing them under debian/ or, if present, debian/patches. [patchutils]</dd> 
<dt><i>dpkg-depcheck, dpkg-genbuilddeps</i>(1)</dt> 
<dd>Runs a specified command (such as debian/rules build) or dpkg-buildpackage, respectively, to determine the packages used during the build process. This information can be helpful when trying to determine the packages needed in the Build-Depends etc. lines in the debian/control file. [build-essential, strace]</dd> 
<dt><i><a href="/docs/linux/man/1-dscextract/">dscextract</a></i>(1)</dt> 
<dd>extract a single file from a Debian source package. [patchutils]</dd> 
<dt><i><a href="/docs/linux/man/1-dscverify/">dscverify</a></i>(1)</dt> 
<dd>check the signature and MD5 sums of a dsc file against the most current Debian keyring on your system. [gnupg, debian-keyring, debian-tag2upload-keyring]</dd> 
<dt><i><a href="/docs/linux/man/1-edit-patch/">edit-patch</a></i>(1)</dt> 
<dd>add/edit a patch for a source package and commit the changes. [quilt]</dd> 
<dt><i><a href="/docs/linux/man/1-getbuildlog/">getbuildlog</a></i>(1)</dt> 
<dd>download package build logs from Debian auto-builders. [wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-grep-excuses/">grep-excuses</a></i>(1)</dt> 
<dd>grep britney's excuses to find out what is happening to your packages. [libdbd-pg-perl, libterm-size-perl, libyaml-libyaml-perl, wget, w3m]</dd> 
<dt><i><a href="/docs/linux/man/1-hardening-check/">hardening-check</a></i>(1)</dt> 
<dd>report the hardening characteristics of a set of binaries.</dd> 
<dt><i><a href="/docs/linux/man/1-list-unreleased/">list-unreleased</a></i>(1)</dt> 
<dd>searches for packages marked UNRELEASED in their changelog.</dd> 
<dt><i>ltnu (Long Time No Upload)</i>(1)</dt> 
<dd>List all uploads of packages by the given uploader or maintainer and display them ordered by the last upload of that package, oldest uploads first.</dd> 
<dt><i><a href="/docs/linux/man/1-manpage-alert/">manpage-alert</a></i>(1)</dt> 
<dd>locate binaries without corresponding manpages. [man-db]</dd> 
<dt><i><a href="/docs/linux/man/1-mass-bug/">mass-bug</a></i>(1)</dt> 
<dd>mass-file bug reports. [bsd-mailx | mailx]</dd> 
<dt><i><a href="/docs/linux/man/1-mergechanges/">mergechanges</a></i>(1)</dt> 
<dd>merge .changes files from the same release but built on different architectures.</dd> 
<dt><i><a href="/docs/linux/man/1-mk-build-deps/">mk-build-deps</a></i>(1)</dt> 
<dd>Given a package name and/or control file, generate a binary package which may be installed to satisfy the build-dependencies of the given package. [equivs]</dd> 
<dt><i><a href="/docs/linux/man/1-mk-origtargz/">mk-origtargz</a></i>(1)</dt> 
<dd>Rename upstream tarball, optionally changing the compression and removing unwanted files. [libfile-which-perl, unzip, xz-utils, file]</dd> 
<dt><i><a href="/docs/linux/man/1-namecheck/">namecheck</a></i>(1)</dt> 
<dd>Check project names are not already taken.</dd> 
<dt><i><a href="/docs/linux/man/1-nmudiff/">nmudiff</a></i>(1)</dt> 
<dd>prepare a diff of this version (presumably an NMU against the previously released version (as per the changelog) and submit the diff to the BTS. [patchutils, mutt]</dd> 
<dt><i><a href="/docs/linux/man/1-origtargz/">origtargz</a></i>(1)</dt> 
<dd>fetch the orig tarball of a Debian package from various sources, and unpack it. [pristine-tar, pristine-lfs]</dd> 
<dt><i><a href="/docs/linux/man/1-plotchangelog/">plotchangelog</a></i>(1)</dt> 
<dd>display information from a changelog graphically using gnuplot. [libtimedate-perl, gnuplot]</dd> 
<dt><i><a href="/docs/linux/man/1-pts-subscribe/">pts-subscribe</a></i>(1)</dt> 
<dd>subscribe to the PTS (Package Tracking System) for a limited period of time. [bsd-mailx | mailx, at]</dd> 
<dt><i><a href="/docs/linux/man/1-rc-alert/">rc-alert</a></i>(1)</dt> 
<dd>list installed packages which have release-critical bugs. [wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-reproducible-check/">reproducible-check</a></i>(1)</dt> 
<dd>reports on the reproducible status of installed packages. For more details please see &lt;https://reproducible-builds.org&gt;.</dd> 
<dt><i><a href="/docs/linux/man/1-rmadison/">rmadison</a></i>(1)</dt> 
<dd>remotely query the Debian archive database about packages. [liburi-perl, libjson-perl, wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-sadt/">sadt</a></i>(1)</dt> 
<dd>run DEP-8 tests. [python3-debian, autodep8]</dd> 
<dt><i><a href="/docs/linux/man/1-salsa/">salsa</a></i>(1)</dt> 
<dd>manipulates salsa.debian.org repositories and users [libgitlab-api-v4-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-suspicious-source/">suspicious-source</a></i>(1)</dt> 
<dd>output a list of files which are not common source files. [python3-magic]</dd> 
<dt><i><a href="/docs/linux/man/1-svnpath/">svnpath</a></i>(1)</dt> 
<dd>Prints the path to the Subversion repository of a Subversion checkout. Also supports calculating the paths for branches and tags in a repository independent fashion. Used by debcommit to generate svn tags. [subversion]</dd> 
<dt><i><a href="/docs/linux/man/1-tagpending/">tagpending</a></i>(1)</dt> 
<dd>runs from a Debian source tree and tags bugs that are to be closed in the latest changelog as pending. [libsoap-lite-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-transition-check/">transition-check</a></i>(1)</dt> 
<dd>Check a list of source packages for involvement in transitions for which uploads to unstable are currently blocked. [libwww-perl, libyaml-libyaml-perl]</dd> 
<dt><i><a href="/docs/linux/man/1-uscan/">uscan</a></i>(1)</dt> 
<dd>Automatically scan for and download upstream updates. Uscan can also call a program such as uupdate to attempt to update the Debianised version based on the new update. Whilst uscan could be used to release the updated version automatically, it is probably better not to without testing it first. Uscan can also verify detached OpenPGP signatures if upstream's signing key is known. [file, sopv | gpgv, libfile-dirlist-perl, libfile-touch-perl, libfile-which-perl, liblwp-protocol-https-perl, libmoo-perl, libwww-perl, unzip, xz-utils]*</dd> 
<dt><i><a href="/docs/linux/man/1-uupdate/">uupdate</a></i>(1)</dt> 
<dd>Update the package with an archive or patches from an upstream author. This will be of help if you have to update your package. It will try to apply the latest diffs to your package and tell you how successful it was. [patch]</dd> 
<dt><i><a href="/docs/linux/man/1-whodepends/">whodepends</a></i>(1)</dt> 
<dd>check which maintainers' packages depend on a package.</dd> 
<dt><i><a href="/docs/linux/man/1-who-permits-upload/">who-permits-upload</a></i>(1)</dt> 
<dd>Retrieve information about Debian Maintainer access control lists. [gnupg, libencode-locale-perl, libwww-perl, debian-keyring]</dd> 
<dt><i><a href="/docs/linux/man/1-who-uploads/">who-uploads</a></i>(1)</dt> 
<dd>determine the most recent uploaders of a package to the Debian archive. [gnupg, debian-keyring, debian-maintainers, wget]</dd> 
<dt><i><a href="/docs/linux/man/1-wnpp-alert/">wnpp-alert</a></i>(1)</dt> 
<dd>list installed packages which are orphaned or up for adoption. [wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-wnpp-check/">wnpp-check</a></i>(1)</dt> 
<dd>check whether there is an open request for packaging or intention to package bug for a package. [wget | curl]</dd> 
<dt><i><a href="/docs/linux/man/1-wrap-and-sort/">wrap-and-sort</a></i>(1)</dt> 
<dd>wrap long lines and sort items in packaging files. [python3-debian]</dd>
</dl>
