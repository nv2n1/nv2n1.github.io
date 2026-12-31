---

title: "pmerr(1)"
name: "pmerr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmerr/"
description: "pmerr – translate Performance Co-Pilot error codes into error messages"
---

<p><b>pmerr</b> - translate Performance Co-Pilot error codes into error messages</p> <h2>SYNOPSIS</h2>
<pre><code>pmerr [-?] code ...
pmerr -l</code></pre><h2>DESCRIPTION</h2>
<p><b>pmerr</b> accepts standard Performance Co-Pilot (PCP) error codes via the <i>code</i> argument(s) and generates the corresponding error text.</p>
<p>Each <i>code</i> may be an integer, a hexadecimal value or a hexadecimal value prefixed by either ``0x'' or ``0X''.</p>
<p>Error codes must be less than zero, so if <i>code</i> is a positive number, a warning message is produced, and the negated value is used.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>This alternative invocation causes all known error codes to be listed, along with their symbolic names and error text.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
