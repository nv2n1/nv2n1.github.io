---
title: "pmdatext(3)"
name: "pmdatext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdatext/"
description: "pmdaText – extract metric help text for a PMDA"
---

<p><b>pmdaText</b> - extract metric help text for a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaText(int <i>ident</i>, <br/> int <i>type</i>, char **<i>buffer</i>, pmdaExt *<i>pmda</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaText</b> uses the standard <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) data structures to return the help text for metric <i>ident</i> in <i>buffer</i>. The help text must be located in help text files created with <b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1), and the associated files are automatically opened by <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3).</p>
<p>The path to the (basename of the) help text files can be set in the calls to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) and overridden by the <b>-h</b> command line option in <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3).</p>
<p>The encoding of <i>ident</i> follows the internal scheme used below the routines <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3), namely <i>ident</i> encodes either a metric identifier or an instance domain identifier, according to the value of <i>type</i>.</p>
<p>The <i>type</i> argument is a bit mask that encodes the interpretation of <i>ident</i> and the requested form of help text, as follows: either <b>PM_TEXT_PMID</b> if <i>ident</i> is a metric identifier, or <b>PM_TEXT_INDOM</b> if <i>ident</i> is an instance domain identifier, plus either <b>PM_TEXT_ONELINE</b> for the one line help text or <b>PM_TEXT_HELP</b> for the full help text.</p>
<p>The <i>buffer</i> is managed internally (usually it is cached), and it should <b>not</b> be released or freed by the caller of <b>pmdaText</b>.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>If the requested help text could not be obtained, <b>pmdaText</b> will return <b>PM_ERR_TEXT</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3).</p>
