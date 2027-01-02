---
title: "pull-debian-debdiff(1)"
name: "pull-debian-debdiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pull-debian-debdiff/"
description: "pull-debian-debdiff – find, download, and generate a debdiff"
---

<p><b>pull-debian-debdiff</b> - find, download, and generate a debdiff</p>
 <h2>SYNOPSIS</h2>
<pre><code>pull-debian-debdiff [options] &lt;package&gt; &lt;version&gt; [distance]</code></pre><h2>DESCRIPTION</h2>
<p><b>pull-debian-debdiff</b> attempts to find and download a specific version of a Debian package and its immediate parent to generate a debdiff.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>package</i></dt> 
<dd>The source package to download and diff.</dd> 
<dt><i>version</i></dt> 
<dd>The most recent of the two versions you want to diff.</dd> 
<dt><i>distance</i></dt> 
<dd>If specified (default <b>1</b>), the debdiff is against that many versions previous.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the usage instructions and exit.</dd> 
<dt><b>-f</b>, <b>--fetch</b></dt> 
<dd>Simply download the specified version and exit.</dd> 
<dt><b>-d <i>DEBIAN_MIRROR</i>, <b>--debian-mirror</b>=<i>DEBIAN_MIRROR</i></b></dt> 
<dd>Use the specified mirror. Should be in the form <b>http://ftp.debian.org/debian</b>. If the package isn't found on this mirror, <b>pull-debian-source</b> will fall back to the default mirror.</dd> 
<dt><b>-s <i>DEBSEC_MIRROR</i>, <b>--debsec-mirror</b>=<i>DEBSEC_MIRROR</i></b></dt> 
<dd>Use the specified Debian security mirror. Should be in the form <b>http://security.debian.org</b>. If the package isn't found on this mirror, <b>pull-debian-source</b> will fall back to the default mirror.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>PULL_DEBIAN_DEBDIFF_DEBIAN_MIRROR</b>, <b>UBUNTUTOOLS_DEBIAN_MIRROR</b></dt> 
<dd>The default value for <b>--debian-mirror</b>.</dd> 
<dt><b>PULL_DEBIAN_DEBDIFF_DEBSEC_MIRROR</b>, <b>UBUNTUTOOLS_DEBSEC_MIRROR</b></dt> 
<dd>The default value for <b>--debsec-mirror</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debdiff/">debdiff</a></b>(1), <b><a href="/docs/linux/man/1-dget/">dget</a></b>(1), <b>pull-debian-source</b>(1), <b>ubuntu-dev-tools</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>pull-debian-debdiff</b> was written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;, a clone of a tool by Kees Cook &lt;kees@ubuntu.com&gt;.</p>
<p>This manual page was written by Stefano Rivera, based on the original by Andrew Starr-Bochicchio &lt;a.starr.b@gmail.com&gt;.</p>
