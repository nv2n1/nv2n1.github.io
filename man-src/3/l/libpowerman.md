---

title: "libpowerman(3)"
name: "libpowerman"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpowerman/"
description: "libpowerman – PowerMan Client API"
---

<p>libpowerman – PowerMan Client API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libpowerman.h&gt;
pm_err_t pm_connect (char *server, void *arg, pm_handle_t *hp,
                     int flags);
void pm_disconnect (pm_handle_t h);
pm_err_t pm_node_on (pm_handle_t h, char *node);
pm_err_t pm_node_off (pm_handle_t h, char *node);
pm_err_t pm_node_cycle (pm_handle_t h, char *node);
pm_err_t pm_node_status (pm_handle_t h, char *node,
                         pm_node_state_t sp);
pm_err_t pm_node_iterator_create (pm_handle_t h,
                                  pm_node_iterator_t *ip);
void pm_node_iterator_destroy (pm_node_iterator_t i);
char * pm_node_next (pm_node_iterator_t i);
void pm_node_iterator_reset (pm_node_iterator_t i);
char * pm_strerror (pm_err_t err, char * str, int len);
cc ... -lpowerman</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pm_connect</b>() function establishes a connection with <i>server</i>, a string containing <i>host[:port]</i> or NULL for defaults; and returns a handle in <i>hp</i>. The <i>arg</i> parameter is currently unused. The <i>flags</i> parameter should be zero or one or more logically-OR'ed flags:</p>
<dl> 
<dt><b>PM_CONN_INET6</b></dt> 
<dd>Establish connection to the powerman server using (only) IPv6 protocol. Without this flag, any available address family will be used.</dd>
</dl>
<p>The <b>pm_disconnect</b>() function tears down the server connection and frees storage associated with handle <i>h</i>.</p>
<p>The <b>pm_node_on</b>(), <b>pm_node_off</b>(), and <b>pm_node_cycle</b>() functions issue on, off, and cycle commands acting on <i>node</i> to the server on handle <i>h</i>.</p>
<p>The <b>pm_node_status</b>() function issues a status query acting on <i>node</i> to the server on handle <i>h</i>. The result is resturned in <i>sp</i> which will be one of the values:</p>
<dl> 
<dt><b>PM_ON</b></dt> 
<dd>Node is powered on.</dd> 
<dt><b>PM_OFF</b></dt> 
<dd>Node is powered off.</dd> 
<dt><b>PM_UNKNOWN</b></dt> 
<dd>Node state is unknown. Some devices may return this even when the query is successful, for example X10 devices controlled by <b>plmpower</b>.</dd>
</dl>
<p>To use the above functions you must know the name of the node you wish to control. Calling <b>pm_node_iterator_create</b>() on handle <i>h</i> returns an iterator <i>ip</i> which can be used to walk the list of valid node names. <b>pm_node_next</b>() returns the next node in the list, or NULL when the end of the list is reached. <b>pm_node_iterator_reset</b>() rewinds iterator <i>i</i> to the beginning of the list. Finally, <b>pm_node_iterator_destroy</b>() destroys an iterator and reclaims its storage.</p>
 <h2>RETURN VALUE</h2>
<p>Most functions have a return type of <i>pm_err_t</i>. <b>pm_strerror</b>() is available to convert an error code <i>err</i> to a human-readable string using storage <i>str</i> of length <i>len</i> passed in by the caller.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>PM_ESUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>PM_ERRNOVALID</b></dt> 
<dd>System call failed, see system errno.</dd> 
<dt><b>PM_ENOADDR</b></dt> 
<dd>Failed to get address info for server.</dd> 
<dt><b>PM_ECONNECT</b></dt> 
<dd>Connect failed.</dd> 
<dt><b>PM_ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>PM_EBADHAND</b></dt> 
<dd>Bad server handle.</dd> 
<dt><b>PM_EBADARG</b></dt> 
<dd>Bad argument.</dd> 
<dt><b>PM_ESERVEREOF</b></dt> 
<dd>Received unexpected EOF from server.</dd> 
<dt><b>PM_ESERVERPARSE</b></dt> 
<dd>Received unexpected response from server.</dd> 
<dt><b>PM_EUNKNOWN</b></dt> 
<dd>Server responded with ``unknown command''.</dd> 
<dt><b>PM_EPARSE</b></dt> 
<dd>Server responded with ``parse error''.</dd> 
<dt><b>PM_ETOOLONG</b></dt> 
<dd>Server responded with ``command too long''.</dd> 
<dt><b>PM_EINTERNAL</b></dt> 
<dd>Server responded with ``internal error''.</dd> 
<dt><b>PM_EHOSTLIST</b></dt> 
<dd>Server responded with ``hostlist error''.</dd> 
<dt><b>PM_EINPROGRESS</b></dt> 
<dd>Server responded with ``command in progress''.</dd> 
<dt><b>PM_ENOSUCHNODES</b></dt> 
<dd>Server responded with ``no such nodes''.</dd> 
<dt><b>PM_ECOMMAND</b></dt> 
<dd>Server responded with ``command completed with errors''.</dd> 
<dt><b>PM_EQUERY</b></dt> 
<dd>Server responded with ``query completed with errors''.</dd> 
<dt><b>PM_EUNIMPL</b></dt> 
<dd>Server responded with ``not implemented by device''.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>This example program queries the list of valid nodes and turns them all on.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;libpowerman.h&gt;

int
main(int argc, char *argv[])
{
    pm_err_t err;
    pm_node_state_t s;
    pm_handle_t h;
    pm_node_iterator_t i;
    char ebuf[64], *node;

    if ((err = pm_connect (NULL, NULL, &amp;h, 0)) != PM_ESUCCESS) {
        fprintf (stderr, &quot;pm_connect: %s\n&quot;,
                pm_strerror (err, ebuf, sizeof (ebuf)));
        exit(1);
    }

    if ((err = pm_node_iterator_create (h, &amp;i)) != PM_ESUCCESS) {
        fprintf (stderr, &quot;pm_node_iterator_create: %s\n&quot;,
                pm_strerror (err, ebuf, sizeof (ebuf)));
        exit(1);
    }
    while ((node = pm_node_next (i))) {
        if ((err = pm_node_on (h, node)) != PM_ESUCCESS) {
            fprintf (stderr, &quot;pm_node_on: %s\n&quot;,
                    pm_strerror (err, ebuf, sizeof(ebuf)));
            exit (1);
        }
    }
    pm_node_iterator_destroy (i);

    pm_disconnect (h);
    exit (0);
}</pre>
 <h2>FILES</h2>
<p>/usr/lib/aarch64-linux-gnu/libpowerman.* <br/> /usr/include/libpowerman.h</p>
 <h2>ORIGIN</h2>
<p>PowerMan was originally developed by Andrew Uselton on LLNL's Linux clusters. This software is open source and distributed under the terms of the GNU GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-powerman/">powerman</a></b>(1), <b><a href="/docs/linux/man/8-powermand/">powermand</a></b>(8), <b><a href="/docs/linux/man/8-httppower/">httppower</a></b>(8), <b><a href="/docs/linux/man/8-plmpower/">plmpower</a></b>(8), <b><a href="/docs/linux/man/8-vpcd/">vpcd</a></b>(8), <b><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a></b>(5), <b><a href="/docs/linux/man/5-powerman-dev/">powerman.dev</a></b>(5).</p>
<p><b>http://github.com/chaos/powerman</b></p>
