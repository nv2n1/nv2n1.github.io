---
title: "pmrepconf(1)"
name: "pmrepconf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmrepconf/"
description: "pmrepconf – create/edit a pmrep configuration file"
---

<p><b>pmrepconf</b> - create/edit a pmrep configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>pmrepconf [-crvV?] [-D debug] [-d groupsdir] [-g grouptag] [-o option] [-h host] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmrepconf</b> may be used to create and modify a generic configuration file for <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) and related utilities in the <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5) format.</p>
<p>If <i>configfile</i> does not exist, <b>pmrepconf</b> will create a generic configuration file with a set of discovered metrics in a [metrics] section.</p>
<p>Once created, <i>configfile</i> may be used with the <b>-c</b> option to <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) and related utilities such as <b>pcp2elasticsearch</b>(2) and <b>pcp2spark</b>(2).</p>
<p>If <i>configfile</i> does exist, <b>pmrepconf</b> will prompt for input from the user to enable or disable groups of related performance metrics.</p>
<p>Group selection requires a simple <b>y</b> (yes) or <b>n</b> (no) response to the prompt <b>Log this group?</b>.</p>
<p>Other responses at this point may be used to select additional control functions as follows:</p>
<dl> 
<dt><b>m</b></dt> 
<dd>Report the names of the metrics in the current group.</dd> 
<dt><b>q</b></dt> 
<dd>Finish with group selection (quit) and make no further changes to this group or any subsequent group.</dd> 
<dt><b>/</b><i>pattern</i><b></b></dt> 
<dd>Make no change to this group but search for a group containing <i>pattern</i> in the description of the group or the names of the associated metrics.</dd>
</dl>
<p>When run from automated setup processes, the <b>-c</b> option is used to indicate that <i>pmrepconf</i> is in auto-create mode and no interactive dialog takes place. The output <i>configfile</i> has an additional comment message and timestamp indicating this fact, so that it can be identified and subsequently updated using <b>-c</b> again. This option is not appropriate for interactive use of the tool.</p>
<p>More verbose output may be enabled with the <b>-v</b> option.</p> <h2>SETUP GROUP FILES</h2>
<p>When an initial <i>configfile</i> is created, the default specifications come from a set of group files below the <i>groupsdir</i> specified with the <b>-d</b> option (the default <i>groupsdir</i> is <b>$PCP_VAR_DIR/config/pmlogconf</b> which is most commonly correct, so the <b>-d</b> option is rarely used in practice).</p>
<p>The directory structure and format of files below <i>groupsdir</i> is shared with the <b>pmlogconf (1)</b> utility, and described in detail on that manual page. When used by <b>pmrepconf</b> all interval settings are ignored.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Enable non-interactive, auto-create mode.</dd> 
<dt><b>-d</b> <i>groupsdir</i>, <b>--groups</b>=<i>groupsdir</i></dt> 
<dd>Specify the path to the <i>groupsdir</i> directory.</dd> 
<dt><b>-g</b> <i>grouptag</i>, <b>--group</b>=<i>grouptag</i></dt> 
<dd>Query logging state for the specific group named <i>grouptag</i>.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Performance metrics source is <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than on the default localhost.</dd> 
<dt><b>-o</b> <i>option</i>, <b>--option</b>=<i>option</i></dt> 
<dd>Specify an option to be added to the [option] section of the generated <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5) file. This command line option can be presented multiple times in order to added multiple lines in the [option] section.</dd> 
<dt><b>-r</b>, <b>--reprobe</b></dt> 
<dd>Reconsider every group for inclusion in the <i>configfile</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p><b>pmrepconf</b> overrides any <b>$PCP_DERIVED_CONFIG</b> environment variable to an empty string, for performance reasons.</p>
<p><b>pmrepconf</b> honours the <b>$PMCD_WAIT_TIMEOUT</b> environment variable when probing and creating new <b>pmrep</b> configuration files. It uses a default timeout value of 10 seconds for this, in the absence of an environment setting.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b>pcp2elasticsearch</b>(1), <b>pcp2spark</b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmrep-conf/">pmrep.conf</a></b>(5)</p>
