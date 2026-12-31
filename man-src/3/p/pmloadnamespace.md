---
title: "pmloadnamespace(3)"
name: "pmloadnamespace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmloadnamespace/"
description: "pmLoadNameSpace – load a local PMNS for an application"
---

<p><b>pmLoadNameSpace</b> - load a local PMNS for an application</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLoadNameSpace(const char *<i>filename</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>If the application wants to force using a local Performance Metrics Name Space (PMNS) instead of a distributed PMNS then it must load the PMNS using <b>pmLoadNameSpace</b> or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3). If the application is to use a distributed PMNS, then it should NOT make a call to load the PMNS explicitly.</p>
<p>Most applications using a Performance Metrics Application Programming Interface (PMAPI) context (of any type, so PM_CONTEXT_HOST or PM_CONTEXT_ARCHIVE or PM_CONTEXT_LOCAL) should not need to call <b>pmLoadNameSpace</b>.</p>
<p>The <i>filename</i> argument designates the PMNS of interest. For applications not requiring a tailored PMNS, the special value <b>PM_NS_DEFAULT</b> may be used for <i>filename</i>, to force the default local PMNS to be loaded.</p>
<p>The default local PMNS is found in the file <i>$PCP_VAR_DIR/pmns/root</i> unless the environment variable <b>PMNS_DEFAULT</b> is set, in which case the value is assumed to be the pathname to the file containing the default local PMNS.</p>
<p>Externally a PMNS is stored in an ASCII format as described in <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5). However, note that <b>pmLoadNameSpace</b> assumes <i>filename</i> does not contain any C-style comments, preprocessor directives or macros; if this is not the case, <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) should be used instead.</p>
<p>As of Version 3.10.3 of PCP, by default, multiple names in the PMNS <b>are</b> allowed to be associated with a single Performance Metrics Identifier (PMID) and this is unconditionally allowed by <b>pmLoadNameSpace</b>. <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) provides an alternative interface with user-defined control over the handling of duplicate names for the same PMID in the PMNS.</p>
<p><b>pmLoadNameSpace</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<p>Syntax and other errors in the parsing of the PMNS are reported on <i>stderr</i> with a message of the form ``Error Parsing ASCII PMNS: ...''.</p>
<p><b>PM_ERR_DUPPMNS</b></p>
<dl> 
 
<dd>It is an error to try and load more than one PMNS, or to call either <b>pmLoadNameSpace</b> and/or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3) more than once.</dd>
</dl>
<p><b>PM_ERR_PMNS</b></p>
<dl> 
 
<dd>Syntax error in the PMNS file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/root</i></dt> 
<dd>the default local PMNS, when the environment variable <b>PMNS_DEFAULT</b> is unset</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <i><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></i>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmtrimnamespace/">pmTrimNameSpace</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
