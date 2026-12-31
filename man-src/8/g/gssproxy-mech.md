---
title: "gssproxy-mech(8)"
name: "gssproxy-mech"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gssproxy-mech/"
description: "gssproxy-mech – GssProxy GSSAPI mechanism plugin"
---

<p>gssproxy-mech – GssProxy GSSAPI mechanism plugin</p> <h2>SYNOPSIS</h2>
<pre><code>proxymech_v1 2.16.840.1.113730.3.8.15.1 /usr/lib64/gssproxy/proxymech.so [options]</code></pre><h2>DESCRIPTION</h2>
<p>The gssproxy proxymech module is a interposer plugin that is loaded by GSSAPI. It is enabled by /etc/gss/mech configuration file.</p>
<p>The interposer plugin allows one to intercept the entire GSSAPI communication and detour to the <b>gssproxy</b> daemon. When the interposer plugin is installed two other conditions need to be met in order to activate it:</p>
<p>a) interposer configuration file</p>
<p>The plugin needs to be manually enabled in the /etc/gss/mech file.</p>
<p>b) gssproxy environment variable</p>
<p>With default build options the interposer plugin will not forward to the gssproxy daemon unless the environment variable named <i>GSS_USE_PROXY=yes </i> is set.</p><p>This behavior default may be controlled at build time and can be set to always forward unless the environment variable is set to <i>GSS_USE_PROXY=no </i></p>
<p>The current setting for always forwarding is: false</p> <p>Furthermore, the interposer plugin can be configured to behave in different ways when called from the GSSAPI. This behavior is controlled via the <i>GSSPROXY_BEHAVIOR</i> environment variable. It accepts four different values:</p>
<p>LOCAL_ONLY</p>
<p>All commands received with this setting will cause to immediately reenter the GSSAPI w/o any interaction with the gssproxy daemon. When the request cannot be processed it will just fail.</p>
<p>LOCAL_FIRST</p>
<p>All commands received with this setting will cause to immediately reenter the GSSAPI. When the local GSSAPI cannot process the request, it will resend the request to the gssproxy daemon.</p>
<p>REMOTE_FIRST</p>
<p>All commands received with this setting will be forwarded to the gssproxy daemon first. If the request cannot be handled there, the request will reenter the local GSSAPI.</p>
<p>REMOTE_ONLY</p>
<p>This setting is currently not fully implemented and therefore not supported.</p>
<p>The default setting for <i>GSSPROXY_BEHAVIOR</i> is REMOTE_FIRST.</p>
<p>Finally the interposer may need to use a special per-service socket in order to communicate with gssproxy. The path to this socket is set via the <i>GSSPROXY_SOCKET</i> environment variable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gssproxy-conf/">gssproxy.conf</a></b>(5) and <b><a href="/docs/linux/man/8-gssproxy/">gssproxy</a></b>(8).</p> <h2>AUTHORS</h2>
<p><b>GSS-Proxy - http://fedorahosted.org/gss-proxy</b></p>
