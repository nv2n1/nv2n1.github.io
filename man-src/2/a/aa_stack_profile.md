---
title: "aa_stack_profile(2)"
name: "aa_stack_profile"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_stack_profile/"
description: "aa_stack_profile, aa_stack_onexec – combine multiple profiles to confine a task"
---

<p>aa_stack_profile, aa_stack_onexec – combine multiple profiles to confine a task</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_stack_profile(const char *profile);
int aa_stack_onexec(const char *profile);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>AppArmor supports stacking two or more profiles when confining a task. The result is an intersection of all profiles which are stacked. Stacking profiles together is desirable when wanting to ensure that confinement will never become more permissive. When changing between two profiles, as performed with <b>aa_change_profile</b>(2), there is always the possibility that the new profile is more permissive than the old profile, but that possibility is eliminated when using <b>aa_stack_profile()</b>.</p>
<p>To stack a profile with the current confinement context, a task can use the <b>aa_stack_profile()</b> function. The <i>profile</i> parameter is a NUL-terminated string indicating a profile name that should be stacked with the current confinement.</p>
<p>Calling aa_stack_profile(&quot;profile_a&quot;) while unconfined is equivalent to calling aa_change_profile(&quot;profile_a&quot;) since the intersection of unconfined and &quot;profile_a&quot; is &quot;profile_a&quot;. Calling aa_stack_profile(&quot;profile_b&quot;) while confined by &quot;profile_a&quot; results in the task's confinement to be the intersection of &quot;profile_a&quot; and &quot;profile_b&quot;. The resulting confinement context will be represented as &quot;profile_a//&amp;profile_b&quot; in audit log messages, the return value of <b>aa_getcon</b>(2), etc.</p>
<p>Confined programs wanting to use <b>aa_stack_profile()</b> need to have rules permitting stacking the named profile. See <b>apparmor.d</b>(8) for details.</p>
<p>Open file descriptors may not be remediated after a call to <b>aa_stack_profile()</b> so the calling program must <b><a href="/docs/linux/man/2-close/">close</a></b>(2) open file descriptors to ensure they are not available after calling <b>aa_stack_profile()</b>.</p>
<p>The <b>aa_stack_onexec()</b> function is like the <b>aa_stack_profile()</b> function except it specifies that the stacking should take place on the next exec instead of immediately. The delayed profile change takes precedence over any exec transition rules within the confining profile. Delaying the stacking boundary has a couple of advantages: it removes the need for stub transition profiles and the exec boundary is a natural security layer where potentially sensitive memory is unmapped.</p> <h2>RETURN VALUE</h2>
<p>On success zero is returned. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>AppArmor is not loaded, neither a profile nor a namespace was specified, or the communication via the <i>/proc/*/attr/current</i> file did not conform to protocol.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified profile does not exist, or is not visible from the current namespace.</dd>
</dl> <h2>NOTES</h2>
<p>Using <b>aa_stack_profile()</b> and related libapparmor functions are the only way to ensure compatibility between varying kernel versions. However, there may be some situations where libapparmor is not available and directly interacting with the AppArmor filesystem is required to stack a profile.</p>
<p>To immediately stack a profile named &quot;profile_a&quot;, as performed with aa_stack_profile(&quot;profile_a&quot;), the equivalent of this shell command can be used:</p>

<pre> $ echo -n &quot;stack profile_a&quot; &gt; /proc/self/attr/current
</pre>
<p>To stack a profile named &quot;profile_a&quot; at the next exec, as performed with aa_stack_onexec(&quot;profile_a&quot;), the equivalent of this shell command can be used:</p>

<pre> $ echo -n &quot;stack profile_a&quot; &gt; /proc/self/attr/exec
</pre>
<p>These raw AppArmor filesystem operations must only be used when using libapparmor is not a viable option.</p> <h2>EXAMPLE</h2>
<p>The following example shows a simple, if contrived, use of <b>aa_stack_profile()</b>.</p>

<pre> #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;sys/apparmor.h&gt;
 #include &lt;sys/types.h&gt;
 #include &lt;sys/stat.h&gt;
 #include &lt;fcntl.h&gt;
 #include &lt;stdio.h&gt;
 #include &lt;unistd.h&gt;
 static void read_passwd()
 {
         int fd;
         char buf[10];
         if ((fd=open(&quot;/etc/passwd&quot;, O_RDONLY)) &lt; 0) {
                perror(&quot;Failure opening /etc/passwd&quot;);
                _exit(1);
         }
         /* Verify that we can read /etc/passwd */
         memset(&amp;buf, 0, 10);
         if (read(fd, &amp;buf, 10) == -1) {
                 perror(&quot;Failure reading /etc/passwd&quot;);
                 _exit(1);
         }
         buf[9] = '\0';
         printf(&quot;/etc/passwd: %s\n&quot;, buf);
         close(fd);
 }
 int main(int argc, char * argv[])
 {
         printf(&quot;Before aa_stack_profile():\n&quot;);
         read_passwd();
         /* stack the &quot;i_cant_be_trusted_anymore&quot; profile, which
          * should not have read access to /etc/passwd. */
         if (aa_stack_profile(&quot;i_cant_be_trusted_anymore&quot;) &lt; 0) {
             perror(&quot;Failure changing profile -- aborting&quot;);
             _exit(1);
         }
         printf(&quot;After aa_stack_profile():\n&quot;);
         read_passwd();
         _exit(0);
 }
</pre>
<p>This code example requires a profile similar to the following to be loaded with <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8):</p>

<pre> # Confine stack_p to be able to read /etc/passwd and aa_stack_profile()
 # to the 'i_cant_be_trusted_anymore' profile.
 /tmp/stack_p {
     /etc/ld.so.cache          mr,
     /lib/ld-*.so*             mrix,
     /lib/libc*.so*            mr,
     /etc/passwd               r,
     # Needed for aa_stack_profile()
     change-profile -&gt; &amp;i_cant_be_trusted_anymore,
     /usr/lib/libapparmor*.so* mr,
     /proc/[0-9]*/attr/current w,
 }
</pre>
<p>As well as the profile to stack:</p>

<pre> profile i_cant_be_trusted_anymore {
     /etc/ld.so.cache      mr,
     /lib/ld-*.so*         mrix,
     /lib/libc*.so*        mr,
 }
</pre>
<p>The output when run:</p>

<pre> $ /tmp/stack_p
 Before aa_stack_profile():
 /etc/passwd: root:x:0:
 After aa_stack_profile():
 Failure opening /etc/passwd: Permission denied
 $
</pre> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;. Note that using <b>aa_stack_profile</b>(2) without <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) provides no memory barriers between different areas of a program; if address space separation is required, then separate processes should be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_change_profile</b>(2), <b>aa_getcon</b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>
