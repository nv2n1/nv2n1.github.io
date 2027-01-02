---
title: "backportpackage(1)"
name: "backportpackage"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backportpackage/"
description: "backportpackage – helper to test package backports"
---

<p>backportpackage – helper to test package backports</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>backportpackage [<i>additional options</i>]</b></dt> 
<dd>--upload &lt;<i>upload target</i>&gt; <br/> &lt;<i>source package name or .dsc URL/file</i>&gt;</dd>
</dl><p>backportpackage -h</p><h2>DESCRIPTION</h2>
<p><b>backportpackage</b> fetches a package from one distribution release or from a specified .dsc path or URL and creates a no-change backport of that package to one or more Ubuntu releases release, optionally doing a test build of the package and/or uploading the resulting backport for testing.</p>
<p>Unless a working directory is specified, the backported package is fetched and built in a temporary directory in <b>/tmp</b>, which is removed once the script finishes running.</p>
<p><b>backportpackage</b> is only recommended for testing backports in a PPA, not uploading backports to the Ubuntu archive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d <i>DEST</i>, <b>--destination</b>=<i>DEST</i></b></dt> 
<dd>Backport the package to the specified Ubuntu release. If this option is unspecified, then <b>backportpackage</b> defaults to the release on which it is currently running.</dd> 
<dt><b>-s <i>SOURCE</i>, <b>--source</b>=<i>SOURCE</i></b></dt> 
<dd>Backport the package from the specified release, which can be any release of your distribution or any of your distribution's parent distributions. If neither this option nor <b>--version</b> are specified, then <b>backportpackage</b> defaults to the current development release for your distribution.</dd> 
<dt><b>-S <i>SUFFIX</i>, <b>--suffix</b>=<i>SUFFIX</i></b></dt> 
<dd>Add the specified suffix to the version number when backporting. <b>backportpackage</b> will always append ~ubuntu<i>DESTINATION</i>.1 to the original version number, and if <i>SUFFIX</i> is specified, it is appended to that, to get version numbers of the form <i>ORIGINAL_VERSION</i>~ubuntu<i>DESTINATION</i>.1<i>SUFFIX</i>. If the backported package is being uploaded to a PPA, then <i>SUFFIX</i> defaults to <b>~ppa1</b>, otherwise the default is blank.</dd> 
<dt><b>-b, <b>--build</b></b></dt> 
<dd>Build the package with the specified builder before uploading. Note for <b>cowbuilder</b>(8) and <b>pbuilder</b>(8) users: This assumes the common configuration, where the <b>ARCH</b> and <b>DIST</b> environment is read by <b>pbuilderrc</b>(5) to select the correct base image.</dd> 
<dt><b>-B <i>BUILDER</i>, <b>--builder</b>=<i>BUILDER</i></b></dt> 
<dd>Use the specified builder to build the package. Supported are <b>cowbuilder</b>(8), <b>cowbuilder-dist</b>(1), <b>pbuilder</b>(8), <b>pbuilder-dist</b>(1), and <b>sbuild</b>(1). The default is <b>pbuilder</b>(8).</dd> 
<dt><b>-U, <b>--update</b></b></dt> 
<dd>Update the build environment before attempting to build.</dd> 
<dt><b>-u <i>UPLOAD</i>, <b>--upload</b>=<i>UPLOAD</i></b></dt> 
<dd>Upload to <i>UPLOAD</i> with <b>dput</b>(1) (after confirmation).</dd> 
<dt><b>-k <i>KEYID</i>, <b>--key</b>=<i>KEYID</i></b></dt> 
<dd>Specify the key ID to be used for signing.</dd> 
<dt><b>--dont-sign</b></dt> 
<dd>Do not sign the upload.</dd> 
<dt><b>-y, <b>--yes</b></b></dt> 
<dd>Do not prompt before uploading to a PPA. For everyone's safety, this option is ignored if <i>UPLOAD</i> is <b>ubuntu</b>.</dd> 
<dt><b>-v <i>VERSION</i>, <b>--version</b>=<i>VERSION</i></b></dt> 
<dd>If the <b>--source</b> option is specified, then <b>backportpackage</b> verifies that the current version of <i>source</i> <i>package</i> in <i>SOURCE</i> is the same as <i>VERSION</i>. Otherwise, <b>backportpackage</b> finds version <i>VERSION</i> of <i>source</i> <i>package</i> in your distribution's publishing history, regardless of the release in which it was published (or if that version is still current). This option is ignored if a .dsc URL or path is passed in instead of a source package name.</dd> 
<dt><b>-w <i>WORKDIR</i>, <b>--workdir</b>=<i>WORKDIR</i></b></dt> 
<dd>If <i>WORKDIR</i> is specified, then all files are downloaded, unpacked, built into, and otherwise manipulated in <i>WORKDIR</i>. Otherwise, a temporary directory is created, which is deleted before <i>backportpackage</i> exits.</dd> 
<dt><b>-r, <b>--release-pocket</b></b></dt> 
<dd>Target the upload at the release pocket, rather than the <b>-backports</b> pocket. This is required for Launchpad PPAs, which are pocket-less (and the default, when the upload target is a PPA).</dd> 
<dt><b>-m <i>MIRROR</i>, <b>--mirror</b>=<i>MIRROR</i></b></dt> 
<dd>Use the specified mirror. Should be in the form <b>http://archive.ubuntu.com/ubuntu</b>. If the package isn't found on this mirror, <b>backportpackage</b> will use Launchpad.</dd> 
<dt><b>-c <i>BUG</i>, <b>--close</b>=<i>BUG</i></b></dt> 
<dd>Include a Launchpad closer for the specified bug in the auto-generated changelog. In the future, this may actually close the bug, but currently does not.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEBFULLNAME</b>, <b>DEBEMAIL</b>, <b>UBUMAIL</b></dt> 
<dd>Used to determine the uploader (if not supplied as options). See <b>ubuntu-dev-tools</b>(5) for details.</dd>
</dl>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>BACKPORTPACKAGE_BUILDER</b>, <b>UBUNTUTOOLS_BUILDER</b></dt> 
<dd>The default value for <b>--builder</b>.</dd> 
<dt><b>BACKPORTPACKAGE_UPDATE_BUILDER</b>, <b>UBUNTUTOOLS_UPDATE_BUILDER</b></dt> 
<dd>The default value for <b>--update</b>.</dd> 
<dt><b>BACKPORTPACKAGE_UPLOAD</b></dt> 
<dd>The default value for <b>--upload</b>.</dd> 
<dt><b>BACKPORTPACKAGE_WORKDIR</b>, <b>UBUNTUTOOLS_WORKDIR</b></dt> 
<dd>The default value for <b>--workdir</b>.</dd> 
<dt><b>BACKPORTPACKAGE_UBUNTU_MIRROR</b>, <b>UBUNTUTOOLS_UBUNTU_MIRROR</b></dt> 
<dd>The default value for <b>--mirror</b> if the specified <i>SOURCE</i> release is an Ubuntu release.</dd> 
<dt><b>BACKPORTPACKAGE_DEBIAN_MIRROR</b>, <b>UBUNTUTOOLS_DEBIAN_MIRROR</b></dt> 
<dd>The default value for <b>--mirror</b> if the specified <i>SOURCE</i> release is a Debian release.</dd> 
<dt><b>BACKPORTPACKAGE_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Test-build in your PPA a backport of znc from the current development release to your workstation's release, deleting the build products afterwards:</p>
<dl> 
 
<dd> <pre><b>backportpackage -u ppa:<i>user</i>/<i>ppa</i><b> znc</b></b></pre> </dd>
</dl>
<p>Backport squashfs-tools from Maverick to both Karmic and Lucid and test-build both locally, leaving all build products in the current working directory:</p>
<dl> 
 
<dd> <pre><b>backportpackage -b -s maverick -d karmic -d lucid -w . \</b>
<b>   squashfs-tools</b></pre> </dd>
</dl>
<p>Fetch a package from a PPA, backport it to Hardy, then upload it back to the same PPA:</p>
<dl> 
 
<dd> <pre><b>backportpackage -d hardy -u ppa:<i>user</i>/<i>ppa</i> \</b>
<b>   https://launchpad.net/<i>some/file.dsc</i></b></pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ubuntu-dev-tools</b>(5)</p> <h2>AUTHOR</h2>
<p><b>backportpackage</b> and this manpage were written by Evan Broder &lt;evan@ebroder.net&gt;</p>
<p>Both are released under GNU General Public License, version 2.</p>
