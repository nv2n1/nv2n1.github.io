---
title: "pmloadasciinamespace(3)"
name: "pmloadasciinamespace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmloadasciinamespace/"
description: "pmLoadASCIINameSpace – establish a local PMNS for an application"
---

<p><b>pmLoadASCIINameSpace</b> - establish a local PMNS for an application</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLoadASCIINameSpace(const char *<i>filename</i>, int <i>dupok</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>If the application wants to force using a local Performance Metrics Name Space (PMNS) instead of a distributed PMNS then it must load the PMNS using <b>pmLoadASCIINameSpace</b> or <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3). If the application wants to use a distributed PMNS, then it should NOT make a call to load the PMNS explicitly.</p>
<p>Most applications using a Performance Metrics Application Programming Interface (PMAPI) context (of any type, so PM_CONTEXT_HOST or PM_CONTEXT_ARCHIVE or PM_CONTEXT_LOCAL) should not need to call <b>pmLoadASCIINameSpace</b>.</p>
<p>The <i>filename</i> argument designates the PMNS of interest. For applications not requiring a tailored PMNS, the special value <b>PM_NS_DEFAULT</b> may be used for <i>filename</i>, to force the default local PMNS to be loaded.</p>
<p>The default local PMNS is found in the file <i>$PCP_VAR_DIR/pmns/root</i> unless the environment variable <b>PMNS_DEFAULT</b> is set, in which case the value is assumed to be the pathname to the file containing the default local PMNS.</p>
<p><b>pmLoadASCIINameSpace</b> is a variant of <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) in which the <i>dupok</i> argument may be used to control the handling of multiple names in the PMNS that may be associated with a single Performance Metric Identifier (PMID). A value of 0 disallows duplicates, any other value allows duplicates and the latter is the default behaviour of <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) as of Version 3.10.3 of PCP.</p>
<p>The other difference is that when <b>pmLoadASCIINameSpace</b> is used and <i>filename</i> is <b>not</b> PM_NS_DEFAULT, the PMNS file will always be preprocessed with <b><a href="/docs/linux/man/1-pmcpp/">pmcpp</a></b>(1) as described in <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5). This allows a PMNS file that contains C-style comments, preprocessor directives or macros to be processed correctly before the PMNS is parsed.</p>
<p><b>pmLoadASCIINameSpace</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<p>Syntax and other errors in the parsing of the PMNS are reported on <i>stderr</i> with a message of the form ``Error Parsing ASCII PMNS: ...''.</p>
<p><b>PM_ERR_DUPPMNS</b></p>
<dl> 
 
<dd>It is an error to try to load more than one PMNS, or to call either <b>pmLoadASCIINameSpace</b> and/or <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) more than once.</dd>
</dl>
<p><b>PM_ERR_PMNS</b></p>
<dl> 
 
<dd>Syntax error in an ASCII format PMNS.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/root</i></dt> 
<dd>the default local PMNS, when the environment variable <b>PMNS_DEFAULT</b> is unset</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <i><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></i>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmtrimnamespace/">pmTrimNameSpace</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
