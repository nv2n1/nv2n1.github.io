---
title: "budgie-session-inhibit(1)"
name: "budgie-session-inhibit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-budgie-session-inhibit/"
description: "budgie-session-inhibit – inhibit budgie-session functionality"
---

<p>budgie-session-inhibit – inhibit budgie-session functionality</p> <h2>SYNOPSIS</h2>
<pre><code>budgie-session-inhibit [OPTION...] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>budgie-session-inhibit</b> can inhibit certain budgie-session functionality while executing the given COMMAND. To achieve this, it calls the Inhibit() method of the budgie-session D-Bus API and creates an inhibitor. The inhibitor is automatically removed when budgie-session-inhibit exits.</p>
<p>A typical use case is to prevent the session from going idle (and thus locking the screen) while a movie player is running.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>print help and exit</p>
<p><b>--version</b></p>
<p>print version information and exit</p>
<p><b>--app-id</b> ID</p>
<p>The application id to use when calling the budgie-session Inhibit() method. If this option is not specified, &quot;unknown&quot; is used.</p>
<p><b>--reason</b> REASON</p>
<p>A human-readable reason to pass along when calling the budgie-session Inhibit() method. If this option is not specified, &quot;not specified&quot; is used.</p>
<p><b>--inhibit</b> ARG</p>
<p>ARG specifies the things to inhibit, as a colon-separated list. The possible values are logout, switch-user, suspend, idle, automount. If this option is used more than once, the values are combined. If this option is not specified, &quot;idle&quot; is assumed.</p>
<p><b>--inhibit-only</b></p>
<p>Do not launch COMMAND and wait forever instead</p>
<p><b>-l</b>, <b>--list</b></p>
<p>list the existing inhibitions and exit</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1)</p>
