---
title: "pmdadso(3)"
name: "pmdadso"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdadso/"
description: "pmdaDSO – initialize the PMDA to run as a DSO"
---

<p><b>pmdaDSO</b> - initialize the PMDA to run as a DSO</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaDSO(pmdaInterface *<i>dispatch</i>, <br/> int <i>interface</i>, char *<i>name</i>, char *<i>helptext</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaDSO</b> initializes the <b>pmdaInterface</b> structure to use the <i>interface</i> extensions, assuming the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) is to be run as a DSO. The <b>pmdaInterface</b> structure is initialized with:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the agent.</dd> 
<dt><i>helptext</i></dt> 
<dd>The default path to the help text (see <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3)). If no help text is installed, or you are not using <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), then this should be set to NULL, otherwise <i>helptext</i> will be copied, so the storage associated with <i>helptext</i> may be released after the call to <b>pmdaDSO</b>.</dd>
</dl>
<p>The callbacks are initialized to <b><a href="/docs/linux/man/3-pmdaprofile/">pmdaProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdafetch/">pmdaFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmdadesc/">pmdaDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), <b><a href="/docs/linux/man/3-pmdainstance/">pmdaInstance</a></b>(3) and <b><a href="/docs/linux/man/3-pmdastore/">pmdaStore</a></b>(3).</p>
<p>The <i>interface</i> structure also contains the <i>domain</i> of the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), which is defined in the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) configuration file. The <i>domain</i> is used to initialize the metric and instance descriptors (see <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3)).</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later.</p>
<p>Once <b>pmdaDSO</b> has been called, it is expected that the <b>pmdaInterface</b> structure pointed to by <i>dispatch</i> will remain accessible to the routines in <i>libpcp_pmda</i> (not reclaimed off the stack, not freed or otherwise released, etc.). If the caller needs to move or relocate the <b>pmdaInterface</b> structure for any reason, then after the move <b><a href="/docs/linux/man/3-pmdainterfacemoved/">pmdaInterfaceMoved</a></b>(3) must be called to re-establish the internal integrity of the <i>pmdaInterface</i> structure at the new location before any other routine in <i>libpcp_pmda</i> is called.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>Incompatible version of pmcd detected</b></dt> 
<dd>When <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) creates the <b>pmdaInterface</b> structure, the <i>dispatch.comm.version</i> field is set to the highest protocol that <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) understands. This message indicates that the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process does not understand the protocol used by <b>pmdaDSO</b>.</dd> 
<dt><b>Unable to allocate memory for pmdaExt structure</b></dt> 
<dd>In addition, <i>dispatch-&gt;status</i> is set to a value less than zero.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3), <b><a href="/docs/linux/man/3-pmdainterfacemoved/">pmdaInterfaceMoved</a></b>(3) and <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3).</p>
