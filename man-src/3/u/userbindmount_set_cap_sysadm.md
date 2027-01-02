---
title: "userbindmount_set_cap_sysadm(3)"
name: "userbindmount_set_cap_sysadm"
section: "3"
letter: "u"
url: "/docs/linux/man/3-userbindmount_set_cap_sysadm/"
description: "userbindmount, userbindmount_unshare, userbindmount_set_cap_sysadm, userbindmount_string, userbindmount_data, userbindmount_fd – bind-mount in user-namespaces"
---

<p>userbindmount, userbindmount_unshare, userbindmount_set_cap_sysadm, userbindmount_string, userbindmount_data, userbindmount_fd – bind-mount in user-namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;userbindmount.h&gt;
int userbindmount(const char *source, const char *target);
int userbindmount_unshare(void);
int userbindmount_set_cap_sysadm(void);
int userbindmount_string(const char *string, const char *target, mode_t mode);
int userbindmount_data(const void *data, size_t count, const char *target, mode_t mode);
int userbindmount_fd(int fd, const char *target, mode_t mode);</code></pre><p>These functions are provided by libuserbindmount. Link with -luserbindmount.</p><h2>DESCRIPTION</h2>
<p>Libuserbindmount is a library providing support for bind mount in user userspaces.</p>
<p><b>userbindmount</b> bind mounts <i>source</i> on <i>destination</i>. If it is not permitted in the current namespace it creates (unshare) a new user-namespace.</p>
<p><b>userbindmount_unshare</b> creates a new user-namespace where bind mount is allowed.</p>
<p><b>userbindmount_set_cap_sysadm</b> add the CAP_SYS_ADMIN ambient capability to the current namespace so that the ability of bind mount files and directories can be exported to new programs (ambient capabilities survive to <a href="/docs/linux/man/2-execve/">execve</a>(2)).</p>
<p><b>userbindmount_string</b> bind-mounts on <i>destination</i> a temporary file whose (text) contents is provided by <i>string</i>. The temporary file is automatically deleted when the namespace is closed or the file/directory unmounted.</p>
<p><b>userbindmount_data</b> bind-mounts on <i>destination</i> a temporary file whose (binary) contents is provided by <i>data</i> and has the size of <i>count</i> bytes. The temporary file is automatically deleted when the namespace is closed or the file/directory unmounted.</p>
<p><b>userbindmount_fd</b> bind-mounts on <i>destination</i> a temporary file whose contents is read from the by the file descriptor <i>fd</i> (up to the end of file). The temporary file is automatically deleted when the namespace is closed or the file/directory unmounted.</p>
 <h2>RETURN VALUE</h2>
<p>All the functions provided by libuserbindmount return 0 in case of success. -1 is returned elseways and errno is set appropriately.</p>
 <h2>NOTES</h2>
<p>Libuserbindmount fails if user namespaces have not been configured in the running kernel and enabled for users. In Debian the sysctl knob <b>kernel.unprivileged_userns_clone</b> must be set to 1.</p>
 <h2>EXAMPLES</h2>
<p>The following excerpts of C code shows the use of <b>libuserbindmount</b>: the inclusion of the header file for this library is required:</p> <pre>#include &lt;usrbindmount.h&gt;</pre> 
<p>Bind-mount /tmp/resolv.conf on /etc/resolv.conf: </p> <pre>userbindmount(&quot;/tmp/resolv.conf&quot;, &quot;/etc/resolv.conf&quot;);</pre> 
<p>Bind-mount a string on /etc/resolv.conf: </p> <pre>userbindmount_string(&quot;nameserver 9.9.9.90, &quot;/etc/resolv.conf&quot;, 0600);</pre> 
<p>Bind-mount a binary data on /proc/self/cmdline: </p> <pre>static char fakeargv[] = {'c','m','d',0,
	'a','r','g','1',0,
	'a','r','g','2',0,
	0};
userbindmount_data(fakeargv, sizeof(fakeargv), &quot;/proc/self/cmdline&quot;, 0600);</pre> <p>Bind-mount the data read from a file descriptor on /etc/resolv.conf: </p> <pre>userbindmount_fd(STDIN_FILENO, &quot;/etc/resolv.conf&quot;, 0600);</pre> 
<p>Bind-mount several files or directories: </p> <pre>userbindmount(&quot;/tmp/resolv.conf&quot;, &quot;/etc/resolv.conf&quot;);
userbindmount(&quot;/tmp/passwd&quot;, &quot;/etc/passwd&quot;);
userbindmount(&quot;/tmp/hosts&quot;, &quot;/etc/hosts&quot;);</pre><p>Only the first userbindmount creates a new namespace if needed.</p>
<p>The following program creates a namespace and runs a program in it. In the new namespace bind-mount is allowed. </p> <pre>#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;userbindmount.h&gt;
int main(int argc, char *argv[]) {
	userbindmount_unshare();
	userbindmount_set_cap_sysadm();
	execvp(argv[1], argv+1);
}</pre> <p>It can be compiled and tested in the following way: </p> <pre>$ gcc -o unshare_sysadm unshare_sysadm.c -luserbindmount
$ unshare_sysadm bash
$ cat /etc/resolv.conf 
nameserver 127.0.0.1
$ echo &quot;nameserver 9.9.9.9&quot; &gt; /tmp/resolv.conf
$ busybox mount --bind /tmp/resolv.conf /etc/resolv.conf 
$ cat /etc/resolv.conf
nameserver 9.9.9.9
$ exit
$</pre><p>please note that in the example the mount command by busybox has been used instead of the standard mount by util-linux. In fact the standard mount command has not been updated to support the capabilities, and forbids the access to the mount system call if the effective user is not root, denying in this way a legal operation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mount/">mount</a></b>(2),<b> mount</b>(8),<b> user_namespaces</b>(7)</p>
 <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHORS</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
