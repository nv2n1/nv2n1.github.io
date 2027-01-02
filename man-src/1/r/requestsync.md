---
title: "requestsync(1)"
name: "requestsync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-requestsync/"
description: "requestsync – helper to file sync requests for Ubuntu"
---

<p>requestsync – helper to file sync requests for Ubuntu</p> <h2>SYNOPSIS</h2>
<pre><code>requestsync [-d distro] [-nse] [-k keyid] &lt;source package&gt; [target release] [base version]
requestsync --lp [-nse] &lt;source package&gt; &lt;target release&gt; [base version]
requestsync -h</code></pre><h2>DESCRIPTION</h2>
<p><b>requestsync</b> looks at the versions of &lt;source package&gt; in Debian and Ubuntu and prompts for an explanation of why the Ubuntu changes (if there are any) should be dropped. The changelog entry is then downloaded from packages.debian.org, and the sync request bug is filed in launchpad. Alternatively, the sync request can be filed by GPG-signed email (option <b>--email</b>).</p>

<p><b>requestsync</b> checks if you have the permissions to request the sync from the archive administrators directly by checking if you have upload permissions for that package through package set permissions or component permissions. If you don't have upload permissions, the script will subscribe the necessary team with approval rights to the bug report for you.</p>
<p>This check is only performed if <b>requestsync</b> is allowed to use the LP API (not email submission). In the other case <b>requestsync</b> relies on that you answer the question about upload permissions honestly to determine if a team with approval rights is to be subscribed to the bug.</p>
<p>If you have permission to upload the package directly, then you may prefer to use <b>syncpackage</b> instead to copy the package using the Launchpad API. At some future point, <b>requestsync</b> will be changed to do this automatically.</p>

<p><b>requestsync</b> uses launchpadlib authentication to file its requests.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for requestsync:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-d</b></dt> 
<dd>Specifies which Debian distribution a package should be synced from. Default is <i>unstable</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Specifies that the package is a new package, and requestsync should not attempt to look it up in Ubuntu since it will not exist.</dd> 
<dt><b>-k <i>&lt;keyid&gt;</i></b></dt> 
<dd>Specifies your GPG key. This is only used if the sync request is mailed to Launchpad.</dd> 
<dt><b>--email</b></dt> 
<dd>Use GPG-signed email to file the bug, rather than launchpadlib.</dd> 
<dt><b>-s</b></dt> 
<dd>Specifies that you require sponsorship. You need this option if you don't have upload permissions for that package. This disables the upload permissions check described above.</dd> 
<dt><b>-C</b></dt> 
<dd>Allow changelog to be manually filled in when missing. <b>requestsync</b> gets Debian changelogs from packages.debian.org, which isn't in sync with the Debian archive. To request a sync before the changelog is available, pass this option, and provide the changelog entries yourself.</dd> 
<dt><b>-e</b></dt> 
<dd>Use this flag after FeatureFreeze for non-bug fix syncs. <b>requestsync</b> will subscribe ubuntu-release team instead of sponsorship team.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd> 
<dt><b>&lt;source package&gt;</b></dt> 
<dd>This is the source package that you would like to be synced from Debian.</dd> 
<dt><b>&lt;target release&gt;</b></dt> 
<dd>This is the release that you would like the source package to be synced into. This should always be the latest development release of Ubuntu.</dd> 
<dt><b>[base version]</b></dt> 
<dd>In some cases, the base version (where the Ubuntu package started differing from the Debian package) cannot be automatically determined. Specify this option in this case.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>requestsync</b> uses the following variables which should be set in your shell's configuration by adding <i>export VARIABLE=</i> lines, where VARIABLE is one of the following:</p>
<dl> 
<dt><b>UBUMAIL</b>, <b>DEBEMAIL</b></dt> 
<dd>Specifies which email should be used when sending to Launchpad.</dd>
</dl>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>REQUESTSYNC_SMTP_SERVER</b></dt> 
<dd>Set which SMTP server to use when sending mail. If unspecified this defaults to launchpad's SMTP servers (the eventual destination).</dd> 
<dt><b>REQUESTSYNC_SMTP_PORT</b></dt> 
<dd>Sets which port of the SMTP server to use. Default is 25.</dd> 
<dt><b>REQUESTSYNC_SMTP_USER</b> and <b>REQUESTSYNC_SMTP_PASS</b></dt> 
<dd>Sets the username and password to use when authenticating to the SMTP server.</dd> 
<dt><b>REQUESTSYNC_USE_LPAPI</b></dt> 
<dd>Setting this to <i>no</i> is equivalent to running with <b>--email</b>.</dd> 
<dt><b>REQUESTSYNC_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.</dd> 
<dt><b>REQUESTSYNC_KEYID</b>, <b>UBUNTUTOOLS_KEYID</b></dt> 
<dd>The default value for <b>-k</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rmadison/">rmadison</a></b>(1), <b>syncpackage</b>(1), <b>ubuntu-dev-tools</b>(5)</p>
 <h2>AUTHOR</h2>
<p><b>requestsync</b> and this manual page were written by the Ubuntu MOTU Team.</p>
<p>Both are released under the GNU General Public License, version 2.</p>
