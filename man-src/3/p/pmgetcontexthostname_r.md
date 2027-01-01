---
title: "pmGetContextHostName_r(3)"
name: "pmgetcontexthostname_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetcontexthostname_r/"
description: "pmGetHostName, pmGetContextHostName, pmGetContextHostName_r – return the hostname associated with a Performance Co-Pilot context"
---

<p><b>pmGetHostName</b>, <b>pmGetContextHostName</b>, <b>pmGetContextHostName_r</b> - return the hostname associated with a Performance Co-Pilot context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetHostName(int <i>id</i>, char *<i>buf</i>, int <i>buflen</i>); <br/> const char *pmGetContextHostName(int <i>id</i>); <br/> char *pmGetContextHostName_r(int <i>id</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a valid PCP context identifier previously created with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) or <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), the <b>pmGetContextHostName</b> function returns the hostname associated with <i>id</i>. The <b>pmGetContextHostName_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least <b>MAXHOSTNAMELEN</b> bytes. The <b>pmGetHostName</b> function behaves similarly again, but returns a status code to indicate success or failure.</p>
<p>If the context <i>id</i> is associated with an archive source of data, the hostname returned is extracted from the archive label using <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3).</p>
<p>For live contexts, an attempt will first be made to retrieve the hostname from the PCP collector system using <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) with the <i>pmcd.hostname</i> metric. This allows client tools using this interface to retrieve an accurate host identifier even in the presence of port forwarding and tunnelled connections.</p>
<p>Should this not succeed, then a fallback method is used. For local contexts - with local meaning any of DSO, ``localhost'' or Unix domain socket connection - a hostname will be sought via <b><a href="/docs/linux/man/3-gethostname/">gethostname</a></b>(3). For other contexts, the hostname extracted from the initial context host specification will be used.</p> <h2>RETURN VALUE</h2>
<p>If <i>id</i> is not a valid PCP context identifier, the returned hostname is a zero length string.</p>
<p>On failure, the return code of <b>pmGetHostName</b> is a negative PMAPI error code which can be processed by <b>pmErrStr_r</b>(3) for diagnostics relating to the failure to obtain the context hostname.</p> <h2>NOTES</h2>
<p><b>pmGetContextHostName</b> returns a pointer to a static buffer, so the returned value is only valid until the next call to <b>pmGetContextHostName</b> and hence is not thread-safe. Multi-threaded applications should use <b>pmGetHostName</b> or <b>pmGetContextHostName_r</b> instead.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-gethostname/">gethostname</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b>pmErrStr_r</b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetarchivelabel/">pmGetArchiveLabel</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
