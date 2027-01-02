---
title: "lxi_discover(3)"
name: "lxi_discover"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_discover/"
description: "lxi_discover – search for LXI devices on network"
---

<p>lxi_discover – search for LXI devices on network</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_discover(lxi_info_t *info, int timeout, lxi_discover_t type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_discover()</b> function searches for LXI devices or services on the local network using VXI-11 or mDNS/DNS-SD respectively. Which discover <i>type</i> is used is defined as follows:</p>

<pre>typedef enum
{
    DISCOVER_VXI11,
    DISCOVER_MDNS
} lxi_discover_t;</pre>

<p>During the discover operation events and results are returned by callbacks registered via the <i>info</i> structure, defined as follows:</p>

<pre>typedef struct
{
    void (*broadcast)(char *address, char *interface);
    void (*device)(char *address, char *id);
    void (*service)(char *address, char *id, char *service, int port);
} lxi_info_t;</pre>

<p>The <i>broadcast</i> callback is called whenever a new network interface is searched (DISCOVER_VXI11 only).</p>
<p>The <i>device</i> callback is called whenever a new LXI device is found (DISCOVER_VXI11 only).</p>
<p>The <i>service</i> callback is called whenever a new LXI service is found (DISCOVER_MDNS only).</p>

<p>The <i>timeout</i> is in milliseconds.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>lxi_discover()</b> returns <b>LXI_OK</b> , or <b>LXI_ERROR</b> if an error occurred.</p>
 <h2>EXAMPLE</h2>
<p>The following example searches for LXI devices using VXI-11 and prints the ID and IP addresses of found devices:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;lxi.h&gt;
void broadcast(char *address, char *interface)
{
    printf(&quot;Broadcasting on interface %s\n&quot;, interface);
}
void device(char *address, char *id)
{
    printf(&quot; Found %s on address %s\n&quot;, id, address);
}
int main()
{
    lxi_info_t info;
    // Initialize LXI library
    lxi_init();
    // Set up search information callbacks
    info.broadcast = &amp;broadcast;
    info.device = &amp;device;
    printf(&quot;Searching for LXI devices - please wait...\n&quot;);
    // Search for LXI devices, 1 second timeout
    lxi_discover(&amp;info, 1000, DISCOVER_VXI11);
    return 0;
}</pre>
 <h2>SEE ALSO</h2>
<p><b>lxi_discover_if</b>(3) <b>lxi_init</b>(3) <b>lxi_open</b>(3), <b>lxi_close</b>(3) <b>lxi_receive</b>(3), <b>lxi_disconnect</b>(3),</p>
