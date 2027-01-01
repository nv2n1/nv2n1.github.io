---
title: "pmdaEventNewClient(3)"
name: "pmdaeventnewclient"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaeventnewclient/"
description: "pmdaEventNewClient, pmdaEventEndClient, pmdaEventClients – client context tracking interfaces for event queues"
---

<p><b>pmdaEventNewClient</b>, <b>pmdaEventEndClient</b>, <b>pmdaEventClients</b> - client context tracking interfaces for event queues</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaEventNewClient(int <i>context</i>); <br/> int pmdaEventEndClient(int <i>context</i>); <br/> int pmdaEventClients(pmAtomValue *<i>avp</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>A Performance Metrics Domain Agent (PMDA) that exports event records needs to track which clients are connected to it, in order that it can track which events have been sent to which clients so far. Only once an event has been sent to all monitoring tools that registered an interest can the event be discarded and any memory reclaimed.</p>
<p>The <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) library provides callback routines for PMDA developers to provide custom handling of client connections and disconnections. If the PMDA is making use of the event queuing mechanism provided by <b>pmdaEventNewQueue</b>(3) and friends, client connections and disconnections must be tracked via calls to <b>pmdaEventNewClient</b> and <b>pmdaEventEndClient</b> respectively. This allows the library to keep track of when events can be discarded from a queue, for example, for the <i>context</i> specified. This parameter is passed into the e_endCallBack function directly, and for other callback functions is available via the e_context field of the pmdaExt structure. Additionally, it can be queried at any time using <b><a href="/docs/linux/man/3-pmdagetcontext/">pmdaGetContext</a></b>(3).</p>
<p>Sometimes it is useful for the PMDA to export a metric indicating the current count of attached clients - this is available using the <b>pmdaEventClients</b> routine, which will fill in the <i>avp</i> pmAtomValue structure on behalf of a PMDA fetch callback routine.</p> <h2>SEE ALSO</h2>
<p><b>pmdaEventNewArray</b>(3), <b>pmdaEventNewQueue</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) and <b><a href="/docs/linux/man/3-pmeventflagsstr/">pmEventFlagsStr</a></b>(3).</p>
