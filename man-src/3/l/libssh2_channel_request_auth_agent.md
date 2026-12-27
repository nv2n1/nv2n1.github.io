---
title: "libssh2_channel_request_auth_agent(3)"
name: "libssh2_channel_request_auth_agent"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_request_auth_agent/"
description: "libssh2_channel_request_auth_agent – request agent forwarding for a session"
---

<p>libssh2_channel_request_auth_agent – request agent forwarding for a session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_request_auth_agent(LIBSSH2_CHANNEL *channel);</code></pre><h2>DESCRIPTION</h2>
<p>Request that agent forwarding be enabled for this SSH session. This sends the request over this specific channel, which causes the agent listener to be started on the remote side upon success. This agent listener will then run for the duration of the SSH session.</p>
<p><i>channel</i> - Previously opened channel instance such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p>
