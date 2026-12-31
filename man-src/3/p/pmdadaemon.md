---
title: "pmdadaemon(3)"
name: "pmdadaemon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdadaemon/"
description: "pmdaDaemon – initialize the PMDA to run as a daemon"
---

<p><b>pmdaDaemon</b> - initialize the PMDA to run as a daemon</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaDaemon(pmdaInterface *<i>dispatch</i>, <br/> int <i>interface</i>, const char *<i>name</i>, int <i>domain</i>, const char *<i>logfile</i>, const char *<i>helptext</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaDaemon</b> initializes the <b>pmdaInterface</b> structure to use the <i>interface</i> extensions assuming the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) is to be run as a daemon. The <b>pmdaInterface</b> structure is initialized with:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the agent.</dd> 
<dt><i>domain</i></dt> 
<dd>The default domain number of the agent which uniquely identifies this PMDA from other running PMDAs. This may be subsequently changed by a command line option <b>-d</b> (see <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3)).</dd> 
<dt><i>logfile</i></dt> 
<dd>The default path to the log file. This may be replaced by the <b>-l</b> command line option if using <b>pmdaGetOpt</b>. <i>logfile</i> will be copied with <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), so the storage associated with <i>logfile</i> may be released after the call to <b>pmdaDaemon</b>.</dd> 
<dt><i>helptext</i></dt> 
<dd>The default path to the help text (see <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3). This may be replaced by the <b>-h</b> command line option if using <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3). If no help text is installed, or you are not using <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), then this should be set to NULL, otherwise <i>helptext</i> will be copied with <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), so the storage associated with <i>helptext</i> may be released after the call to <b>pmdaDaemon</b>.</dd>
</dl>
<p>The callbacks are initialized to <b><a href="/docs/linux/man/3-pmdaprofile/">pmdaProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdafetch/">pmdaFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmdadesc/">pmdaDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), <b><a href="/docs/linux/man/3-pmdainstance/">pmdaInstance</a></b>(3) and <b><a href="/docs/linux/man/3-pmdastore/">pmdaStore</a></b>(3).</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later.</p>
<p>Once <b>pmdaDaemon</b> has been called, it is expected that the <b>pmdaInterface</b> structure pointed to by <i>dispatch</i> will remain accessible to the routines in <i>libpcp_pmda</i> (not reclaimed off the stack, not freed or otherwise released, etc.). If the caller needs to move or relocate the <b>pmdaInterface</b> structure for any reason, then after the move <b><a href="/docs/linux/man/3-pmdainterfacemoved/">pmdaInterfaceMoved</a></b>(3) must be called to re-establish the internal integrity of the <i>pmdaInterface</i> structure at the new location before any other routine in <i>libpcp_pmda</i> is called.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>Unable to allocate memory for pmdaExt structure</b></dt> 
<dd>In addition, the <i>dispatch-&gt;status</i> field is set to a value less than zero.</dd> 
<dt><b>PMDA interface version </b><i>interface</i><b> not supported</b></dt> 
<dd>The <i>interface</i> version is not supported by <b>pmdaDaemon</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3), <b><a href="/docs/linux/man/3-pmdainterfacemoved/">pmdaInterfaceMoved</a></b>(3) and <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3).</p>
