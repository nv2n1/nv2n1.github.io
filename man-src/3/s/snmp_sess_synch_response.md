---
title: "snmp_sess_synch_response(3)"
name: "snmp_sess_synch_response"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp_sess_synch_response/"
description: "snmp_sess_synch_response – session functions"
---

<p>snmp_sess_init, snmp_sess_open, snmp_sess_session, snmp_sess_send, snmp_sess_async_send, snmp_sess_select_info, snmp_sess_read, snmp_sess_timeout, snmp_sess_synch_response, snmp_sess_close, snmp_sess_error - session functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net-snmp/session_api.h&gt;
void snmp_sess_init(struct snmp_session *session);
void *snmp_sess_open(struct snmp_session *session);
struct snmp_session *snmp_sess_session(void *handle);
int snmp_sess_send(void *handle, struct snmp_pdu *pdu);
int snmp_sess_async_send(void *handle,
struct snmp_pdu *pdu,
snmp_callback callback,
void *callbackData);
int snmp_sess_select_info(void *handle,
int *numfds, fd_set *fdset,
struct timeval *timeout,
int *block);
int snmp_sess_read(void *handle, fd_set *fdset);
void snmp_sess_timeout(void *handle);</code></pre><p>int snmp_sess_synch_response ( void *handle,</p><pre><code>netsnmp_pdu *pdu,
netsnmp_pdu **response);
int snmp_sess_close(void *handle);
void snmp_sess_error(void *handle, int *pcliberr,
int *psnmperr, char **pperrstring);</code></pre><h2>DESCRIPTION</h2>
<p>These functions define a subset of the API that can be used to manage single SNMP sessions in a multi-threaded application. Except for <b>snmp_sess_session()</b>, these functions are single session versions of the traditional SNMP library API.</p>
<p>Note that these functions use an opaque pointer (<i>handle</i> in the above prototypes) to identify a single session in lieu of a <i>session</i> pointer (as in the traditional API).</p>
<p><b>snmp_sess_init()</b> prepares a struct snmp_session that sources transport characteristics and common information that will be used for a set of SNMP transactions. After this structure is passed to <b>snmp_sess_open()</b> to create an SNMP session, the structure is no longer used. Instead the opaque pointer returned by <b>snmp_sess_open()</b> is used to refer to that session henceforth.</p>
<p>SNMP sessions that are created with <b>snmp_sess_open()</b> are not affected by, and SHOULD NOT BE USED WITH, <b>snmp_select_info()</b>, <b>snmp_read()</b>, <b>snmp_timeout()</b> nor <b>snmp_close()</b>. Rather the equivalent single session functions described here should be used.</p>
<p><b>snmp_sess_init()</b> and <b>snmp_sess_open()</b> each take as input a pointer to a struct snmp_session object. This structure contains information for a set of transactions that will share similar transport characteristics. <b>snmp_sess_session()</b> takes the opaque session handle and returns a pointer to its associated struct snmp_session.</p>
<p><b>snmp_sess_send()</b> and <b>snmp_sess_async_send()</b> each take a <i>pdu</i> parameter, which points to a struct snmp_pdu object containing information that describes a transaction that will be performed over an open session.</p>
<p>Consult snmp_api.h for the definitions of these structures.</p>
<p>With the <i>snmp_sess_async_send()</i> call, <i>snmp_sess_read</i> will invoke the specified callback when the response is received.</p>
<p><b>snmp_sess_select_info()</b>, <b>snmp_sess_read()</b> and <b>snmp_sess_timeout()</b> provide an interface for the use of the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) system call so that SNMP transactions for a single session can occur asynchronously.</p>
<p><b>snmp_sess_select_info()</b> is passed the information that would have been passed to <b><a href="/docs/linux/man/2-select/">select</a></b>(2) in the absence of SNMP. For example, this might include file descriptors associated with the main loop of a graphical application. This information is modified so that SNMP will get the service it requires from the call to <b><a href="/docs/linux/man/2-select/">select</a></b>(2). In this case, <i>numfds</i>, <i>fdset</i> and <i>timeout</i> correspond to the <i>nfds</i>, <i>readfds</i> and <i>timeout</i> arguments to <b><a href="/docs/linux/man/2-select/">select</a></b>(2) respectively. The only exception is that timeout must ALWAYS point to an allocated (but perhaps uninitialized) <i>struct timeval</i> (it cannot be NULL as for <b><a href="/docs/linux/man/2-select/">select</a></b>(2)). If <i>timeout</i> would have been passed as NULL, <i>block</i> is instead set to true, and <i>timeout</i> is treated as undefined. This same rule applies upon return from <b>snmp_select_info()</b>.</p>
<p>After calling <b>snmp_sess_select_info() ,</b> <b><a href="/docs/linux/man/2-select/">select</a></b>(2) should be called with the returned data. When it returns, <b>snmp_sess_read()</b> should then be called with the <i>fd_set</i> returned from <b><a href="/docs/linux/man/2-select/">select</a></b>(2). This will read any input from this session's SNMP socket. If <b><a href="/docs/linux/man/2-select/">select</a></b>(2) times out (that is, it returns zero), <b>snmp_sess_timeout()</b> should be called to see if a timeout has occurred on the SNMP session.</p>
<p><i>snmp_sess_synch_response</i> is a convenience routine that will send the request, wait for the response and process it before returning. See the descriptions of <i>snmp_sess_send , snmp_sess_read</i> etc for details.</p> <h2>DIAGNOSTICS</h2>
<p>Error return status from <b>snmp_sess_open()</b> is indicated by return of a NULL pointer. Error return status from <b>snmp_sess_close()</b> and <b>snmp_sess_send()</b> is indicated by a return value of 0. A successful status will return 1.</p>
<p>Further information can be obtained by using <b>snmp_sess_error()</b> to see what type of error has occurred. This function returns the SNMP <i>snmp_errno</i> variable, the value of the system <i>errno</i> variable, and a string interpretation of both variables. The string must be freed after use by the caller.</p>
<p>For errors returned by <b>snmp_sess_open()</b>, use the corresponding function <b>snmp_error()</b> instead of <b>snmp_sess_error()</b>.</p>
<p>Consult snmp_api.h for the complete set of SNMP library error values. The SNMP library error value <i>snmperr</i> can be one of the following values:</p> <dl> 
<dt>SNMPERR_GENERR</dt> 
<dd>A generic error occurred.</dd> 
<dt>SNMPERR_BAD_LOCPORT</dt> 
<dd>The local port was bad because it had already been allocated or permission was denied.</dd> 
<dt>SNMPERR_BAD_ADDRESS</dt> 
<dd>The host name or address given was not useable.</dd> 
<dt>SNMPERR_BAD_SESSION</dt> 
<dd>The specified session was not open.</dd> 
<dt>SNMPERR_TOO_LONG</dt> 
 
<dt>SNMPERR_NO_SOCKET</dt> 
 
<dt>SNMPERR_V2_IN_V1</dt> 
 
<dt>SNMPERR_V1_IN_V2</dt> 
 
<dt>SNMPERR_BAD_REPEATERS</dt> 
 
<dt>SNMPERR_BAD_REPETITIONS</dt> 
 
<dt>SNMPERR_BAD_ASN1_BUILD</dt> 
 
<dt>SNMPERR_BAD_SENDTO</dt> 
 
<dt>SNMPERR_BAD_RCVFROM</dt> 
 
<dt>SNMPERR_BAD_PARSE</dt> 
 
<dt>SNMPERR_BAD_VERSION</dt> 
 
<dt>SNMPERR_BAD_COMMUNITY</dt> 
 
<dt>SNMPERR_NOAUTH_DESPRIV</dt> 
 
<dt>SNMPERR_ABORT</dt> 
 
<dt>SNMPERR_UNKNOWN_PDU</dt> 
 
<dt>SNMPERR_TIMEOUT</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/3-netsnmp_session_api/">netsnmp_session_api</a>(3), <a href="/docs/linux/man/3-netsnmp_pdu_api/">netsnmp_pdu_api</a>(3), <a href="/docs/linux/man/3-netsnmp_varbind_api/">netsnmp_varbind_api</a>(3), <a href="/docs/linux/man/3-netsnmp_mib_api/">netsnmp_mib_api</a>(3), snmp_api.h</p>
