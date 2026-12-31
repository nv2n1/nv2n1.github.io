---

title: "ares_gethostbyname(3)"
name: "ares_gethostbyname"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_gethostbyname/"
description: "ares_gethostbyname – Initiate a host query by name"
---

<p>ares_gethostbyname – Initiate a host query by name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_host_callback)(void *arg, int status,
                                   int timeouts,
                                   struct hostent *hostent)
void ares_gethostbyname(ares_channel_t *channel, const char *name,
                        int family, ares_host_callback callback,
                        void *arg)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_gethostbyname</b> function initiates a host query by name on the name service channel identified by <i>channel</i>. The parameter <i>name</i> gives the hostname as a NUL-terminated C string, and <i>family</i> gives the desired type of address for the resulting host entry. When the query is complete or has failed, the ares library will invoke <i>callback</i>. Completion or failure of the query may happen immediately, or may happen during a later call to <i><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</i>, <i><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a>(3)</i> or <i><a href="/docs/linux/man/3-ares_cancel/">ares_cancel</a>(3)</i>.</p>
<p>The callback argument <i>arg</i> is copied from the <b>ares_gethostbyname</b> argument <i>arg</i>. The callback argument <i>status</i> indicates whether the query succeeded and, if not, how it failed. It may have any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The host lookup completed successfully.</dd> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>The ares library does not know how to find addresses of type <i>family</i>.</dd> 
<dt><b>ARES_EBADNAME</b></dt> 
<dd>The hostname <b>name</b> is composed entirely of numbers and periods, but is not a valid representation of an Internet address.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>There was no data returned to extract a result from.</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The name <i>name</i> was not found.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd> 
<dt><b>ARES_ECANCELLED</b></dt> 
<dd>The query was cancelled.</dd> 
<dt><b>ARES_EDESTRUCTION</b></dt> 
<dd>The name service channel <i>channel</i> is being destroyed; the query will not be completed.</dd>
</dl>
<p>The callback argument <i>timeouts</i> reports how many times a query timed out during the execution of the given request.</p>
<p>On successful completion of the query, the callback argument <i>hostent</i> points to a <b>struct hostent</b> containing the name of the host returned by the query. The callback need not and should not attempt to free the memory pointed to by <i>hostent</i>; the ares library will free it when the callback returns. The callback <b>must not</b> modify the <b>struct hostent</b> or retain a reference to it after returning; it is owned by c-ares and is only valid for the duration of the callback. The parameter is intentionally not declared <b>const</b> solely to preserve API/ABI compatibility with existing applications. If the query did not complete successfully, <i>hostent</i> will be <b>NULL</b>.</p>
<p>When the associated callback is called, it is called with a channel lock so care must be taken to ensure any processing is minimal to prevent DNS channel stalls.</p>
<p>The callback may be triggered from a different thread than the one which called <i><a href="/docs/linux/man/3-ares_gethostbyname/">ares_gethostbyname</a>(3)</i>.</p>
<p>For integrators running their own event loops and not using <b>ARES_OPT_EVENT_THREAD</b>, care needs to be taken to ensure any file descriptor lists are updated immediately within the eventloop when notified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_process/">ares_process</a></b>(3), <b><a href="/docs/linux/man/3-ares_gethostbyaddr/">ares_gethostbyaddr</a></b>(3)</p>
