---
title: "logprof.conf(5)"
name: "logprof-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-logprof-conf/"
description: "logprof.conf – configuration file for expert options that modify the behavior of the AppArmor aa-logprof(1) program."
---

<p>logprof.conf – configuration file for expert options that modify the behavior of the AppArmor aa-logprof(1) program.</p> <h2>DESCRIPTION</h2>
<p>The <b>aa-logprof</b>(1) program can be configured to have certain default behavior by the contents of logprof.conf.</p>
<p>The <b>[qualifiers]</b> section lists specific programs that should have a subset of the full ix/px/ux list when asking what mode to execute it using.</p>
<p>Since creating a separate profile for /bin/bash is dangerous, we can specify that for /bin/bash, only (I)nherit, (U)nconstrained, and (D)eny should be allowed options and only those will show up in the prompt when we're asking about adding that to a profile.</p>
<p>Likewise, if someone currently exec's /bin/mount in ix or px mode, things won't work, so we can provide only (U)nconstrained and (D)eny as options.</p>
<p>And certain apps like grep, awk, sed, cp, and mkdir should always inherit the parent profile rather than having their own profile or running unconfined, so for them we can specify that only (I)nherit and (D)eny are the allowed options.</p>
<p>Any programs that are not listed in the [qualifiers] section get the full (I)nherit / (P)rofile / (U)nconstrained / (D)eny option set.</p>
<p>If the user is doing something tricky and wants different behavior, they can tweak or remove the corresponding line in the conf file.</p>
<p>The <b>[defaulthat]</b> section lists changehat-aware programs and what hat <b>aa-logprof</b>(1) will collapse the entries to for that program if the user specifies that the access should be allowed, but should not have it's own hat.</p>
<p>The <b>[globs]</b> section allows modification of the logprof rule engine with respect to globbing suggestions that the user will be prompted with.</p>
<p>The format of each line is-- &quot;&lt;perl glob&gt; = &lt;apparmor glob&gt;&quot;.</p>
<p>When <b>aa-logprof</b>(1) asks about a specific path, if the perl glob matches the path, it replaces the part of the path that matched with the corresponding apparmor glob and adds it to the list of globbing suggestions.</p>
<p>Lines starting with # are comments and are ignored.</p> <h2>EXAMPLE</h2>
<pre>  [qualifiers]
    # things will very likely be painfully broken if bash has it's own profile
    /bin/bash  = iu
    # mount doesn't work if it's confined
    /bin/mount = u
    # these helper utilities should inherit the parent profile and
    # shouldn't have their own profiles
    /bin/awk   = i
    /bin/grep  = i
    /bin/sed   = i
  [defaulthat]
    /usr/sbin/sshd           = EXEC
    /usr/sbin/httpd2         = DEFAULT_URI
    /usr/sbin/httpd2-prefork = DEFAULT_URI
  [globs]
    # /foo/bar/lib/libbaz.so -&gt; /foo/bar/lib/lib*
    /lib/lib[^\/]+so[^\/]*$  = /lib/lib*so*
    # strip kernel version numbers from kernel module accesses
    ^/lib/modules/[^\/]+\/   = /lib/modules/*/
    # strip pid numbers from /proc accesses
    ^/proc/\d+/              = /proc/*/
</pre> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), <b>aa-logprof</b>(1), <b>aa-genprof</b>(1), and &lt;https://wiki.apparmor.net&gt;.</p>
