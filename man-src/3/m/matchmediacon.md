---

title: "matchmediacon(3)"
name: "matchmediacon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matchmediacon/"
description: "matchmediacon – get the default SELinux security context for the specified mediatype from the policy"
---

<p>matchmediacon – get the default SELinux security context for the specified mediatype from the policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int matchmediacon(const char *media, char
    **con);</code></pre><h2>DESCRIPTION</h2>
<p><b>matchmediacon</b>() matches the specified media type with the media contexts configuration and sets the security context <i>con</i> to refer to the resulting context.</p>
<p><b>Note:</b> Caller must free returned security context <i>con</i> using <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or -1 otherwise.</p> <h2>Files</h2>
<p><i>/etc/selinux/{POLICYTYPE}/contexts/files/media</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3)</p>
