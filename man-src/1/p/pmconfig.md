---

title: "pmconfig(1)"
name: "pmconfig"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmconfig/"
description: "pmconfig – Performance Co-Pilot configuration parameters"
---

<p><b>pmconfig</b> - Performance Co-Pilot configuration parameters</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmconfig [-alLs?] [name ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmconfig</b> displays the values for some or all configuration parameters of the local Performance Co-Pilot toolkit installation.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Reports all configuration parameters in the default format.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Synonym for the <b>-a</b> option, reports the same (default) format.</dd> 
<dt><b>-L</b>, <b>--library</b></dt> 
<dd>This option changes the default reporting mode so that the capabilities of the PCP library are reported, rather than the PCP environment.</dd> 
<dt><b>-s</b>, <b>--shell</b></dt> 
<dd>An output format suitable for sourcing in shell scripts which ensures configuration information is quoted and preceded by an export statement. When not reporting the library capabilities, this mode will produce a statement that does not override an existing setting in the environment for PCP configuration variables.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl>
<p>In the default operating mode, <b>pmconfig</b> is often used in conjunction with the <b>$PCP_DIR</b> environment variable to setup scripts running under the Windows operating system, where the filesystem hierarchy differs greatly to the of Linux/UNIX-based operating systems.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
