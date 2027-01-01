---
title: "nutclient_get_device_description(3)"
name: "nutclient_get_device_description"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutclient_get_device_description/"
description: "libnutclient_devices, nutclient_get_devices, nutclient_has_device, nutclient_get_device_description – Device related functions in Network UPS Tools high-level client access library"
---

<p>libnutclient_devices, nutclient_get_devices, nutclient_has_device, nutclient_get_device_description – Device related functions in Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        typedef void* NUTCLIENT_t;
        typedef char** strarr;
        strarr nutclient_get_devices(NUTCLIENT_t client);
        int nutclient_has_device(NUTCLIENT_t client, const char* dev);
        char* nutclient_get_device_description(NUTCLIENT_t client, const char* dev);</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow to manage devices.</p>

<p>•The <b>nutclient_get_devices()</b> function retrieves the list of devices monitored by a client.</p><p>The returned strarr must be freed by <i>strarr_free</i> (see <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)).</p> 
<p>•The <b>nutclient_has_device()</b> function tests if a device is monitored by a client.</p>

<p>•The <b>nutclient_get_device_description()</b> function retrieves the device description.</p><p>The returned description string must be freed by <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <p>Common arguments:</p>

<p>•<i>dev</i> is the device name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_commands/">libnutclient_commands</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_devices/">libnutclient_devices</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_variables/">libnutclient_variables</a></b>(3)</p>
