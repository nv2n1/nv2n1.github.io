---
title: "catstomp(1)"
name: "catstomp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catstomp/"
description: "catstomp – send input to STOMP destination"
---

<p><b>catstomp</b> - send input to STOMP destination</p> <h2>SYNOPSIS</h2>
<pre><code>ls | catstomp /topic/foo # Would send the output of "ls" to the STOMP destination "/topic/foo"</code></pre><h2>DESCRIPTION</h2>
<p>It allows you to send input into this process to STOMP destination.</p> <h2>ENVIRONMENT</h2>
<p><b>STOMP_HOST</b> Hostname or IP address of the STOMP server. If not set, &quot;localhost&quot; will be used.</p>
<p><b>STOMP_PORT</b> Port of the STOMP server. If not set, &quot;61613&quot; will be used.</p>
<p><b>STOMP_USER</b> Username of the STOMP server.</p>
<p><b>STOMP_PASSWORD</b> Password of the STOMP server.</p> <h2>AUTHOR</h2>
<p>LogicBlaze Inc</p>
<p>This manual page was written by Jonas Genannt <i>jonas.genannt@capi2name.de</i> for the Debian Project.</p>
