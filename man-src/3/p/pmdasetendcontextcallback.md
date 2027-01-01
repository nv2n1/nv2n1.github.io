---
title: "pmdaSetEndContextCallBack(3)"
name: "pmdasetendcontextcallback"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdasetendcontextcallback/"
description: "pmdaMain, pmdaGetContext, pmdaSetResultCallBack, pmdaSetCheckCallBack, pmdaSetDoneCallBack, pmdaSetEndContextCallBack – generic PDU processing for a PMDA"
---

<p><b>pmdaMain</b>, <b>pmdaGetContext</b>, <b>pmdaSetResultCallBack</b>, <b>pmdaSetCheckCallBack</b>, <b>pmdaSetDoneCallBack</b>, <b>pmdaSetEndContextCallBack</b> - generic PDU processing for a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaMain(pmdaInterface *<i>dispatch</i>); <br/> void pmdaSetCheckCallBack(pmdaInterface *<i>dispatch</i>, <br/> pmdaCheckCallBack <i>callback</i>); <br/> <br/> void pmdaSetDoneCallBack(pmdaInterface *<i>dispatch</i>, <br/> pmdaDoneCallBack <i>callback</i>); <br/> <br/> void pmdaSetResultCallBack(pmdaInterface *<i>dispatch</i>, <br/> pmdaResultCallBack <i>callback</i>); <br/> <br/> void pmdaSetEndContextCallBack(pmdaInterface *<i>dispatch</i>, <br/> pmdaEndContextCallBack <i>callback</i>); <br/> <br/> int pmdaGetContext(void);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>For Performance Metric Domain Agents (<b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)) using the binary PDU protocols to communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), the routine <b>pmdaMain</b> provides a generic implementation of the PDU-driven main loop.</p>
<p><i>dispatch</i> describes how to process each incoming PDU. It is a vector of function pointers, one per request PDU type, as used in the DSO interface for a PMDA, namely:</p>

<pre>/*
 * Interface Definitions for PMDA Methods
 */
typedef struct {
    int domain;         /* set/return performance metrics domain id here */
    struct {
        unsigned int    pmda_interface: 8; /* PMDA DSO interface version */
        unsigned int    pmapi_version : 8; /* PMAPI version */
        unsigned int    flags : 16;        /* optional feature flags */
    } comm;             /* set/return communication and version info */
    int status;         /* return initialization status here */
    union {
        struct {                              /* PMDA_INTERFACE_2 or _3 */
            pmdaExt *ext;
            int (*profile)(pmProfile *, pmdaExt *);
            int (*fetch)(int, pmID *, pmResult **, pmdaExt *);
            int (*desc)(pmID, pmDesc *, pmdaExt *);
            int (*instance)(pmInDom, int, char *, pmInResult **, pmdaExt *);
            int (*text)(int, int, char **, pmdaExt *);
            int (*store)(pmResult *, pmdaExt *);
        } two, three;
        struct {                              /* PMDA_INTERFACE_4 or _5 */
            pmdaExt *ext;
            int     (*profile)(pmProfile *, pmdaExt *);
            int     (*fetch)(int, pmID *, pmResult **, pmdaExt *);
            int     (*desc)(pmID, pmDesc *, pmdaExt *);
            int     (*instance)(pmInDom, int, char *, pmInResult **, pmdaExt *);
            int     (*text)(int, int, char **, pmdaExt *);
            int     (*store)(pmResult *, pmdaExt *);
            int     (*pmid)(char *, pmID *, pmdaExt *);
            int     (*name)(pmID, char ***, pmdaExt *);
            int     (*children)(char *, int, char ***, int **, pmdaExt *);
        } four, five;
        struct {                              /* PMDA_INTERFACE_6 */
            pmdaExt *ext;
            int     (*profile)(pmProfile *, pmdaExt *);
            int     (*fetch)(int, pmID *, pmResult **, pmdaExt *);
            int     (*desc)(pmID, pmDesc *, pmdaExt *);
            int     (*instance)(pmInDom, int, char *, pmInResult **, pmdaExt *);
            int     (*text)(int, int, char **, pmdaExt *);
            int     (*store)(pmResult *, pmdaExt *);
            int     (*pmid)(char *, pmID *, pmdaExt *);
            int     (*name)(pmID, char ***, pmdaExt *);
            int     (*children)(char *, int, char ***, int **, pmdaExt *);
            int     (*attribute)(int, int, const char *, int, pmdaExt *);
        } six;
    } version;
} pmdaInterface;</pre>
<p>This structure has been extended to incorporate the multiple interface versions that have evolved over time. For <b>pmdaMain,</b> <i>dispatch-&gt;domain</i> and <i>dispatch-&gt;status</i> are ignored. The <i>comm.pmda_interface</i> field is used to determine the interface used by the PMDA. Setting this field to <b>PMDA_INTERFACE_2</b> or <b>PMDA_INTERFACE_3</b> will force <b>pmdaMain</b> to use the callbacks in the <i>version.two</i> or <i>version.three</i> structure. A setting of <b>PMDA_INTERFACE_4</b> or <b>PMDA_INTERFACE_5</b> will force <b>pmdaMain</b> to use the callbacks in the <i>version.four</i> or <i>version.five</i> structure, and similarly a <b>PMDA_INTERFACE_6</b> setting forces <b>pmdaMain</b> to use the callbacks in the <i>version.six</i> structure. Any other value will result in an error and termination of <b>pmdaMain</b>.</p>
<p>Note that the use of <b>dispatch</b> as the interface between the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and the methods of the PMDA allows each PMDA to be implemented as though it were a DSO, with <b>pmdaMain</b> providing a convenient wrapper that may be used to convert from the DSO interface to the binary PDU (daemon PMDA) interface.</p>
<p><b>pmdaMain</b> executes as a continuous loop, returning only when an end of file is encountered on the PDU input file descriptor.</p> <h2>CALLBACKS</h2>
<p>In addition to the individual PDU processing callbacks - <b><a href="/docs/linux/man/3-pmdaprofile/">pmdaProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdafetch/">pmdaFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmdadesc/">pmdaDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmdainstance/">pmdaInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), <b><a href="/docs/linux/man/3-pmdastore/">pmdaStore</a></b>(3), <b><a href="/docs/linux/man/3-pmdapmid/">pmdaPMID</a></b>(3), <b><a href="/docs/linux/man/3-pmdaname/">pmdaName</a></b>(3), <b><a href="/docs/linux/man/3-pmdachildren/">pmdaChildren</a></b>(3), and <b><a href="/docs/linux/man/3-pmdaattribute/">pmdaAttribute</a></b>(3) there are other callbacks that can affect or inform all PDU processing within a PMDA, namely <i>check</i>, <i>done</i> and <i>end</i>. These callbacks should be set with <b>pmdaSetCheckCallBack</b>, <b>pmdaSetDoneCallBack</b> and <b>pmdaSetEndContextCallBack</b>.</p>
<p>If not null, <i>check</i> is called after each PDU is received (but before it was processed), and <i>done</i> is called after each PDU is sent. If <i>check</i> returns a value less than zero (typically PM_ERR_AGAIN), the PDU processing is skipped and in most cases the function value is returned as an error PDU to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) - this may be used for PMDAs that require some sort of deferred connection or reconnect protocols for the underlying sources of performance metrics, e.g. a DBMS. The error indication from <i>check</i> is not passed back to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) in the cases where no acknowledgment is expected, e.g. for a PDU_PROFILE.</p>
<p>The <i>end</i> callback allows a PMDA to keep track of state for individual clients that are requesting it to perform actions (PDU processing). Using <b>pmdaGetContext</b> a PMDA can determine, at any point, an integer identifier that uniquely identifies the client tools at the remote end of PMCD (for local context modes, this identifier is always zero). This becomes very important for handling event metrics, where each event must be propagated once only to each interested client. It also underlies the mechanism whereby connection information is passed to the PMDA, such as the the credentials (user and group identifiers) for the client tool.</p>
<p>One final callback mechanism is provided for handling the <b>pmResult</b> built for a PDU_RESULT in response to a PDU_FETCH request. By default, <b>pmdaMain</b> will free the <b>pmResult</b> once the result has been sent to the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1). For some PMDAs this is inappropriate, e.g. the <b>pmResult</b> is statically allocated, or contains a hybrid of pinned PDU buffer information and dynamically allocated information. <b>pmdaSetResultCallBack</b> may be used to define an alternative <b>callback</b> from <b>pmdaMain</b>.</p> <h2>DIAGNOSTICS</h2>
<p>These messages may be appended to the PMDA's log file:</p>
<dl> 
<dt><b>PMDA interface version </b><i>interface</i><b> not supported</b></dt> 
<dd>The <i>interface</i> version is not supported by <b>pmdaMain</b>.</dd> 
<dt><b>Unrecognized pdu type</b></dt> 
<dd>The PMDA received a PDU from <b>pmcd</b> that it does not recognize. This may indicate that the <b>pmcd</b> process is using a more advanced interface than <b>pmdaMain</b>.</dd>
</dl>
<p>If the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) debugging control options have the ``libpmda'' option set then each PDU that is received is reported in the PMDA's log file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdaprofile/">pmdaProfile</a></b>(3), <b><a href="/docs/linux/man/3-pmdafetch/">pmdaFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmdadesc/">pmdaDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmdainstance/">pmdaInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3), <b><a href="/docs/linux/man/3-pmdastore/">pmdaStore</a></b>(3), <b><a href="/docs/linux/man/3-pmdapmid/">pmdaPMID</a></b>(3), <b><a href="/docs/linux/man/3-pmdaname/">pmdaName</a></b>(3), <b><a href="/docs/linux/man/3-pmdachildren/">pmdaChildren</a></b>(3), and <b><a href="/docs/linux/man/3-pmdaattribute/">pmdaAttribute</a></b>(3).</p>
