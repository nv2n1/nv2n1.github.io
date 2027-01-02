---
title: "aa_change_profile(2)"
name: "aa_change_profile"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_change_profile/"
description: "aa_change_profile, aa_change_onexec – change a task's profile"
---

<p>aa_change_profile, aa_change_onexec – change a task's profile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_change_profile(const char *profile);
int aa_change_onexec(const char *profile);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>An AppArmor profile applies to an executable program; if a portion of the program needs different access permissions than other portions, the program can &quot;change profile&quot; to a different profile. To change into a new profile, it can use the <b>aa_change_profile()</b> function to do so. It passes in a pointer to the <i>profile</i> to transition to. Confined programs wanting to use <b>aa_change_profile()</b> need to have rules permitting changing to the named profile. See <b>apparmor.d</b>(8) for details.</p>
<p>If a program wants to return out of the current profile to the original profile, it may use <b>aa_change_hat</b>(2). Otherwise, the two profiles must have rules permitting changing between the two profiles.</p>
<p>Open file descriptors may not be remediated after a call to <b>aa_change_profile()</b> so the calling program must <b><a href="/docs/linux/man/2-close/">close</a></b>(2) open file descriptors to ensure they are not available after calling <b>aa_change_profile()</b>. As <b>aa_change_profile()</b> is typically used just before <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), you may want to use <b><a href="/docs/linux/man/2-open/">open</a></b>(2) or <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) with close-on-exec.</p>
<p>The <b>aa_change_onexec()</b> function is like the <b>aa_change_profile()</b> function except it specifies that the profile transition should take place on the next exec instead of immediately. The delayed profile change takes precedence over any exec transition rules within the confining profile. Delaying the profile boundary has a couple of advantages: it removes the need for stub transition profiles, and the exec boundary is a natural security layer where potentially sensitive memory is unmapped.</p> <h2>RETURN VALUE</h2>
<p>On success zero is returned. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The apparmor kernel module is not loaded, neither a profile nor a namespace was specified, or the communication via the <i>/proc/*/attr/current</i> file did not conform to protocol.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling application is confined by apparmor and the no_new_privs bit is set.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The task does not have sufficient permissions to change its domain.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified profile does not exist, or is not visible from the current Namespace.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example shows a simple, if contrived, use of <b>aa_change_profile()</b>; a typical use of <b>aa_change_profile()</b> will <b>aa_change_profile()</b> just before an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) so that the new child process is permanently confined.</p>

<pre> #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;sys/apparmor.h&gt;
 #include &lt;sys/types.h&gt;
 #include &lt;sys/stat.h&gt;
 #include &lt;fcntl.h&gt;
 #include &lt;stdio.h&gt;
 #include &lt;unistd.h&gt;
 int main(int argc, char * argv[])
 {
         int fd;
         char buf[10];
         char *execve_args[4];
         printf(&quot;Before aa_change_profile():\n&quot;);
         if ((fd=open(&quot;/etc/passwd&quot;, O_RDONLY)) &lt; 0) {
                perror(&quot;Failure opening /etc/passwd&quot;);
                return 1;
         }
         /* Confirm for ourselves that we can really read /etc/passwd */
         memset(&amp;buf, 0, 10);
         if (read(fd, &amp;buf, 10) == -1) {
                 perror(&quot;Failure reading /etc/passwd&quot;);
                 return 1;
         }
         buf[9] = '\0';
         printf(&quot;/etc/passwd: %s\n&quot;, buf);
         close(fd);
         printf(&quot;After aa_change_profile():\n&quot;);
         /* change profile to the &quot;i_cant_be_trusted_anymore&quot; profile, which
          * should not have read access to /etc/passwd. */
         if (aa_change_profile(&quot;i_cant_be_trusted_anymore&quot;) &lt; 0) {
             perror(&quot;Failure changing profile -- aborting&quot;);
             _exit(1);
         }
         /* confirm that we cannot read /etc/passwd */
         execve_args[0] = &quot;/usr/bin/head&quot;;
         execve_args[1] = &quot;-1&quot;;
         execve_args[2] = &quot;/etc/passwd&quot;;
         execve_args[3] = NULL;
         execve(&quot;/usr/bin/head&quot;, execve_args, NULL);
         perror(&quot;execve&quot;);
         _exit(1);
 }
</pre>
<p>This code example requires a profile similar to the following to be loaded with <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8):</p>

<pre> profile i_cant_be_trusted_anymore {
     /etc/ld.so.cache      mr,
     /lib/ld-*.so*         mrix,
     /lib/libc*.so*        mr,
     /usr/bin/head ix,
 }
</pre>
<p>The output when run:</p>

<pre> $ /tmp/change_p
 Before aa_change_profile():
 /etc/passwd: root:x:0:
 After aa_change_profile():
 /usr/bin/head: cannot open `/etc/passwd' for reading: Permission denied
 $
</pre>
<p>If /tmp/change_p is to be confined as well, then the following profile can be used (in addition to the one for 'i_cant_be_trusted_anymore', above):</p>

<pre> # Confine change_p to be able to read /etc/passwd and aa_change_profile()
 # to the 'i_cant_be_trusted_anymore' profile.
 /tmp/change_p {
     /etc/ld.so.cache          mr,
     /lib/ld-*.so*             mrix,
     /lib/libc*.so*            mr,
     /etc/passwd               r,
     # Needed for aa_change_profile()
     /usr/lib/libapparmor*.so* mr,
     /proc/[0-9]*/attr/current w,
     change_profile -&gt; i_cant_be_trusted_anymore,
 }
</pre> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;. Note that using <b>aa_change_profile</b>(2) without <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) provides no memory barriers between different areas of a program; if address space separation is required, then separate processes should be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_change_hat</b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>
