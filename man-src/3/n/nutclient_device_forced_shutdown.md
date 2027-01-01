---
title: "nutclient_device_forced_shutdown(3)"
name: "nutclient_device_forced_shutdown"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutclient_device_forced_shutdown/"
description: "nutclient_device_forced_shutdown – Miscellaneous functions in Network UPS Tools high-level client access library"
---

<p>libnutclient_misc, nutclient_authenticate, nutclient_logout, nutclient_device_login, nutclient_get_device_num_logins, nutclient_device_master, nutclient_device_forced_shutdown – Miscellaneous functions in Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        typedef void* NUTCLIENT_t;
        void nutclient_authenticate(
                NUTCLIENT_t client,
                const char* login, const char* passwd);
        void nutclient_logout(NUTCLIENT_t client);
        void nutclient_device_login(NUTCLIENT_t client, const char* dev);
        int nutclient_get_device_num_logins(NUTCLIENT_t client, const char* dev);
        void nutclient_device_primary(NUTCLIENT_t client, const char* dev);
        /* OBSOLETED name: */
        void nutclient_device_master(NUTCLIENT_t client, const char* dev);
        void nutclient_device_forced_shutdown(NUTCLIENT_t client, const char* dev);</code></pre><h2>DESCRIPTION</h2>
<p>•The <b>nutclient_authenticate()</b> function authenticates the user.</p>
<p>•<i>login</i> is the user name.</p>

<p>•<i>passwd</i> is the user password.</p> 
<p>•The <b>nutclient_logout()</b> function disconnects gracefully from the server.</p>

<p>•The <b>nutclient_device_login()</b> function logs the fact that a system is drawing power from this UPS.</p>

<p>•The <b>nutclient_get_device_num_logins()</b> function retrieves the number of clients which have been logged for this device.</p>

<p>•The <b>nutclient_device_master()</b> and <b>nutclient_device_primary()</b> (note: the former is obsoleted since NUT v2.8.0 in favor of the latter) functions make sure that primary-mode functions like FSD are available if necessary.</p>

<p>•The <b>nutclient_device_forced_shutdown()</b> function sets the &quot;forced shutdown&quot; (FSD) flag on the device.</p>
<p>Common arguments:</p>

<p>•<i>dev</i> is the device name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3)</p>
