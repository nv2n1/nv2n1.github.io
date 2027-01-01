---
title: "rmadison(1)"
name: "rmadison"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmadison/"
description: "rmadison – Remotely query the Debian archive database about packages"
---

<p>rmadison -- Remotely query the Debian archive database about packages</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>rmadison</b> [<i>OPTIONS</i>] <i>PACKAGE</i> ...</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>dak ls</b> queries the Debian archive database (&quot;projectb&quot;) and displays which package version is registered per architecture/component/suite. The CGI at <b>https://qa.debian.org/madison.php</b> provides that service without requiring SSH access to ftp-master.debian.org or the mirror on mirror.ftp-master.debian.org. This script, <b>rmadison</b>, is a command line frontend to this CGI.</p>
<p>Ubuntu has no such CGI. Queries against an <b>https://api.launchpad.net/</b> URL, such as the <b>ubuntu</b> shorthand, are instead answered by asking the Launchpad web service for the published sources and binaries and formatting the reply like <b>madison</b> would. See &quot;LAUNCHPAD ARCHIVES&quot; below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--architecture=</b><i>ARCH</i></dt> 
<dd>only show info for ARCH(s)</dd> 
<dt><b>-b</b>, <b>--binary-type=</b><i>TYPE</i></dt> 
<dd>only show info for binary TYPE</dd> 
<dt><b>-c</b>, <b>--component=</b><i>COMPONENT</i></dt> 
<dd>only show info for COMPONENT(s)</dd> 
<dt><b>-g</b>, <b>--greaterorequal</b></dt> 
<dd>show buildd 'dep-wait pkg &gt;= {highest version}' info</dd> 
<dt><b>-G</b>, <b>--greaterthan</b></dt> 
<dd>show buildd 'dep-wait pkg &gt;&gt; {highest version}' info</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>-s</b>, <b>--suite=</b><i>SUITE</i></dt> 
<dd>only show info for this suite</dd> 
<dt><b>-r</b>, <b>--regex</b></dt> 
<dd>treat PACKAGE as a regex <p><b>Note:</b> Since <b>-r</b> can easily DoS the database (&quot;-r .&quot;), this option is not supported by the CGI on qa.debian.org and most other installations.</p> </dd> 
<dt><b>-S</b>, <b>--source-and-binary</b></dt> 
<dd>show info for the binary children of source pkgs</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>show projectb snapshot and reload time (not supported by all archives)</dd> 
<dt><b>-u</b>, <b>--url=</b><i>URL</i>[<b>,</b><i>URL</i> ...]</dt> 
<dd>use <i>URL</i> for the query. Supported shorthands are <br/> <b>debian</b> https://api.ftp-master.debian.org/madison <br/> <b>new</b> https://api.ftp-master.debian.org/madison?s=new <br/> <b>qa</b> https://qa.debian.org/madison.php <br/> <b>ubuntu</b> https://api.launchpad.net/devel/ubuntu/+archive/primary <br/> <b>udd</b> https://qa.debian.org/cgi-bin/madison.cgi <br/> <b>all</b> https://qa.debian.org/cgi-bin/madison.cgi?table=all <br/> <b>archive</b> https://qa.debian.org/cgi-bin/madison.cgi?table=archived <br/> <b>ports</b> https://qa.debian.org/cgi-bin/madison.cgi?table=ports <p>See the <b>RMADISON_URL_MAP_</b> variable below for a method to add new shorthands.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>show version and exit</dd> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>don't read the devscripts configuration files</dd>
</dl>
<p>ARCH, COMPONENT and SUITE can be comma (or space) separated lists, e.g. --architecture=amd64,i386</p> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>RMADISON_URL_MAP_</b><i>SHORTHAND</i>=<i>URL</i></dt> 
<dd>Add an entry to the set of shorthand URLs listed above. <i>SHORTHAND</i> should be replaced with the shorthand form to be used to refer to <i>URL</i>. <p>Multiple shorthand entries may be specified by using multiple <b>RMADISON_URL_MAP_*</b> variables.</p> </dd> 
<dt><b>RMADISON_DEFAULT_URL</b>=<i>URL</i></dt> 
<dd>Set the default URL to use unless overridden by a command line option. For Debian this defaults to debian. For Ubuntu this defaults to ubuntu.</dd> 
<dt><b>RMADISON_ARCHITECTURE</b>=<i>ARCH</i></dt> 
<dd>Set the default architecture to use unless overridden by a command line option. To run an unrestricted query when <b>RMADISON_ARCHITECTURE</b> is set, use <b>--architecture='*'</b>.</dd> 
<dt><b>RMADISON_SSL_CA_FILE</b>=<i>FILE</i></dt> 
<dd>Use the specified CA file instead of the default CA bundle for curl/wget, passed as --cacert to curl, and as --ca-certificate to wget.</dd> 
<dt><b>RMADISON_SSL_CA_PATH</b>=<i>PATH</i></dt> 
<dd>Use the specified CA directory instead of the default CA bundle for curl/wget, passed as --capath to curl, and as --ca-directory to wget.</dd>
</dl> <h2>LAUNCHPAD ARCHIVES</h2>
<p>Any <i>URL</i> under <b>https://api.launchpad.net/</b> is queried through the Launchpad web service rather than through a <b>madison</b> CGI. Besides the <b>ubuntu</b> shorthand this also works for any other archive Launchpad knows about, for instance a PPA:</p>

<pre>  RMADISON_URL_MAP_MYPPA=https://api.launchpad.net/devel/~user/+archive/ubuntu/ppa
</pre>
<p>Only <b>-a</b>, <b>-c</b>, <b>-g</b>, <b>-G</b>, <b>-s</b> and <b>-S</b> are supported for such a query. <b>-b</b>, <b>-r</b> and <b>-t</b> have no equivalent in the web service and are ignored with a warning.</p> <h2>NOTES</h2>
<p><b>dak ls</b> was formerly called <b>madison</b>.</p>
<p>The protocol used by rmadison is fairly simple, the CGI accepts query the parameters a, b, c, g, G, r, s, S, t, and package. The parameter text is passed to enable plain-text output.</p> <h2>SEE ALSO</h2>
<p><b>dak</b>(1), <b>madison-lite</b>(1)</p> <h2>AUTHOR</h2>
<p>rmadison and https://qa.debian.org/madison.php were written by Christoph Berg &lt;myon@debian.org&gt;. dak was written by James Troup &lt;james@nocrew.org&gt;, Anthony Towns &lt;ajt@debian.org&gt;, and others.</p>
