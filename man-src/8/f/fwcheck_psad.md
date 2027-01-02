---
title: "fwcheck_psad(8)"
name: "fwcheck_psad"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fwcheck_psad/"
description: "fwcheck_psad – look for iptables rules that log and block unwanted packets."
---

<p><b>fwcheck_psad</b> - look for iptables rules that log and block unwanted packets.</p> <h2>SYNOPSIS</h2>
<pre><code>fwcheck_psad [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>fwcheck_psad</b> parses the iptables ruleset on the underlying system to see if iptables has been configured to log and block unwanted packets by default. This program is called by <b>psad</b> , but can also be executed manually from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> --config</b></dt> 
<dd>Specify path to the psad configuration file. By default this is <b>/etc/psad/psad.conf.</b></dd> 
<dt><b> --fw-file</b></dt> 
<dd>Allow the user to analyze a specific rulset from a file rather than the local policy.</dd> 
<dt><b> --fw-analyze</b></dt> 
<dd>Analyze the local iptables ruleset and exit.</dd> 
<dt><b> --no-fw-search-all</b></dt> 
<dd>Look for specific log prefix defined through the FW_MSG_SEARCH variable(s) in the configuration file.</dd> 
<dt><b> --Lib-dir</b></dt> 
<dd>Specify path to psad lib directory.</dd> 
<dt><b> --help</b></dt> 
<dd>Display the help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b>psad</b>(8)</p> <h2>AUTHOR</h2>
<p>Michael Rash &lt;mbr@cipherdyne.org&gt;</p> <h2>BUGS</h2>
<p>Send bug reports to mbr@cipherdyne.org. Suggestions and/or comments are always welcome as well.</p> <h2>DISTRIBUTION</h2>
<p><b>psad</b> is distributed under the GNU General Public License (GPL), and the latest version may be downloaded from: <b>http://www.cipherdyne.org/</b></p>
