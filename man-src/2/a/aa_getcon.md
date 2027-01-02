---
title: "aa_getcon(2)"
name: "aa_getcon"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_getcon/"
description: "aa_getprocattr_raw, aa_getprocattr – read and parse procattr data"
---

<p>aa_getprocattr_raw, aa_getprocattr – read and parse procattr data</p>
<p>aa_getcon, aa_gettaskcon - get task confinement information</p>
<p>aa_getpeercon - get the confinement of a socket's other end (peer)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_getprocattr_raw(pid_t tid, const char *attr, char *buf, int len, char **mode);
int aa_getprocattr(pid_t tid, const char *attr, char **label, char **mode);
int aa_gettaskcon(pid_t target, char **label, char **mode);
int aa_getcon(char **label, char **mode);
int aa_getpeercon_raw(int fd, char *buf, int *len, char **mode);
int aa_getpeercon(int fd, char **label, char **mode);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The aa_getcon function gets the current AppArmor confinement context for the current task. The confinement context consists of a label and a mode. The label is usually just the name of the AppArmor profile restricting the task, but it may include the profile namespace or in some cases a set of profile names (known as a stack of profiles). The mode is a string that describes how the kernel is enforcing the policy defined in the profile. Profiles loaded in &quot;enforce&quot; mode will result in enforcement of the policy defined in the profile as well as reporting policy violation attempts. Profiles in &quot;complain&quot; mode will not enforce policy but instead report policy violation attempts.</p>
<p>Some examples of possible returned *label strings are &quot;unconfined&quot;, &quot;/sbin/dhclient&quot;, and &quot;Firefox&quot;. The string can consist of any non-NUL characters but it will be NUL-terminated. The *label string must be freed using <b>free()</b>.</p>
<p>The possible *mode strings are &quot;enforce&quot; and &quot;complain&quot;. Additionally, *mode may be NULL when *label is &quot;unconfined&quot;. <b>The *mode string must not be freed</b>. The *label and *mode strings come from a single buffer allocation and are separated by a NUL character.</p>
<p>The aa_gettaskcon function is like the aa_getcon function except it will work for any arbitrary task in the system.</p>
<p>The aa_getpeercon function is similar to that of aa_gettaskcon except that it returns the confinement information for task on the other end of a socket connection.</p>
<p>The aa_getpeercon_raw function is the backend for the aa_getpeercon function and does not handle buffer allocation.</p>
<p>The aa_getprocattr function is the backend for the aa_getcon and aa_gettaskcon functions and handles the reading and parsing of the confinement data from different arbitrary attr files and returns the processed results in an allocated buffer.</p>
<p>The <b>aa_getprocattr_raw()</b> is the backend for the aa_getprocattr function and does not handle buffer allocation.</p> <h2>RETURN VALUE</h2>
<p>On success size of data placed in the buffer is returned, this includes the mode if present and any terminating characters. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The apparmor kernel module is not loaded or the communication via the <i>/proc/*/attr/file</i> did not conform to protocol.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Access to the specified <i>file/task</i> was denied.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>file/task</i> does not exist or is not visible.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The confinement data is too large to fit in the supplied buffer.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>The kernel doesn't support the SO_PEERLABEL option in sockets. This happens mainly when the kernel lacks 'fine grained unix mediation' support. It also can happen on LSM stacking kernels where another LSM has claimed this interface and decides to return this error, although this is really a corner case.</dd>
</dl> <h2>NOTES</h2>
<p>If aa_getpeercon_raw returns -1 and errno is ERANGE, the value of *len can be used to reallocate buf so that it is sufficiently large enough to store the confinement data.</p> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), <b>aa_change_profile</b>(2), <b>aa_splitcon</b>(3) and &lt;https://wiki.apparmor.net&gt;.</p>
