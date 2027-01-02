---
title: "build-simple-cdd(1)"
name: "build-simple-cdd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-build-simple-cdd/"
description: "build-simple-cdd – create custom debian-installer images"
---

<p>build-simple-cdd – create custom debian-installer images</p> <h2>DESCRIPTION</h2>
<p>usage: build-simple-cdd [-h] [--logfile LOGFILE] [--quiet] [--verbose]</p>
<dl> 
<dt>[--debug] [--conf CONF] [--do-mirror] [--dvd]</dt> 
<dd>[--no-do-mirror] [--qemu] [--mirror-only] [--build-only] [--qemu-only] [--force-root] [--dist CODENAME] [--locale LOCALE] [--keyboard KEYBOARD] [--proposed-updates] [--kernel-packages KERNEL_PACKAGES] [--profiles-udeb-dist PROFILES_UDEB_DIST] [--extra-udeb-dist EXTRA_UDEB_DIST] [--security-mirror SECURITY_MIRROR] [--backports-mirror BACKPORTS_MIRROR] [--profiles PROFILES] [--local-packages LOCAL_PACKAGES] [--build-profiles BUILD_PROFILES] [--mirror-tools MIRROR_TOOLS] [--build-tools BUILD_TOOLS] [--auto-profiles AUTO_PROFILES] [--updates-mirror UPDATES_MIRROR] [--debian-mirror DEBIAN_MIRROR] [--keyring KEYRING] [--require-optional-packages] [--force-preseed] [--serial-console]</dd>
</dl>
<p>create custom debian-installer CDs</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--logfile</b> LOGFILE</dt> 
<dd>specify a file where the full execution log will be written</dd> 
<dt><b>--quiet</b></dt> 
<dd>quiet output on the terminal</dd> 
<dt><b>--verbose</b></dt> 
<dd>verbose output on the terminal</dd> 
<dt><b>--debug</b></dt> 
<dd>debugging output on the terminal</dd> 
<dt><b>--conf</b> CONF</dt> 
<dd>specify a configuration file</dd> 
<dt><b>--do-mirror</b></dt> 
<dd>generate mirror</dd> 
<dt><b>--dvd</b></dt> 
<dd>generate dvd</dd> 
<dt><b>--no-do-mirror</b></dt> 
<dd>do not generate mirror</dd> 
<dt><b>--qemu</b>, <b>-q</b></dt> 
<dd>use qemu to test the image</dd> 
<dt><b>--mirror-only</b></dt> 
<dd>only generate/update the mirror</dd> 
<dt><b>--build-only</b></dt> 
<dd>only build the ISO image</dd> 
<dt><b>--qemu-only</b></dt> 
<dd>only test a previously built the image</dd> 
<dt><b>--force-root</b></dt> 
<dd>allow running as root</dd> 
<dt><b>--dist</b> CODENAME</dt> 
<dd>distribution name (jessie, stretch, buster, bullseye, ..., sid) (default: $(lsb_release <b>--short</b> <b>--codename</b>))</dd> 
<dt><b>--locale</b> LOCALE</dt> 
<dd>preselect this default locale for the distribution (default: None)</dd> 
<dt><b>--keyboard</b> KEYBOARD</dt> 
<dd>preselect this keyboard in debian-installer (consolekeymaps-at/keymap debconf question) (default: None)</dd> 
<dt><b>--proposed-updates</b></dt> 
<dd>specify if proposed updates should be used (default: false)</dd> 
<dt><b>--kernel-packages</b> KERNEL_PACKAGES</dt> 
<dd>list of kernel packages to include on the CD (default: None)</dd> 
<dt><b>--profiles-udeb-dist</b> PROFILES_UDEB_DIST</dt> 
<dd>pull simple-cdd-profiles udeb from specified distribution (default: None)</dd> 
<dt><b>--extra-udeb-dist</b> EXTRA_UDEB_DIST</dt> 
<dd>pull in udebs from specified distribution (default: None)</dd> 
<dt><b>--security-mirror</b> SECURITY_MIRROR</dt> 
<dd>security mirror URL (default: http://security.debian.org/debian-security/)</dd> 
<dt><b>--backports-mirror</b> BACKPORTS_MIRROR</dt> 
<dd>backports mirror URL (default: {debian_mirror})</dd> 
<dt><b>--profiles</b>, <b>-p</b> PROFILES</dt> 
<dd>select profiles (examples in profiles/ dir) (default: None)</dd> 
<dt><b>--local-packages</b> LOCAL_PACKAGES</dt> 
<dd>list of files included on CD's local package repository (default: None)</dd> 
<dt><b>--build-profiles</b>, <b>-b</b> BUILD_PROFILES</dt> 
<dd>profiles only used while building the CD (default: None)</dd> 
<dt><b>--mirror-tools</b> MIRROR_TOOLS</dt> 
<dd>list the mirror tools to be used (default: download reprepro)</dd> 
<dt><b>--build-tools</b> BUILD_TOOLS</dt> 
<dd>list the build tools to be used (default: debian-cd)</dd> 
<dt><b>--auto-profiles</b>, <b>-a</b> AUTO_PROFILES</dt> 
<dd>automatically install these profiles (default: None)</dd> 
<dt><b>--updates-mirror</b> UPDATES_MIRROR</dt> 
<dd>specify mirror for $DIST-updates (default: {debian_mirror})</dd> 
<dt><b>--debian-mirror</b> DEBIAN_MIRROR</dt> 
<dd>official Debian mirror to use to get Debian packages (default: http://{server}/debian/)</dd> 
<dt><b>--keyring</b> KEYRING</dt> 
<dd>use specified keyrings (comma-separated) for verifying packages (default: <i>/usr/share/keyrings/debian-archivekeyring.gpg</i>)</dd> 
<dt><b>--require-optional-packages</b></dt> 
<dd>fail if missing optional packages (*.downloads) (default: None)</dd> 
<dt><b>--force-preseed</b></dt> 
<dd>only issue a warning if a preseeding file is invalid (default: None)</dd> 
<dt><b>--serial-console</b>, <b>-s</b></dt> 
<dd>enable serial console when booting the ISO image (default: None)</dd>
</dl>
