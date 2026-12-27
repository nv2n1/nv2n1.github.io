---
title: "aa-decode(8)"
name: "aa-decode"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-decode/"
description: "aa-decode – decode hex-encoded in AppArmor log files"
---

<p>aa-decode – decode hex-encoded in AppArmor log files</p> <h2>SYNOPSIS</h2>
<pre><code>aa-decode [option] &lt;HEX STRING&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-decode</b> will decode hex-encoded strings as seen in AppArmor log output. It will also take an audit log on standard input and convert any hex-encoded AppArmor log entries and display them on standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>displays a short usage statement.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  $ aa-decode 2F746D702F666F6F20626172
  Decoded: /tmp/foo bar
  $ cat /var/log/kern.log | aa-decode
  ... denied_mask=&quot;r::&quot; fsuid=1000 ouid=1000 name=/tmp/foo bar
</pre> <h2>BUGS</h2>
<p>None. Please report any you find to gitlab at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7)</p>
