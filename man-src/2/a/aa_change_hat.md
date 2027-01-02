---
title: "aa_change_hat(2)"
name: "aa_change_hat"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_change_hat/"
description: "aa_change_hat – change to or from a \"hat\" within a AppArmor profile"
---

<p>aa_change_hat – change to or from a &quot;hat&quot; within a AppArmor profile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_change_hat (const char *subprofile, unsigned long magic_token);
int aa_change_hatv (const char *subprofiles[], unsigned long magic_token);
int aa_change_hat_vargs (unsigned long magic_token, ...);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>An AppArmor profile applies to an executable program; if a portion of the program needs different access permissions than other portions, the program can &quot;change hats&quot; to a different role, also known as a subprofile.</p>
<p>To change into a new hat, it calls one of the family of change_hat functions to do so. It passes in a pointer to the <i>subprofile</i> which it wants to change into, and a 64bit <i>magic_token</i>. The <i>magic_token</i> is used to return out of the subprofile at a later time.</p>
<p>The <b>aa_change_hat()</b> function allows specifying the name of a single <i>subprofile</i> that the application wants to change into. A pointer to the name of the <i>subprofile</i> is passed along with the <i>magic_token</i>. If the profile is not present the call will fail with the appropriate error.</p>
<p>The <b>aa_change_hatv()</b> function allows passing a <i>NULL</i> terminated vector of pointers to <i>subprofile</i> names which will be tried in order. The first <i>subprofile</i> in the vector that exists will be transitioned to and if none of the <i>subprofiles</i> exist the call will fail with the appropriate error.</p>
<p>The <b>aa_change_hat_vargs()</b> function is a convenience wrapper for the <b>aa_change_hatv()</b> function. After the <i>magic_token</i> it takes an arbitrary number of pointers to <i>subprofile</i> names. Similar to <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3), <b>aa_change_hat_vargs()</b> assembles the list of <i>subprofile</i> names into a vector and calls <b>aa_change_hatv()</b>.</p>
<p>If a program wants to return out of the current subprofile to the original profile, it calls <b>aa_change_hat()</b> with a pointer to NULL as the <i>subprofile</i>, and the original <i>magic_token</i> value. If the <i>magic_token</i> does not match the original <i>magic_token</i> passed into the kernel when the program entered the subprofile, the change back to the original profile will not happen, and the current task will be killed. If the <i>magic_token</i> matches the original token, then the process will change back to the original profile.</p>
<p>As both <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) are mediated, a file must be listed in a subprofile definition if the file is to be accessed while the process is in a &quot;hat&quot;.</p> <h2>RETURN VALUE</h2>
<p>On success zero is returned. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The apparmor kernel module is not loaded or the communication via the <i>/proc/*/attr/current</i> file did not conform to protocol.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling application is not confined by apparmor, the specified <i>subprofile</i> is not a <i>hat profile</i>, the task is being ptraced and the tracing task does not have permission to trace the specified <i>subprofile</i> or the no_new_privs execution bit is enabled.</dd> 
<dt><b>ECHILD</b></dt> 
<dd>The application's profile has no hats defined for it.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>subprofile</i> does not exist in this profile but other hats are defined.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The specified magic token did not match, and permissions to change to the specified <i>subprofile</i> has been denied. This will in most situations also result in the task being killed, to prevent brute force attacks.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following code examples shows simple, if contrived, uses of <b>aa_change_hat()</b>; a typical use of <b>aa_change_hat()</b> will separate privileged portions of a process from unprivileged portions of a process, such as keeping unauthenticated network traffic handling separate from authenticated network traffic handling in OpenSSH or executing user-supplied CGI scripts in apache.</p>
<p>The use of <b><a href="/docs/linux/man/3-random/">random</a></b>(3) is simply illustrative. Use of <i>/dev/urandom</i> is recommended.</p>
<p>First, a simple high-level overview of <b>aa_change_hat()</b> use:</p>

<pre> void foo (void) {
        unsigned long magic_token;
        /* get a random magic token value
        from our huge entropy pool */
        magic_token = random_function();
        /* change into the subprofile while
         * we do stuff we don't trust */
        aa_change_hat(&quot;stuff_we_dont_trust&quot;, magic_token);
        /* Go do stuff we don't trust -- this is all
         * done in *this* process space, no separate
         * fork()/exec()'s are done. */
        interpret_perl_stuff(stuff_from_user);
        /* now change back to our original profile */
        aa_change_hat(NULL, magic_token);
 }
</pre>
<p>Second, an example to show that files not listed in a subprofile (&quot;hat&quot;) aren't accessible after an <b>aa_change_hat()</b> call:</p>

<pre> #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;sys/apparmor.h&gt;
 #include &lt;sys/types.h&gt;
 #include &lt;sys/stat.h&gt;
 #include &lt;fcntl.h&gt;
 #include &lt;stdio.h&gt;
 #include &lt;unistd.h&gt;
 int main(int argc, char *argv[]) {
        int fd;
        unsigned long tok;
        char buf[10];
        /* random() is a poor choice */
        tok = random();
        /* open /etc/passwd outside of any hat */
        if ((fd=open(&quot;/etc/passwd&quot;, O_RDONLY)) &lt; 0)
                perror(&quot;Failure opening /etc/passwd&quot;);
        /* confirm for ourselves that we can really read /etc/passwd */
        memset(&amp;buf, 0, 10);
        if (read(fd, &amp;buf, 10) == -1) {
                perror(&quot;Failure reading /etc/passwd pre-hat&quot;);
                _exit(1);
        }
        buf[9] = '\0';
        printf(&quot;/etc/passwd: %s\n&quot;, buf);
        /* change hat to the &quot;hat&quot; subprofile, which should not have
         * read access to /etc/passwd -- even though we have a valid
         * file descriptor at the time of the aa_change_hat() call. */
        if (aa_change_hat(&quot;hat&quot;, tok)) {
                perror(&quot;Failure changing hat -- aborting&quot;);
                _exit(1);
        }
        /* confirm that we cannot read /etc/passwd */
        lseek(fd,0,SEEK_SET);
        memset(&amp;buf, 0, 10);
        if (read(fd, &amp;buf, 10) == -1)
                perror(&quot;Failure reading /etc/passwd post-hat&quot;);
        buf[9] = '\0';
        printf(&quot;/etc/passwd: %s\n&quot;, buf);
        return 0;
 }
</pre>
<p>This code example requires the following profile to be loaded with <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8):</p>

<pre> /tmp/ch {
   /etc/ld.so.cache               mr,
   /etc/locale/**                 r,
   /etc/localtime                 r,
   /usr/share/locale/**           r,
   /usr/share/zoneinfo/**         r,
   /usr/lib/locale/**             mr,
   /usr/lib/gconv/*.so            mr,
   /usr/lib/gconv/gconv-modules*  mr,
   /lib/ld-*.so*         mrix,
   /lib/libc*.so*        mr,
   /lib/libapparmor*.so* mr,
   /dev/pts/*            rw,
   /tmp/ch               mr,
   /etc/passwd           r,
   ^hat {
     /dev/pts/*     rw,
   }
 }
</pre>
<p>The output when run:</p>

<pre> $ /tmp/ch
 /etc/passwd: root:x:0:
 Failure reading /etc/passwd post-hat: Permission denied
 /etc/passwd:
 $
</pre> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;. Note that <b>aa_change_hat</b>(2) provides no memory barriers between different areas of a program; if address space separation is required, then separate processes should be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_change_profile</b>(2), <b>aa_getcon</b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>
