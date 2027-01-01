---
title: "ares_search_dnsrec(3)"
name: "ares_search_dnsrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_search_dnsrec/"
description: "ares_search – Initiate a DNS query with domain search"
---

<p>ares_search – Initiate a DNS query with domain search</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_callback_dnsrec)(void *arg,
                                     ares_status_t status,
                                     size_t timeouts,
                                     const ares_dns_record_t *dnsrec);
void ares_search_dnsrec(ares_channel_t *channel,
                        const ares_dns_record_t *dnsrec,
                        ares_callback_dnsrec callback, void *arg);
typedef void (*ares_callback)(void *arg, int status,
                              int timeouts, unsigned char *abuf,
                              int alen);
void ares_search(ares_channel_t *channel, const char *name,
                 int dnsclass, int type,
                 ares_callback callback, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_search</b> function initiates a series of single-question DNS queries on the name service channel identified by <i>channel</i>, using the channel's search domains as well as a host alias file given by the HOSTALIAS environment variable. The parameter <i>name</i> gives the alias name or the base of the query name as a NUL-terminated C string of period-separated labels; if it ends with a period, the channel's search domains will not be used. Periods and backslashes within a label must be escaped with a backslash. The parameters <i>dnsclass</i> and <i>type</i> give the class and type of the query using the values defined in <b>&lt;arpa/nameser.h&gt;</b>. When the query sequence is complete or has failed, the ares library will invoke <i>callback</i>. Completion or failure of the query sequence may happen immediately, or may happen during a later call to <b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3) or <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3).</p>
<p>If this is called from a thread other than which the main program event loop is running, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop. When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback argument <i>arg</i> is copied from the <b>ares_search</b> argument <i>arg</i>. The callback argument <i>status</i> indicates whether the query sequence ended with a successful query and, if not, how the query sequence failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>A query completed successfully.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>No query completed successfully; when the query was tried without a search domain appended, a response was returned with no answers.</dd> 
<dt><b>ARES_EFORMERR</b></dt> 
<dd>A query completed but the server claimed that the query was malformatted.</dd> 
<dt><b>ARES_ESERVFAIL</b></dt> 
<dd>No query completed successfully; when the query was tried without a search domain appended, the server claimed to have experienced a failure. (This code can only occur if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b><a href="/docs/linux/man/3-ares_send/">ares_send</a></b>(3) level.)</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>No query completed successfully; when the query was tried without a search domain appended, the server reported that the queried-for domain name was not found.</dd> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>A query completed but the server does not implement the operation requested by the query. (This code can only occur if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b><a href="/docs/linux/man/3-ares_send/">ares_send</a></b>(3) level.)</dd> 
<dt><b>ARES_EREFUSED</b></dt> 
<dd>A query completed but the server refused the query. (This code can only occur returned if the <b>ARES_FLAG_NOCHECKRESP</b> flag was specified at channel initialization time; otherwise, such responses are ignored at the <b><a href="/docs/linux/man/3-ares_send/">ares_send</a></b>(3) level.)</dd> 
<dt><b>ARES_TIMEOUT</b></dt> 
<dd>No name servers responded to a query within the timeout period.</dd> 
<dt><b>ARES_ECONNREFUSED</b></dt> 
<dd>No name servers could be contacted.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd> 
<dt><b>ARES_ENOSERVER</b></dt> 
<dd>No query completed successfully; no DNS servers were configured on the channel.</dd>
</dl>
<p>The callback argument <i>timeouts</i> reports how many times a query timed out during the execution of the given request.</p>
<p>If a query completed successfully, the callback argument <i>abuf</i> points to a result buffer of length <i>alen</i>. If the query did not complete successfully, <i>abuf</i> will usually be NULL and <i>alen</i> will usually be 0, but in some cases an unsuccessful query result may be placed in <i>abuf</i>. The <i>abuf</i> buffer is owned by the c-ares library and is only valid for the duration of the callback. The callback <b>must not</b> modify or free it, and must not retain a reference to it after returning; treat it as read-only. The parameter is intentionally not declared <b>const</b> solely to preserve API/ABI compatibility with existing applications.</p>
<p>The <i>ares_search_dnsrec(3)</i> function behaves identically to <i><a href="/docs/linux/man/3-ares_search/">ares_search</a>(3)</i>, but takes an initialized and filled DNS record object to use for queries as the second argument <i>dnsrec</i> instead of a name, class and type. This object is used as the base for the queries and must itself represent a valid query for a single name. Note that the search domains will only be appended to the name in the question section; RRs on the DNS record object will not be affected. Moreover, the <i>callback</i> argument is of type <i>ares_callback_dnsrec</i>. This callback behaves identically to <i>ares_callback</i>, but is invoked with a parsed DNS record object <i>dnsrec</i> rather than a raw buffer with length. Note that this object is read-only.</p>
<p>The <i>ares_search_dnsrec(3)</i> function returns an <i>ares_status_t</i> response code. This may be useful to know that the query was enqueued properly. The response code does not reflect the result of the query, just the result of the enqueuing of the query.</p>
 <h2>AVAILABILITY</h2>
<p><b>ares_search_dnsrec(3)</b> was introduced in c-ares 1.28.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3), <b>ares_dns_record</b>(3)</p>
