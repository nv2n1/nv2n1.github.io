---
title: "aa_kernel_interface(3)"
name: "aa_kernel_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aa_kernel_interface/"
description: "aa_kernel_interface – an opaque object representing the AppArmor kernel interface for policy loading, replacing, and removing"
---

<p>aa_kernel_interface – an opaque object representing the AppArmor kernel interface for policy loading, replacing, and removing</p>
<p>aa_kernel_interface_new - create a new aa_kernel_interface object from an optional path</p>
<p>aa_kernel_interface_ref - increments the ref count of an aa_kernel_interface object</p>
<p>aa_kernel_interface_unref - decrements the ref count and frees the aa_kernel_interface object when 0</p>
<p>aa_kernel_interface_load_policy - load a policy from a buffer into the kernel</p>
<p>aa_kernel_interface_load_policy_from_file - load a policy from a file into the kernel</p>
<p>aa_kernel_interface_load_policy_from_fd - load a policy from a file descriptor into the kernel</p>
<p>aa_kernel_interface_replace_policy - replace a policy in the kernel with a policy from a buffer</p>
<p>aa_kernel_interface_replace_policy_from_file - replace a policy in the kernel with a policy from a file</p>
<p>aa_kernel_interface_replace_policy_from_fd - replace a policy in the kernel with a policy from a file descriptor</p>
<p>aa_kernel_interface_remove_policy - remove a policy from the kernel</p>
<p>aa_kernel_interface_write_policy - write a policy to a file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
typedef struct aa_kernel_interface aa_kernel_interface;
int aa_kernel_interface_new(aa_kernel_interface **kernel_interface, aa_features *kernel_features, const char *apparmorfs);
aa_kernel_interface *aa_kernel_interface_ref(aa_kernel_interface *kernel_interface);
void aa_kernel_interface_unref(aa_kernel_interface *kernel_interface);
int aa_kernel_interface_load_policy(aa_kernel_interface *kernel_interface, const char *buffer, size_t size);
int aa_kernel_interface_load_policy_from_file(aa_kernel_interface *kernel_interface, int dirfd, const char *path);
int aa_kernel_interface_load_policy_from_fd(aa_kernel_interface *kernel_interface, int fd);
int aa_kernel_interface_replace_policy(aa_kernel_interface *kernel_interface, const char *buffer, size_t size);
int aa_kernel_interface_replace_policy_from_file(aa_kernel_interface *kernel_interface, int dirfd, const char *path);
int aa_kernel_interface_replace_policy_from_fd(aa_kernel_interface *kernel_interface, int fd);
int aa_kernel_interface_remove_policy(aa_kernel_interface *kernel_interface, const char *fqname);
int aa_kernel_interface_write_policy(int fd, const char *buffer, size_t size);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The <i>aa_kernel_interface</i> object contains information about the AppArmor kernel interface for policy loading, replacing, and removing.</p>
<p>The <b>aa_kernel_interface_new()</b> function creates an <i>aa_kernel_interface</i> object based on an optional <i>aa_features</i> object and an optional path to the apparmor directory of securityfs, which is typically found at &quot;/sys/kernel/security/apparmor/&quot;. If <i>kernel_features</i> is NULL, then the features of the current kernel are used. When specifying a valid <i>kernel_features</i> object, it must be compatible with the features of the currently running kernel. If <i>apparmorfs</i> is NULL, then the default location is used. The allocated <i>kernel_interface</i> object must be freed using <b>aa_kernel_interface_unref()</b>.</p>
<p><b>aa_kernel_interface_ref()</b> increments the reference count on the <i>kernel_interface</i> object.</p>
<p><b>aa_kernel_interface_unref()</b> decrements the reference count on the <i>kernel_interface</i> object and releases all corresponding resources when the reference count reaches zero.</p>
<p>The <b>aa_kernel_interface_load()</b> family of functions load a policy into the kernel. The operation will fail if a policy of the same name is already loaded. Use the <b>aa_kernel_interface_replace()</b> family of functions if you wish to replace a previously loaded policy with a new policy of the same name. The <b>aa_kernel_interface_replace()</b> functions can also be used to load a policy that does not correspond to a previously loaded policy.</p>
<p>When loading or replacing from a buffer, the <i>buffer</i> will contain binary data. The <i>size</i> argument must specify the size of the <i>buffer</i> argument.</p>
<p>When loading or replacing from a file, the <i>dirfd</i> and <i>path</i> combination are used to specify the location of the file. See the <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) man page for examples of <i>dirfd</i> and <i>path</i>.</p>
<p>It is also possible to load or replace from a file descriptor specified by the <i>fd</i> argument. The file must be open for reading and the file offset must be set appropriately.</p>
<p>The <b>aa_kernel_interface_remove_policy()</b> function can be used to unload a previously loaded policy. The fully qualified policy name must be specified with the <i>fqname</i> argument. The operation will fail if a policy matching <i>fqname</i> is not found.</p>
<p>The <b>aa_kernel_interface_write_policy()</b> function allows for a policy, which is stored in <i>buffer</i> and consists of <i>size</i> bytes, to be written to a file descriptor. The <i>fd</i> must be open for writing and the file offset must be set appropriately.</p> <h2>RETURN VALUE</h2>
<p>The <b>aa_kernel_interface_new()</b> function returns 0 on success and <i>*kernel_interface</i> will point to an <i>aa_kernel_interface</i> object that must be freed by <b>aa_kernel_interface_unref()</b>. -1 is returned on error, with errno set appropriately, and <i>*kernel_interface</i> will be set to NULL.</p>
<p><b>aa_kernel_interface_ref()</b> returns the value of <i>kernel_interface</i>.</p>
<p>The <b>aa_kernel_interface_load()</b> family of functions, the <b>aa_kernel_interface_replace()</b> family of functions, <b>aa_kernel_interface_remove()</b>, and <b>aa_kernel_interface_write_policy()</b> return 0 on success. -1 is returned on error, with errno set appropriately.</p> <h2>ERRORS</h2>
<p>The errno value will be set according to the underlying error in the <i>aa_kernel_interface</i> family of functions that return -1 on error.</p> <h2>NOTES</h2>
<p>All aa_kernel_interface functions described above are present in libapparmor version 2.10 and newer.</p>
<p><b>aa_kernel_interface_unref()</b> saves the value of errno when called and restores errno before exiting in libapparmor version 2.12 and newer.</p> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>aa_features</b>(3), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>
