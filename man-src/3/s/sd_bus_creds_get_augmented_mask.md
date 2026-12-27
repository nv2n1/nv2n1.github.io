---
title: "sd_bus_creds_get_augmented_mask(3)"
name: "sd_bus_creds_get_augmented_mask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_creds_get_augmented_mask/"
description: "sd_bus_creds_new_from_pid, sd_bus_creds_new_from_pidfd, sd_bus_creds_get_mask, sd_bus_creds_get_augmented_mask, sd_bus_creds_ref, sd_bus_creds_unref, sd_bus_creds_unrefp – Retrieve credentials object for the specified PID"
---

<p>sd_bus_creds_new_from_pid, sd_bus_creds_new_from_pidfd, sd_bus_creds_get_mask, sd_bus_creds_get_augmented_mask, sd_bus_creds_ref, sd_bus_creds_unref, sd_bus_creds_unrefp – Retrieve credentials object for the specified PID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_creds_new_from_pid(pid_t pid, uint64_t creds_mask, sd_bus_creds **ret);
int sd_bus_creds_new_from_pidfd(int pidfd, uint64_t creds_mask, sd_bus_creds **ret);
uint64_t sd_bus_creds_get_mask(sd_bus_creds *c);
uint64_t sd_bus_creds_get_augmented_mask(sd_bus_creds *c);
sd_bus_creds *sd_bus_creds_ref(sd_bus_creds *c);
sd_bus_creds *sd_bus_creds_unref(sd_bus_creds *c);
void sd_bus_creds_unrefp(sd_bus_creds **c);</code></pre><p>SD_BUS_CREDS_PID, SD_BUS_CREDS_PPID, SD_BUS_CREDS_TID, SD_BUS_CREDS_UID, SD_BUS_CREDS_EUID, SD_BUS_CREDS_SUID, SD_BUS_CREDS_FSUID, SD_BUS_CREDS_GID, SD_BUS_CREDS_EGID, SD_BUS_CREDS_SGID, SD_BUS_CREDS_FSGID, SD_BUS_CREDS_SUPPLEMENTARY_GIDS, SD_BUS_CREDS_COMM, SD_BUS_CREDS_TID_COMM, SD_BUS_CREDS_EXE, SD_BUS_CREDS_CMDLINE, SD_BUS_CREDS_CGROUP, SD_BUS_CREDS_UNIT, SD_BUS_CREDS_SLICE, SD_BUS_CREDS_USER_UNIT, SD_BUS_CREDS_USER_SLICE, SD_BUS_CREDS_SESSION, SD_BUS_CREDS_OWNER_UID, SD_BUS_CREDS_EFFECTIVE_CAPS, SD_BUS_CREDS_PERMITTED_CAPS, SD_BUS_CREDS_INHERITABLE_CAPS, SD_BUS_CREDS_BOUNDING_CAPS, SD_BUS_CREDS_SELINUX_CONTEXT, SD_BUS_CREDS_AUDIT_SESSION_ID, SD_BUS_CREDS_AUDIT_LOGIN_UID, SD_BUS_CREDS_TTY, SD_BUS_CREDS_UNIQUE_NAME, SD_BUS_CREDS_WELL_KNOWN_NAMES, SD_BUS_CREDS_DESCRIPTION, SD_BUS_CREDS_PIDFD, SD_BUS_CREDS_AUGMENT, _SD_BUS_CREDS_ALL</p><h2>DESCRIPTION</h2>
<p><b>sd_bus_creds_new_from_pid()</b> creates a new credentials object and fills it with information about the process <i>pid</i>. The pointer to this object will be stored in the <i>ret</i> pointer. Note that credential objects may also be created and retrieved via <b>sd_bus_get_name_creds</b>(3), <b>sd_bus_get_owner_creds</b>(3) and <b>sd_bus_message_get_creds</b>(3).</p>
<p><b>sd_bus_creds_new_from_pidfd()</b> is identical to <b>sd_bus_creds_new_from_pid()</b>, but takes a PID file descriptor rather than a numeric PID as reference to the process. See <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2).</p>
<p>The information that will be stored is determined by <i>creds_mask</i>. It may contain a subset of ORed constants <b>SD_BUS_CREDS_PID</b>, <b>SD_BUS_CREDS_PPID</b>, <b>SD_BUS_CREDS_TID</b>, <b>SD_BUS_CREDS_UID</b>, <b>SD_BUS_CREDS_EUID</b>, <b>SD_BUS_CREDS_SUID</b>, <b>SD_BUS_CREDS_FSUID</b>, <b>SD_BUS_CREDS_GID</b>, <b>SD_BUS_CREDS_EGID</b>, <b>SD_BUS_CREDS_SGID</b>, <b>SD_BUS_CREDS_FSGID</b>, <b>SD_BUS_CREDS_SUPPLEMENTARY_GIDS</b>, <b>SD_BUS_CREDS_COMM</b>, <b>SD_BUS_CREDS_TID_COMM</b>, <b>SD_BUS_CREDS_EXE</b>, <b>SD_BUS_CREDS_CMDLINE</b>, <b>SD_BUS_CREDS_CGROUP</b>, <b>SD_BUS_CREDS_UNIT</b>, <b>SD_BUS_CREDS_SLICE</b>, <b>SD_BUS_CREDS_USER_UNIT</b>, <b>SD_BUS_CREDS_USER_SLICE</b>, <b>SD_BUS_CREDS_SESSION</b>, <b>SD_BUS_CREDS_OWNER_UID</b>, <b>SD_BUS_CREDS_EFFECTIVE_CAPS</b>, <b>SD_BUS_CREDS_PERMITTED_CAPS</b>, <b>SD_BUS_CREDS_INHERITABLE_CAPS</b>, <b>SD_BUS_CREDS_BOUNDING_CAPS</b>, <b>SD_BUS_CREDS_SELINUX_CONTEXT</b>, <b>SD_BUS_CREDS_AUDIT_SESSION_ID</b>, <b>SD_BUS_CREDS_AUDIT_LOGIN_UID</b>, <b>SD_BUS_CREDS_TTY</b>, <b>SD_BUS_CREDS_UNIQUE_NAME</b>, <b>SD_BUS_CREDS_WELL_KNOWN_NAMES</b>, <b>SD_BUS_CREDS_DESCRIPTION</b>, and <b>SD_BUS_CREDS_PIDFD</b>. Use the special value <b>_SD_BUS_CREDS_ALL</b> to request all supported fields. The <b>SD_BUS_CREDS_AUGMENT</b> constant may not be ORed into the mask for invocations of <b>sd_bus_creds_new_from_pid()</b> or <b>sd_bus_creds_new_from_pidfd()</b>.</p>
<p>Fields can be retrieved from the credentials object using <b>sd_bus_creds_get_pid</b>(3) and other functions which correspond directly to the constants listed above.</p>
<p>A mask of fields which were actually successfully retrieved can be retrieved with <b>sd_bus_creds_get_mask()</b>. If the credentials object was created with <b>sd_bus_creds_new_from_pid()</b> or <b>sd_bus_creds_new_from_pidfd()</b>, this will be a subset of fields requested in <i>creds_mask</i>.</p>
<p>Similar to <b>sd_bus_creds_get_mask()</b>, the function <b>sd_bus_creds_get_augmented_mask()</b> returns a bitmask of field constants. The mask indicates which credential fields have been retrieved in a non-atomic fashion. For credential objects created via <b>sd_bus_creds_new_from_pid()</b> or <b>sd_bus_creds_new_from_pidfd()</b>, this mask will be identical to the mask returned by <b>sd_bus_creds_get_mask()</b>. However, for credential objects retrieved via <b>sd_bus_get_name_creds()</b>, this mask will be set for the credential fields that could not be determined atomically at peer connection time, and which were later added by reading augmenting credential data from /proc/. Similarly, for credential objects retrieved via <b>sd_bus_get_owner_creds()</b>, the mask is set for the fields that could not be determined atomically at bus creation time, but have been augmented. Similarly, for credential objects retrieved via <b>sd_bus_message_get_creds()</b>, the mask is set for the fields that could not be determined atomically at message sending time, but have been augmented. The mask returned by <b>sd_bus_creds_get_augmented_mask()</b> is always a subset of (or identical to) the mask returned by <b>sd_bus_creds_get_mask()</b> for the same object. The latter call hence returns all credential fields available in the credential object, the former then marks the subset of those that have been augmented. Note that augmented fields are unsuitable for authorization decisions, as they may be retrieved at different times, thus being subject to races. Hence, augmented fields should be used exclusively for informational purposes.</p>
<p><b>sd_bus_creds_ref()</b> creates a new reference to the credentials object <i>c</i>. This object will not be destroyed until <b>sd_bus_creds_unref()</b> has been called as many times plus once more. Once the reference count has dropped to zero, <i>c</i> cannot be used anymore, so further calls to <b>sd_bus_creds_ref(c)</b> or <b>sd_bus_creds_unref(c)</b> are illegal.</p>
<p><b>sd_bus_creds_unref()</b> destroys a reference to <i>c</i>.</p>
<p><b>sd_bus_creds_unrefp()</b> is similar to <b>sd_bus_creds_unref()</b> but takes a pointer to a pointer to an <b>sd_bus_creds</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as inline function.</p>
<p><b>sd_bus_creds_ref()</b>, <b>sd_bus_creds_unref()</b> and <b>sd_bus_creds_unrefp()</b> execute no operation if the passed in bus credentials object is <b>NULL</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_creds_new_from_pid()</b> and <b>sd_bus_creds_new_from_pidfd()</b> return 0 or a positive integer. On failure, they return a negative errno-style error code.</p>
<p><b>sd_bus_creds_get_mask()</b> returns the mask of successfully acquired fields.</p>
<p><b>sd_bus_creds_get_augmented_mask()</b> returns the mask of fields that have been augmented from data in /proc/, and are thus not suitable for authorization decisions.</p>
<p><b>sd_bus_creds_ref()</b> always returns the argument.</p>
<p><b>sd_bus_creds_unref()</b> always returns <b>NULL</b>.</p> <h2>REFERENCE OWNERSHIP</h2>
<p>The functions <b>sd_bus_creds_new_from_pid()</b> and <b>sd_bus_creds_new_from_pidfd()</b> create a new object and the caller owns the sole reference. When not needed anymore, this reference should be destroyed with <b>sd_bus_creds_unref</b>(3).</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ESRCH</b></p>
<p>Specified <i>pid</i> could not be found.</p>
<p><b>-EINVAL</b></p>
<p>Specified parameter is invalid (<b>NULL</b> in case of output parameters).</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-EOPNOTSUPP</b></p>
<p>One of the requested fields is unknown to the local system.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_creds_new_from_pid()</b>, <b>sd_bus_creds_get_mask()</b>, <b>sd_bus_creds_ref()</b>, <b>sd_bus_creds_unref()</b>, and <b>sd_bus_creds_get_augmented_mask()</b> were added in version 221.</p>
<p><b>sd_bus_creds_unrefp()</b> was added in version 229.</p>
<p><b>sd_bus_creds_new_from_pidfd()</b> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_creds_get_pid</b>(3), <b>sd_bus_get_name_creds</b>(3), <b>sd_bus_get_owner_creds</b>(3), <b>sd_bus_message_get_creds</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
