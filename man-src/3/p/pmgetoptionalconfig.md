---
title: "pmGetOptionalConfig(3)"
name: "pmgetoptionalconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetoptionalconfig/"
description: "pmGetConfig, pmGetOptionalConfig, pmGetAPIConfig – return values for Performance Co-Pilot configuration variables"
---

<p><b>pmGetConfig</b>, <b>pmGetOptionalConfig</b>, <b>pmGetAPIConfig</b> - return values for Performance Co-Pilot configuration variables</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>char *pmGetConfig(const char *<i>variable</i>); <br/> char *pmGetOptionalConfig(const char *<i>variable</i>); <br/> char *pmGetAPIConfig(const char *<i>feature</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The <b>pmGetConfig</b> and <b>pmGetOptionalConfig</b> functions search for <i>variable</i> first in the environment and then, if not found, in the Performance Co-Pilot (PCP) configuration file and returns the string result. If <i>variable</i> is not already in the environment, it is added with a call to <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) before returning.</p>
<p>The <b>pmGetOptionalConfig</b> function allows for failures - either from <i>variable</i> not being set at all, or due to the configuration file being missing. <b>pmGetConfig</b> is less tolerant to a missing configuration file, which it treats as a critical PCP installation failure - see the ``RETURN VALUE'' section below for further details.</p>
<p>The default location of the PCP configuration file is <b>/etc/pcp.conf</b> but this may be changed by setting <b>PCP_CONF</b> in the environment to a new location, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>The <b>pmGetAPIConfig</b> function reports on features of the PCP library. It can be used to query support for multi-threading, security extensions, and other features.</p>
<p>The <b><a href="/docs/linux/man/1-pmconfig/">pmconfig</a></b>(1) utility provides command line access to both of these interfaces, and also provides a mechanism for listing all available <b>variables</b> and <b>features</b> that are valid arguments to these routines.</p> <h2>RETURN VALUE</h2>
<p>If <i>variable</i> is not found in either the environment or the PCP configuration file, or if the configuration file is inaccessible, then <b>pmGetOptionalConfig</b> returns NULL.</p>
<p>If <i>variable</i> is found in neither the environment nor the PCP configuration file, then <b>pmGetConfig</b> returns an empty string. If the PCP configuration file is not found then a fatal error message is printed and the process will <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2) - although this sounds drastic, it is the only course of action available because the PCP configuration/installation is deemed fatally flawed.</p>
<p>The <b>pmGetAPIConfig</b> routine returns NULL on failure to lookup the requested <i>feature</i>. It does not modify the environment, and returns a pointer to a static read-only string.</p>
<p>The value returned by all of these routines is either a static pointer or pointer into the environment, and so changing it is a bad idea.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmconfig/">pmconfig</a></b>(1), <b><a href="/docs/linux/man/3-pmgetversion/">pmGetVersion</a></b>(3), <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
