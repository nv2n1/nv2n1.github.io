---
title: "aa-mergeprof(8)"
name: "aa-mergeprof"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-mergeprof/"
description: "aa-mergeprof – merge AppArmor security profiles."
---

<p>aa-mergeprof – merge AppArmor security profiles.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-mergeprof file [file ...] [-d /path/to/profiles]</code></pre><h2>OPTIONS</h2>
<p><b>file</b></p>

<pre>   One or more files containing profiles to merge into the profile directory (see -d).
</pre>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies the target directory for the merged AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre> <h2>DESCRIPTION</h2>
<p><b>aa-mergeprof</b></p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa_change_hat</b>(2), <b>aa-genprof</b>(1), <b>aa-logprof</b>(1), <b>aa-enforce</b>(1), <b>aa-audit</b>(1), <b>aa-complain</b>(1), <b>aa-disable</b>(1), and &lt;https://wiki.apparmor.net&gt;.</p>
