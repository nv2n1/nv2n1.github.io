---
title: "ares_query_dnsrec(3)"
name: "ares_query_dnsrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_query_dnsrec/"
description: "ares_query – Initiate a single-question DNS query"
---

<p>ares_query – Initiate a single-question DNS query</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_callback_dnsrec)(void *arg, ares_status_t status,
                                     size_t timeouts,
                                     const ares_dns_record_t *dnsrec);
ares_status_t ares_query_dnsrec(ares_channel_t      *channel,
                                const char          *name,
                                ares_dns_class_t     dnsclass,
                                ares_dns_rec_type_t  type,
                                ares_callback_dnsrec callback,
                                void                *arg,
                                unsigned short      *qid);
typedef void (*ares_callback)(void *arg, int status,
                              int timeouts, unsigned char *abuf,
                              int alen);
void ares_query(ares_channel_t *channel, const char *name,
                int dnsclass, int type,
                ares_callback callback, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_query_dnsrec(3)</b> and <b><a href="/docs/linux/man/3-ares_query/">ares_query</a>(3)</b> functions initiate a single-question DNS query on the name service channel identified by <i>channel</i>. The parameter <i>name</i> gives the query name as a NUL-terminated C string of period-separated labels optionally ending with a period; periods and backslashes within a label must be escaped with a backslash. The parameters <i>dnsclass</i> and <i>type</i> give the class and type of the query.</p>
<p><b>ares_query_dnsrec(3)</b> uses the ares <b>ares_dns_class_t</b> and <b>ares_dns_rec_type_t</b> defined types. However, <b><a href="/docs/linux/man/3-ares_query/">ares_query</a>(3)</b> uses the values defined in <b>&lt;arpa/nameser.h&gt;</b>.</p>
<p>When the query is complete or has failed, the ares library will invoke <i>callback</i>. Completion or failure of the query may happen immediately (even before the return of the function call), or may happen during a later call to <b><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</b> or <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</b>.</p>
<p>If this is called from a thread other than which the main program event loop is running, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop. When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback argument <i>arg</i> is copied from the <b>ares_query_dnsrec(3)</b> or <b><a href="/docs/linux/man/3-ares_query/">ares_query</a>(3)</b> argument <i>arg</i>. The callback argument <i>status</i> indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The query completed successfully.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The query completed but contains no answers.</dd> 
<dt><b>ARES_EFORMERR</b></dt> 
<dd>The query completed but the server claims that the query was malformatted.</dd> 
<dt><b>ARES_ESERVFAIL</b></dt> 
<dd>The query completed but the server claims to have experienced a failure. (This code can only occur if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b>ares_send_dnsrec(3)</b> level.)</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The query completed but the queried-for domain name was not found.</dd> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>The query completed but the server does not implement the operation requested by the query. (This code can only occur if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b>ares_send_dnsrec(3)</b> level.)</dd> 
<dt><b>ARES_EREFUSED</b></dt> 
<dd>The query completed but the server refused the query. (This code can only occur if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b>ares_send_dnsrec(3)</b> level.)</dd> 
<dt><b>ARES_EBADNAME</b></dt> 
<dd>The query name <i>name</i> could not be encoded as a domain name, either because it contained a zero-length label or because it contained a label of more than 63 characters.</dd> 
<dt><b>ARES_ETIMEOUT</b></dt> 
<dd>No name servers responded within the timeout period.</dd> 
<dt><b>ARES_ECONNREFUSED</b></dt> 
<dd>No name servers could be contacted.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd> 
<dt><b>ARES_ENOSERVER</b></dt> 
<dd>The query will not be completed because no DNS servers were configured on the channel.</dd>
</dl>
<p>The callback argument <i>timeouts</i> reports how many times a query timed out during the execution of the given request.</p>
<p>If the query completed (even if there was something wrong with it, as indicated by some of the above error codes), the callback argument <i>dnsrec</i> or <i>abuf</i> will be non-NULL, otherwise they will be NULL.</p>
<p>The <i>abuf</i> buffer is owned by the c-ares library and is only valid for the duration of the callback. The callback <b>must not</b> modify or free it, and must not retain a reference to it after returning; treat it as read-only. The parameter is intentionally not declared <b>const</b> solely to preserve API/ABI compatibility with existing applications.</p>
 <h2>AVAILABILITY</h2>
<p><b>ares_query_dnsrec(3)</b> was introduced in c-ares 1.28.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3), <b>ares_dns_record</b>(3)</p>
