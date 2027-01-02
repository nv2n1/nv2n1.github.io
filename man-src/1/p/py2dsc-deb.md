---
title: "py2dsc-deb(1)"
name: "py2dsc-deb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py2dsc-deb/"
description: "py2dsc-deb – dpkg-buildpackage wrapper that integrates with py2dsc and build binary package"
---

<p>py2dsc-deb – dpkg-buildpackage wrapper that integrates with py2dsc and build binary package</p> <h2>DESCRIPTION</h2>
<p>usage: py2dsc-deb [options] distfile</p>
<dl> 
 
<dd>or: py2dsc-deb <b>--help</b></dd>
</dl>
<p>where distfile is a .zip or .tar.gz file built with the sdist command of distutils.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dist-dir</b> (<b>-d</b>)</dt> 
<dd>directory to put final built distributions in (default='deb_dist')</dd> 
<dt><b>--patch-already-applied</b> (<b>-a</b>)</dt> 
<dd>patch was already applied (used when py2dsc calls sdist_dsc)</dd> 
<dt><b>--default-distribution</b></dt> 
<dd>deprecated (see <b>--suite</b>)</dd> 
<dt><b>--suite</b> (<b>-z</b>)</dt> 
<dd>distribution name to use if not specified in .cfg (default='unstable')</dd> 
<dt><b>--default-maintainer</b></dt> 
<dd>deprecated (see <b>--maintainer</b>)</dd> 
<dt><b>--maintainer</b> (<b>-m</b>)</dt> 
<dd>maintainer name and email to use if not specified in .cfg (default from setup.py)</dd> 
<dt><b>--debian-version</b></dt> 
<dd>debian version (Default: 1)</dd> 
<dt><b>--extra-cfg-file</b> (<b>-x</b>)</dt> 
<dd>additional .cfg file (in addition to stdeb.cfg if present)</dd> 
<dt><b>--patch-file</b> (<b>-p</b>)</dt> 
<dd>patch file applied before setup.py called (incompatible with file specified in .cfg)</dd> 
<dt><b>--patch-level</b> (<b>-l</b>)</dt> 
<dd>patch file applied before setup.py called (incompatible with file specified in .cfg)</dd> 
<dt><b>--patch-posix</b> (<b>-q</b>)</dt> 
<dd>apply the patch with <b>--posix</b> mode</dd> 
<dt><b>--remove-expanded-source-dir</b> (<b>-r</b>)</dt> 
<dd>remove the expanded source directory</dd> 
<dt><b>--ignore-install-requires</b> (<b>-i</b>)</dt> 
<dd>ignore the requirements from requires.txt in the egg-info directory</dd> 
<dt><b>--pycentral-backwards-compatibility</b></dt> 
<dd>This option has no effect, is here for backwards compatibility, and may be removed someday.</dd> 
<dt><b>--workaround-548392</b></dt> 
<dd>This option has no effect, is here for backwards compatibility, and may be removed someday.</dd> 
<dt><b>--no-backwards-compatibility</b></dt> 
<dd>This option has no effect, is here for backwards compatibility, and may be removed someday.</dd> 
<dt><b>--guess-conflicts-provides-replaces</b></dt> 
<dd>If True, attempt to guess Conflicts/Provides/Replaces in debian/control based on apt-cache output. (Default=False).</dd> 
<dt><b>--with-python2</b></dt> 
<dd>If True, build package for python 2. (Default=False).</dd> 
<dt><b>--with-python3</b></dt> 
<dd>If True, build package for python 3. (Default=True).</dd> 
<dt><b>--no-python2-scripts</b></dt> 
<dd>If True, do not install scripts for python 2. (Default=False).</dd> 
<dt><b>--no-python3-scripts</b></dt> 
<dd>If True, do not install scripts for python 3. (Default=False).</dd> 
<dt><b>--force-x-python3-version</b></dt> 
<dd>Override default minimum python3:any dependency with value from x-python3- version</dd> 
<dt><b>--allow-virtualenv-install-location</b></dt> 
<dd>Allow installing into <i>/some/random/virtualenv-path</i></dd> 
<dt><b>--compat</b> (<b>-c</b>)</dt> 
<dd>Debian compatibility level (Default=9)</dd> 
<dt><b>--with-dh-virtualenv</b></dt> 
<dd>Use dh_virtualenv to build the package instead of python_distutils. This is useful to embed an application with all its dependencies and dont touch to the system libraries.</dd> 
<dt><b>--with-dh-systemd</b></dt> 
<dd>Adds the systemd addon that will dh_systemd_enable anddh_systemd_start helpers at the correct time during build.</dd> 
<dt><b>--sign-results</b></dt> 
<dd>Use gpg to sign the resulting .dsc and .changes file</dd> 
<dt><b>--sign-key</b></dt> 
<dd>Specify signing key</dd> 
<dt><b>--ignore-source-changes</b></dt> 
<dd>Ignore all changes on source when building source package (add <b>-i</b>.* option to dpkg-source)</dd>
</dl>
