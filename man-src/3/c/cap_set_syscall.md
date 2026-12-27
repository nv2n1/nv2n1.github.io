---
title: "cap_set_syscall(3)"
name: "cap_set_syscall"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cap_set_syscall/"
description: "cap_clear, cap_clear_flag, cap_compare, cap_copy_ext, cap_copy_int, cap_drop_bound, cap_dup, cap_fill, cap_fill_flag, cap_free, cap_from_name, cap_from_text, cap_get_ambient, cap_get_bound, cap_get_fd, cap_get_file, cap_get_flag, cap_get_mode, cap_get_nsowner, cap_get_pid, cap_get_pid, cap_get_proc, cap_get_secbits, cap_init, cap_max_bits, cap_prctl, cap_prctlw, cap_proc_root, cap_reset_ambient, cap_set_ambient, cap_set_fd, cap_set_file, cap_set_flag, cap_setgroups, cap_set_mode, cap_set_nsowner, cap_set_proc, cap_set_secbits, cap_setuid, cap_size, cap_to_name, cap_to_text – capability data object manipulation"
---

<p>cap_clear, cap_clear_flag, cap_compare, cap_copy_ext, cap_copy_int, cap_drop_bound, cap_dup, cap_fill, cap_fill_flag, cap_free, cap_from_name, cap_from_text, cap_get_ambient, cap_get_bound, cap_get_fd, cap_get_file, cap_get_flag, cap_get_mode, cap_get_nsowner, cap_get_pid, cap_get_pid, cap_get_proc, cap_get_secbits, cap_init, cap_max_bits, cap_prctl, cap_prctlw, cap_proc_root, cap_reset_ambient, cap_set_ambient, cap_set_fd, cap_set_file, cap_set_flag, cap_setgroups, cap_set_mode, cap_set_nsowner, cap_set_proc, cap_set_secbits, cap_setuid, cap_size, cap_to_name, cap_to_text - capability data object manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capability.h&gt;
int cap_clear(cap_t cap_p);
int cap_fill(cap_t cap_p, cap_flag_t to, cap_flag_t from);
int cap_fill_flag(cap_t cap_p, cap_flag_t to, const cap_t ref, cap_flag_t from);
int cap_clear_flag(cap_t cap_p, cap_flag_t flag);
int cap_compare(cap_t cap_a, cap_t cap_b);
ssize_t cap_copy_ext(void *ext_p, cap_t cap_p, ssize_t size);
cap_t cap_copy_int(const void *ext_p);
int cap_free(void *obj_d);
int cap_from_name(const char *name, cap_value_t *cap_p);
cap_t cap_from_text(const char *buf_p);
cap_t cap_get_fd(int fd);
cap_t cap_get_file(const char *path_p);
int cap_get_flag(cap_t cap_p, cap_value_t cap ,
                 cap_flag_t flag, cap_flag_value_t *value_p);
cap_value_t cap_max_bits();
#include &lt;sys/types.h&gt;
cap_t cap_get_pid(pid_t pid);
cap_t cap_get_proc(void);
int cap_set_fd(int fd, cap_t caps);
int cap_set_file(const char *path_p, cap_t cap_p);
int cap_set_flag(cap_t cap_p, cap_flag_t flag, int ncap ,
                 const cap_value_t *caps, cap_flag_value_t value);
int cap_set_proc(cap_t cap_p);
ssize_t cap_size(cap_t cap_p);
char *cap_to_name(cap_value_t cap);
char *cap_to_text(cap_t caps, ssize_t *length_p);
cap_t cap_get_pid(pid_t pid);
cap_t cap_init();
cap_t cap_dup(cap_t cap_p);
char *cap_proc_root(const char *root);
int cap_get_nsowner(cap_t cap_p);
int cap_set_nsowner(cap_t cap_p, uid_t rootuid);
int cap_get_bound(cap_value_t cap);
int cap_drop_bound(cap_value_t cap);
int cap_get_ambient(cap_value_t cap);
int cap_set_ambient(cap_value_t cap, cap_flag_value_t value);
int cap_reset_ambient(void);
int cap_set_mode(cap_mode_t flavor);
cap_mode_t cap_get_mode(void);
const char *cap_mode_name(cap_mode_t flavor);
unsigned cap_get_secbits();
int cap_set_secbits(unsigned bits);
int cap_prctl(long int pr_cmd, long int arg1, long int arg2, long int arg3,
              long int arg4, long int arg5);
int cap_prctlw(long int pr_cmd, long int arg1, long int arg2, long int arg3,
               long int arg4, long int arg5);
int cap_setuid(uid_t uid);
int cap_setgroups(gid_t gid, size_t ngroups, const gid_t groups[]);</code></pre><p>Link with -lcap.</p><h2>DESCRIPTION</h2>
<p>These primary functions work on a capability state held in working storage and attempt to complete the POSIX.1e (draft) user space API for Capability based privilege.</p>
<p>A <i>cap_t</i> holds information about the capabilities in each of the three sets, Permitted, Inheritable, and Effective. Each capability in a set may be clear (disabled, 0) or set (enabled, 1).</p>
<p>These functions work with the following data types:</p>
<dl> 
<dt><i>cap_value_t</i></dt> 
<dd>identifies a capability, such as <b>CAP_CHOWN</b>.</dd> 
<dt><i>cap_flag_t</i></dt> 
<dd>identifies one of the three flags associated with a capability (i.e., it identifies one of the three capability sets). Valid values for this type are <b>CAP_EFFECTIVE</b>, <b>CAP_INHERITABLE</b> or <b>CAP_PERMITTED</b>.</dd> 
<dt><i>cap_flag_value_t</i></dt> 
<dd>identifies the setting of a particular capability flag (i.e, the value of a capability in a set). Valid values for this type are <b>CAP_CLEAR</b>(0) or <b>CAP_SET</b>(1).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called. On failure, <i>errno</i> is set appropriately.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>cap_clear_flag</b>(), <b>cap_drop_bound</b>(), <b>cap_fill</b>(), <b>cap_fill_flag</b>(), <b>cap_from_name</b>(), <b>cap_get_ambient</b>(), <b>cap_get_bound</b>(), <b>cap_get_mode</b>(), <b>cap_get_nsowner</b>(), <b>cap_get_secbits</b>(), <b>cap_mode_name</b>(), <b>cap_proc_root</b>(), <b>cap_prctl</b>(), <b>cap_prctlw</b>(), <b>cap_reset_ambient</b>(), <b>cap_setgroups</b>(), <b>cap_setuid</b>(), <b>cap_set_ambient</b>(), <b>cap_set_mode</b>(), <b>cap_set_nsowner</b>(), <b>cap_set_secbits</b>(), <b>cap_to_name</b>() and <b>cap_compare</b>().</p>
<p>A Linux, <i>IAB</i>, extension of Inheritable, Bounding and Ambient tuple capability vectors are also supported by <b>libcap</b>. Those functions are described in a companion man page: <b>cap_iab</b>(3). Further, for managing the complexity of launching a sub-process, <b>libcap</b> supports the abstraction: <b>cap_launch</b>(3).</p>
<p>In addition to the <b>cap_</b> prefixed <b>libcap</b> API, the library also provides prototypes for the Linux system calls that provide the native API for process capabilities. These prototypes are:</p>

<pre>int capget(cap_user_header_t header, cap_user_data_t data);
int capset(cap_user_header_t header, const cap_user_data_t data);</pre>
<p>Further, <b>libcap</b> provides a set-up function,</p>

<pre>void cap_set_syscall(
        long int (*new_syscall)(long int, long int, long int, long int),
        long int (*new_syscall6)(long int,
                                 long int, long int, long int,
                                 long int, long int, long int));</pre>
<p>which can be used to redirect its use of the <b>capset</b>() and other system calls that write kernel managed state. This is especially useful when supporting POSIX semantics for security state. When a program is linked against <b>libpsx</b>(3) as described in that man page, this function is used to connect <b>libcap</b> to POSIX semantics system calls.</p> <h2>REPORTING BUGS</h2>
<p>The <b>libcap</b> library is distributed from https://sites.google.com/site/fullycapable/ where the release notes may already cover recent issues. Please report newly discovered bugs via:</p>
<dl> 
<dt>https://bugzilla.kernel.org/buglist.cgi?component=libcap&amp;list_id=1090757</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cap_clear/">cap_clear</a></b>(3), <b><a href="/docs/linux/man/3-cap_copy_ext/">cap_copy_ext</a></b>(3), <b><a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_file/">cap_get_file</a></b>(3), <b><a href="/docs/linux/man/3-cap_get_proc/">cap_get_proc</a></b>(3), <b>cap_iab</b>(3), <b><a href="/docs/linux/man/3-cap_init/">cap_init</a></b>(3), <b>cap_launch</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/1-capsh/">capsh</a></b>(1), <b>captree</b>(8), <b><a href="/docs/linux/man/8-getcap/">getcap</a></b>(8), <b><a href="/docs/linux/man/8-getpcaps/">getpcaps</a></b>(8), <b><a href="/docs/linux/man/8-setcap/">setcap</a></b>(8) and <b>libpsx</b>(3).</p>
