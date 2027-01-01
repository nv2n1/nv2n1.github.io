---
title: "nutclient_get_device_command_description(3)"
name: "nutclient_get_device_command_description"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutclient_get_device_command_description/"
description: "nutclient_get_device_command_description – Instant command related functions in Network UPS Tools high-level client access library"
---

<p>libnutclient_commands, nutclient_get_device_commands, nutclient_has_device_command, nutclient_get_device_command_description, nutclient_execute_device_command – Instant command related functions in Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        typedef void* NUTCLIENT_t;
        typedef char** strarr;
        strarr nutclient_get_device_commands(
                NUTCLIENT_t client,
                const char* dev);
        int nutclient_has_device_command(
                NUTCLIENT_t client,
                const char* dev, const char* cmd);
        char* nutclient_get_device_command_description(
                NUTCLIENT_t client,
                const char* dev, const char* cmd);
        void nutclient_execute_device_command(
                NUTCLIENT_t client,
                const char* dev, const char* cmd,
                const char* param="");</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow to manage instant commands of devices.</p>

<p>•The <b>nutclient_get_device_commands()</b> function retrieves the list of command names for a device.</p><p>The returned strarr must be freed by <i>strarr_free</i>.</p> 
<p>•The <b>nutclient_has_device_command</b> function tests if the specified command is supported by the device.</p><p>Return <i>1</i> if supported and <i>0</i> if not.</p> 
<p>•The <b>nutclient_get_device_command_description</b> function retrieves the command description, if any.</p><p>The returned string must be freed by <b><a href="/docs/linux/man/3-free/">free</a></b>(3) (see <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)).</p> 
<p>•The <b>nutclient_execute_device_command</b> intends to execute the instant command, with an optional parameter.</p>
<p>Common arguments:</p>

<p>•<i>dev</i> is the device name.</p>

<p>•<i>cmd</i> is the instant command name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_devices/">libnutclient_devices</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)</p>
