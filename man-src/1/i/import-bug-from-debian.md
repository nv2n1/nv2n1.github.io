---
title: "import-bug-from-debian(1)"
name: "import-bug-from-debian"
section: "1"
letter: "i"
url: "/docs/linux/man/1-import-bug-from-debian/"
description: "import-bug-from-debian – Import bugs from Debian's BTS, and file them against Ubuntu in LP."
---

<p>import-bug-from-debian – Import bugs from Debian's BTS, and file them against Ubuntu in LP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>import-bug-from-debian [options] bug...
import-bug-from-debian -h</code></pre><h2>DESCRIPTION</h2>
<p><b>import-bug-from-debian</b> clones bugs from Debian's BTS into Launchpad. Each <i>bug</i> listed on the command line has its initial report re-filed against the same source package in Ubuntu. The Ubuntu bug is linked back to its Debian counterpart.</p>
<p>Each <i>bug</i> may be provided either as a bug number or URL.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--browserless</b></dt> 
<dd>Don't open the bug in a browser at the end.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>-p <i>PACKAGE</i>, <b>--package</b>=<i>PACKAGE</i></b></dt> 
<dd>Launchpad package to file bug against, if not the same source package name as Debian. Useful for importing removal bugs filed against <b>ftp.debian.org</b>.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>IMPORT_BUG_FROM_DEBIAN_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ubuntu-dev-tools</b>(5)</p> <h2>AUTHORS</h2>
<p><b>import-bug-from-debian</b> was written by James Westby &lt;james.westby@ubuntu.com&gt;, and this manual page was written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 2.</p>
