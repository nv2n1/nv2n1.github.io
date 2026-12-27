---
title: "aa-genprof(8)"
name: "aa-genprof"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-genprof/"
description: "aa-genprof – profile generation utility for AppArmor"
---

<p>aa-genprof – profile generation utility for AppArmor</p> <h2>SYNOPSIS</h2>
<pre><code>aa-genprof &lt;executable&gt; [-d /path/to/profiles] [-f /path/to/logfile]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>-f --file /path/to/logfile</b></p>

<pre>        Specifies the location of logfile.
        Default locations are read from F&lt;/etc/apparmor/logprof.conf&gt;.
        Typical defaults are:
                 /var/log/audit/audit.log
                 /var/log/syslog
                 /var/log/messages
</pre> <h2>DESCRIPTION</h2>
<p>When running aa-genprof, you must specify a program to profile. If the specified program is not a fully-qualified path, aa-genprof will search $PATH in order to find the program.</p>
<p>If a profile does not exist for the program, aa-genprof will create one using <b>aa-autodep</b>(1).</p>
<p>Genprof will then:</p>

<pre>   - set the profile to complain mode 
   - write a mark to the system log
   - instruct the user to start the application to
     be profiled in another window and exercise its functionality
</pre>
<p>It then presents the user with two options, (S)can system log for entries to add to profile and (F)inish.</p>
<p>If the user selects (S)can or hits return, aa-genprof will parse the complain mode logs and iterate through generated violations using <b>aa-logprof</b>(1).</p>
<p>After the user finishes selecting profile entries based on violations that were detected during the program execution, aa-genprof will reload the updated profiles in complain mode and again prompt the user for (S)can and (F)inish. This cycle can then be repeated as necessary until all application functionality has been exercised without generating access violations.</p>
<p>When the user eventually hits (F)inish, aa-genprof will set the main profile, and any other profiles that were generated, into enforce mode and exit.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), <b>aa-logprof</b>(1), <b>logprof.conf</b>(5), and &lt;https://wiki.apparmor.net&gt;.</p>
