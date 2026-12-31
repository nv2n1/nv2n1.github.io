---

title: "pcp-verify(1)"
name: "pcp-verify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-verify/"
description: "pcp-verify – verify aspects of a PCP installation"
---

<p><b>pcp-verify</b> - verify aspects of a PCP installation</p> <h2>SYNOPSIS</h2>
<pre><code>pcp verify [-a archive] [-D debug] [-h host] [-csvV?]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-verify</b> inspects various aspects of a PCP collector installation and reports on whether it is configured correctly for certain modes of operation.</p>
<p>By default, <b>pcp-verify</b> checks that PMCD is running and no agents are in a failed state. These checks can be extended and refined using the command line options.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Use the <i>archive</i> for verification.</dd> 
<dt><b>-c</b>, <b>--containers</b></dt> 
<dd>Verify the collector installation for monitoring containers.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Connect to the PMCD on <i>host</i> for verification.</dd> 
<dt><b>-s</b>, <b>--secure</b></dt> 
<dd>Verify that the required components for encrypted communication are in place.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the verbosity, and report on each check as it is made. In the absence of any issues found, <b>pcp-verify</b> operates silently.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>pcp-verify</b> will exit with a non-zero status if it finds anything worth reporting, otherwise it is silent and returns zero.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1).</p>
