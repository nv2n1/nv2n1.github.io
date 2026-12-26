---
title: "aa-remove-unknown(8)"
name: "aa-remove-unknown"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-remove-unknown/"
description: "aa-remove-unknown – remove unknown AppArmor profiles"
---

<p>aa-remove-unknown – remove unknown AppArmor profiles</p> <h2>SYNOPSIS</h2>
<pre><code>aa-remove-unknown [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-remove-unknown</b> will inventory all profiles in /etc/apparmor.d/, compare that list to the profiles currently loaded into the kernel, and then remove all of the loaded profiles that were not found in /etc/apparmor.d/. It will also report the name of each profile that it removes on standard out.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>displays a short usage statement.</dd> 
<dt>-n</dt> 
<dd>dry run; only prints the names of profiles that would be removed</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  $ sudo ./aa-remove-unknown -n
  Would remove 'test//null-/usr/bin/whoami'
  Would remove 'test'
  $ sudo ./aa-remove-unknown
  Removing 'test//null-/usr/bin/whoami'
  Removing 'test'
</pre> <h2>BUGS</h2>
<p>None. Please report any you find to Gitlab at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7)</p>
