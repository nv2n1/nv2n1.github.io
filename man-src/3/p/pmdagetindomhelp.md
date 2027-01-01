---
title: "pmdaGetInDomHelp(3)"
name: "pmdagetindomhelp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdagetindomhelp/"
description: "pmdaOpenHelp, pmdaGetHelp, pmdaGetInDomHelp, pmdaCloseHelp – help text support for a PMDA"
---

<p><b>pmdaOpenHelp</b>, <b>pmdaGetHelp</b>, <b>pmdaGetInDomHelp</b>, <b>pmdaCloseHelp</b> - help text support for a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaOpenHelp(const char *<i>fname</i>); <br/> char *pmdaGetHelp(int <i>handle</i>, pmID <i>pmid</i>, int <i>type</i>); <br/> char *pmdaGetInDomHelp(int <i>handle</i>, pmInDom <i>indom</i>, int <i>type</i>); <br/> void pmdaCloseHelp(int <i>handle</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), this group of routines is used to implement the processing of a PMDA's metric help information.</p>
<p>These routines are really intended for internal use, and should not need to be called directly from any PMDA code.</p>
<p>Briefly, the base name of the help text file (as created by <b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1)) is passed in via a <b>-h</b> command line option for a daemon PMDA or as an argument to <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3). Then <b>pmdaOpenHelp</b> is called from <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3) and returns a <i>handle</i> that is used in subsequent calls to identify a particular help text collection (each PMDA typically has only one such collection).</p>
<p>Requests for help text are passed to <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3) which calls <b>pmdaGetHelp</b> or <b>pmdaGetInDomHelp</b> as required.</p>
<p>Other than error cases in <b>pmdaOpenHelp</b>, <b>pmdaCloseHelp</b> is not called.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaOpenHelp</b> returns a negative value for failure, suitable for decoding with <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3). <b>pmdaGetHelp</b> and <b>pmdaGetInDomHelp</b> return NULL if the corresponding help text does not exist.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3), <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3) and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
