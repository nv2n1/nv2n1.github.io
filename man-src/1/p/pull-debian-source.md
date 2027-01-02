---
title: "pull-debian-source(1)"
name: "pull-debian-source"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pull-debian-source/"
description: "pull-pkg – download a package for Debian, Ubuntu, UCA, or a PPA"
---

<p>pull-pkg – download a package for Debian, Ubuntu, UCA, or a PPA</p>
 <h2>SYNOPSIS</h2>
<pre><code>pull-pkg [options] &lt;package name&gt; [release|version]</code></pre><h2>DESCRIPTION</h2>
<p><b>pull-pkg</b> downloads the specified <i>version</i> of &lt;<i>package name</i>&gt;, or the latest version from the specified <i>release</i>. To request a version from a particular pocket say <i>release</i><b>-</b><i>pocket</i> (with a magic <b>-release</b> for only the release pocket). If no <i>pocket</i> is specified, all pockets will be searched except -backports. If no <i>version</i> or <i>release</i> is specified, the latest version in the development release will be downloaded.</p>
<p>There are convenience scripts that set pull type and distribution appropriately: these are <b>pull-lp-source</b>, <b>pull-lp-debs</b>, <b>pull-lp-ddebs</b>, and <b>pull-lp-udebs</b>, which all pull Ubuntu packages; <b>pull-debian-source</b>, <b>pull-debian-debs</b>, <b>pull-debian-ddebs</b>, and <b>pull-debian-udebs</b>, which all pull Debian packages; <b>pull-uca-source</b>, <b>pull-uca-debs</b>, <b>pull-uca-ddebs</b>, and <b>pull-uca-udebs</b>, which all pull Ubuntu Cloud Archive packages; and <b>pull-ppa-source</b>, <b>pull-ppa-debs</b>, <b>pull-ppa-ddebs</b>, and <b>pull-ppa-udebs</b>, which all pull from a specified Personal Package Archive on Launchpad. Each script pulls the file type in its name, i.e. <i>source</i>, <i>debs</i>, <i>ddebs</i>, or <i>udebs</i>.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for pull-pkg:</p>
<dl> 
<dt><i>package name</i></dt> 
<dd>This is name of the package to downloaded. You can use either the source package name, or binary package name.</dd> 
<dt><i>version</i></dt> 
<dd>This is the version of the package to downloaded.</dd> 
<dt><i>release</i></dt> 
<dd>This is the release to downloaded from. For debian, you can use either the release name like <b>jessie</b> or <b>sid</b>, or you can use the special release names <b>unstable</b>, <b>stable</b>, or <b>testing</b>. For ubuntu, you can use either the release name like <b>xenial</b> or the release-pocket like <b>xenial-proposed</b>. For ubuntu cloud archive (uca) you can use either the uca release name like <b>mitaka</b> or the ubuntu and uca release names like <b>trusty-mitaka</b>. Defaults to the current development release.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose about what is being done.</dd> 
<dt><b>-d</b>, <b>--download-only</b></dt> 
<dd>Do not extract the source package (applies only to source packages).</dd> 
<dt><b>-m <i>MIRROR</i>, <b>--mirror</b>=<i>MIRROR</i></b></dt> 
<dd>Use the specified mirror server. Should be in the form <b>http://archive.ubuntu.com/ubuntu</b> or <b>http://deb.debian.org/debian</b>. If not specified or if the package is not found on the specified mirror, this will fall back to the default mirror(s) and/or mirror(s) from environment variables, and then will fall back to Launchpad or Debian Snapshot. This can be specified multiple times to try multiple mirrors.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not use mirrors from the default configuration, or from any environment variables.</dd> 
<dt><b>-a <i>ARCH</i>, <b>--arch</b>=<i>ARCH</i></b></dt> 
<dd>Get binary packages from the <i>ARCH</i> architecture. Defaults to the local architecture, if it can be deteected.</dd> 
<dt><b>-p <i>PULL</i>, <b>--pull</b>=<i>PULL</i></b></dt> 
<dd>What to pull: <b>source</b>, <b>debs</b>, <b>ddebs</b>, <b>udebs</b>, or <b>list</b>. The <b>list</b> action only lists all a package's source and binary files, but does not actually download any. Defaults to <b>source</b>.</dd> 
<dt><b>-D <i>DISTRO</i>, <b>--distro</b>=<i>DISTRO</i></b></dt> 
<dd>Pull from: <b>debian</b>, <b>uca</b>, <b>ubuntu</b>, or a <b>ppa</b>. <b>lp</b> can be used instead of <b>ubuntu</b>. Any string containing <b>cloud</b> can be used instead of <b>uca</b>. If pulling from a ppa, you must specify the PPA. Defaults to <b>ubuntu</b>.</dd> 
<dt><b>--ppa=ppa:<i>USER/NAME</i></b></dt> 
<dd>Applies only when <b>distro</b> is <i>ppa</i>. Can be provided either as a value to the <b>--ppa</b> option parameter, or as a plain option (like <i>release</i> or <i>version</i>). When specified as a plain option, the form must be <b>ppa:USER/NAME</b>; when specified as a value to the <b>--ppa</b> option parameter, the leading <b>ppa:</b> is optional.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>UBUNTUTOOLS_UBUNTU_MIRROR</b></dt> 
<dd>The default mirror.</dd> 
<dt><b>PULL_PKG_UBUNTU_MIRROR</b></dt> 
<dd>The default mirror when using the <b>pull-pkg</b> script.</dd> 
<dt><b>PULL_[LP|DEBIAN|PPA|UCA]_[SOURCE|DEBS|DDEBS|UDEBS]_MIRROR</b></dt> 
<dd>The default mirror when using the associated script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dget/">dget</a></b>(1), <b>pull-lp-source</b>(1), <b>pull-lp-debs</b>(1), <b>pull-lp-ddebs</b>(1), <b>pull-lp-udebs</b>(1), <b>pull-debian-source</b>(1), <b>pull-debian-debs</b>(1), <b>pull-debian-ddebs</b>(1), <b>pull-debian-udebs</b>(1), <b>pull-ppa-source</b>(1), <b>pull-ppa-debs</b>(1), <b>pull-ppa-ddebs</b>(1), <b>pull-ppa-udebs</b>(1), <b>pull-uca-source</b>(1), <b>pull-uca-debs</b>(1), <b>pull-uca-ddebs</b>(1), <b>pull-uca-udebs</b>(1), <b>pull-debian-debdiff</b>(1), <b>ubuntu-dev-tools</b>(5)</p>
 <h2>AUTHOR</h2>
<p><b>pull-pkg</b> was written by Dan Streetman &lt;ddstreet@canonical.com&gt;, based on the original <b>pull-lp-source</b>; it and this manual page were written by Iain Lane &lt;iain@orangesquash.org.uk&gt;. All are released under the GNU General Public License, version 3 or later.</p>
