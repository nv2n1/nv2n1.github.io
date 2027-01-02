---
title: "schroot-script-config(5)"
name: "schroot-script-config"
section: "5"
letter: "s"
url: "/docs/linux/man/5-schroot-script-config/"
description: "schroot-script-config – schroot chroot setup script configuration"
---

<p>schroot-script-config – schroot chroot setup script configuration</p> <h2>DESCRIPTION</h2>
<p><b>schroot</b> uses scripts to set up and then clean up the chroot environment. These scripts may be customised using the <i>script-config</i> key in <i>/etc/schroot/schroot.conf</i>. This key specifies a file which the setup scripts will source when they are run. The file is a Bourne shell script, and in consequence may contain any valid shell code, in addition to simple variable assignments. This will, for example, allow behaviour to be customised according to the specific chroot type or name.</p>
<p>This file is deprecated, but is still used if present; it will be obsoleted and removed in a future release. All the settings in this file are now settable using configuration keys in <i>schroot.conf</i>, as detailed below. Existing configuration should be modified to use these keys in place of this file.</p> <h2>ENVIRONMENT</h2>
<p>The environment is the same as for all setup scripts, described in <b>schroot-setup</b>(5).</p> <h2>VARIABLES</h2>
<p>The following variables may be set to configure setup script behaviour. Note that new variables may be added in future releases. Third-party extensions to schroot which add their own setup scripts may add additional variables which are not documented here; consult the extension documentation for further details.</p>
<dl> 
<dt>SETUP_COPYFILES</dt> 
<dd>A file containing a list of files to copy into the chroot (one file per line). The file will have the same absolute location inside the chroot. Note that this is settable using the <i>setup.copyfiles</i> key.</dd> 
<dt>SETUP_FSTAB</dt> 
<dd>The filesystem table file to be used to mount filesystems within the chroot. The format of this file is the same as for <i>/etc/fstab</i>, documented in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5). The only difference is that the mountpoint path <i>fs_dir</i> is relative to the chroot, rather than the root. Note that this is settable using the <i>setup.fstab</i> key. Also note that mountpoints are canonicalised on the host, which will ensure that absolute symlinks point inside the chroot, but complex paths containing multiple symlinks may be resolved incorrectly; it is advised to not use nested symlinks as mountpoints.</dd> 
<dt>SETUP_NSSDATABASES</dt> 
<dd>A file listing the system databases to copy into the chroot. The default databases are ‘passwd’, ‘shadow’, ‘group’, ‘services’, ‘protocols’, ‘networks’, and ‘hosts’. ‘gshadow’ is not yet copied by default, due to not being supported by all but the most recent version of the GNU C library. The databases are copied using <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1) so all database sources listed in <i>/etc/nsswitch.conf</i> will be used for each database. Note that this is settable using the <i>setup.nssdatabases</i> key.</dd>
</dl> <h2>AUTHORS</h2>
<p>Roger Leigh.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2012 Roger Leigh &lt;rleigh@codelibre.net&gt;</p>
<p><b>schroot</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>schroot</b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b>schroot.conf</b>(5), <b>schroot-setup</b>(5).</p>
