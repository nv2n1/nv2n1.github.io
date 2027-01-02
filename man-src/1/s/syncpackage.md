---
title: "syncpackage(1)"
name: "syncpackage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syncpackage/"
description: "syncpackage – copy source packages from Debian to Ubuntu"
---

<p>syncpackage – copy source packages from Debian to Ubuntu</p> <h2>SYNOPSIS</h2>
<pre><code>syncpackage [options] &lt;.dsc URL/path or package name(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>syncpackage</b> causes one or more source package(s) to be copied from Debian to Ubuntu.</p>
<p><b>syncpackage</b> allows you to upload files with the same checksums of the Debian ones, as the common script used by Ubuntu archive administrators does, this way you can preserve source files integrity between the two distributions.</p>
<p><b>syncpackage</b> will detect source tarballs with mismatching checksums, and can perform fake syncs.</p> <h2>WARNING</h2>
<p>The use of <b>syncpackage --no-lp</b>, which generates a changes file to be directly uploaded to the Ubuntu primary archive or a PPA, is discouraged by the Ubuntu Archive Administrators, as it introduces an unnecessary window for error. This only exists for backward compatibility, for unusual corner cases (such as fakesyncs), and for uploads to archives other than the Ubuntu primary archive. Omitting this option will cause Launchpad to perform the sync request directly, which is the preferred method for uploads to the Ubuntu primary archive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit</dd> 
<dt><b>-d</b><i> DIST</i>, <b>--distribution</b>=<i>DIST</i></dt> 
<dd>Debian distribution to sync from. Default is <i>unstable</i>.</dd> 
<dt><b>-r</b><i> RELEASE</i>, <b>--release</b>=<i>RELEASE</i></dt> 
<dd>Specify target Ubuntu release. Default: current development release.</dd> 
<dt><b>-V</b><i> DEBVERSION</i>, <b>--debian-version</b>=<i>DEBVERSION</i></dt> 
<dd>Specify the version to sync from.</dd> 
<dt><b>-c</b><i> COMPONENT</i>, <b>--component</b>=<i>COMPONENT</i></dt> 
<dd>Specify the component to sync from.</dd> 
<dt><b>-b</b><i> BUG</i>, <b>--bug</b>=<i>BUG</i></dt> 
<dd>Mark a Launchpad bug as being fixed by this upload.</dd> 
<dt><b>-s</b><i> USERNAME</i>, <b>--sponsor</b>=<i>USERNAME</i></dt> 
<dd>Sponsor the sync for <i>USERNAME</i> (a Launchpad username).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more progress information.</dd> 
<dt><b>-F</b>, <b>--fakesync</b></dt> 
<dd>Perform a fakesync, to work around a tarball mismatch between Debian and Ubuntu. This option ignores blocklisting, and performs a local sync. It implies <b>--no-lp</b>, and will leave a signed <b>.changes</b> file for you to upload.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force sync over the top of Ubuntu changes.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd> 
<dt><b>-l</b><i> INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></dt> 
<dd>Launchpad instance to connect to (default: production).</dd> 
<dt><b>--simulate</b></dt> 
<dd>Show what would be done, but don't actually do it.</dd>
</dl> <h2>LOCAL SYNC PREPARATION OPTIONS</h2>
<dl> 
<dt>Options that only apply when using <b>--no-lp</b>:</dt> 
 
<dt><b>--no-lp</b></dt> 
<dd>Construct sync locally, rather than letting Launchpad copy the package directly. It will leave a signed <b>.changes</b> file for you to upload. See the <b>WARNING</b> above.</dd> 
<dt><b>-n</b><i> UPLOADER_NAME</i>, <b>--uploader-name</b>=<i>UPLOADER_NAME</i></dt> 
<dd>Use UPLOADER_NAME as the name of the maintainer for this upload instead of evaluating DEBFULLNAME and UBUMAIL. This option may only be used in <b>--no-lp</b> mode.</dd> 
<dt><b>-e</b><i> UPLOADER_EMAIL</i>, <b>--uploader-email</b>=<i>UPLOADER_EMAIL</i></dt> 
<dd>Use UPLOADER_EMAIL as the email address of the maintainer for this upload instead of evaluating DEBEMAIL and UBUMAIL. This option may only be used in <b>--no-lp</b> mode.</dd> 
<dt><b>-k</b><i> KEYID</i>, <b>--key</b>=<i>KEYID</i></dt> 
<dd>Specify the key ID to be used for signing.</dd> 
<dt><b>--dont-sign</b></dt> 
<dd>Do not sign the upload.</dd> 
<dt><b>-d <i>DEBIAN_MIRROR</i>, <b>--debian-mirror</b>=<i>DEBIAN_MIRROR</i></b></dt> 
<dd>Use the specified mirror. Should be in the form <b>http://ftp.debian.org/debian</b>. If the package isn't found on this mirror, <b>syncpackage</b> will fall back to the default mirror.</dd> 
<dt><b>-s <i>UBUNTU_MIRROR</i>, <b>--debsec-mirror</b>=<i>UBUNTU_MIRROR</i></b></dt> 
<dd>Use the specified Debian security mirror. Should be in the form <b>http://archive.ubuntu.com/ubuntu</b>. If the package isn't found on this mirror, <b>syncpackage</b> will fall back to the default mirror.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEBFULLNAME</b>, <b>DEBEMAIL</b>, <b>UBUMAIL</b></dt> 
<dd>Used to determine the uploader (if not supplied as options). See <b>ubuntu-dev-tools</b>(5) for details.</dd>
</dl>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>SYNCPACKAGE_DEBIAN_MIRROR</b>, <b>UBUNTUTOOLS_DEBIAN_MIRROR</b></dt> 
<dd>The default value for <b>--debian-mirror</b>.</dd> 
<dt><b>SYNCPACKAGE_UBUNTU_MIRROR</b>, <b>UBUNTUTOOLS_DEBSEC_MIRROR</b></dt> 
<dd>The default value for <b>--ubuntu-mirror</b>.</dd> 
<dt><b>SYNCPACKAGE_KEYID</b>, <b>UBUNTUTOOLS_KEYID</b></dt> 
<dd>The default value for <b>--key</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>requestsync</b>(1), <b>ubuntu-dev-tools</b>(5)</p> <h2>AUTHOR</h2>
<p><b>syncpackage</b> was written by Martin Pitt &lt;martin.pitt@canonical.com&gt; and Benjamin Drung &lt;bdrung@ubuntu.com&gt;.</p>
<p>This manual page was written by Luca Falavigna &lt;dktrkranz@ubuntu.com&gt;</p>
<p>Both are released under GNU General Public License, version 3.</p>
