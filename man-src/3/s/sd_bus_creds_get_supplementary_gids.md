---
title: "sd_bus_creds_get_supplementary_gids(3)"
name: "sd_bus_creds_get_supplementary_gids"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_creds_get_supplementary_gids/"
description: "sd_bus_creds_get_pid, sd_bus_creds_get_pidfd_dup, sd_bus_creds_get_ppid, sd_bus_creds_get_tid, sd_bus_creds_get_uid, sd_bus_creds_get_euid, sd_bus_creds_get_suid, sd_bus_creds_get_fsuid, sd_bus_creds_get_gid, sd_bus_creds_get_egid, sd_bus_creds_get_sgid, sd_bus_creds_get_fsgid, sd_bus_creds_get_supplementary_gids, sd_bus_creds_get_comm, sd_bus_creds_get_tid_comm, sd_bus_creds_get_exe, sd_bus_creds_get_cmdline, sd_bus_creds_get_cgroup, sd_bus_creds_get_unit, sd_bus_creds_get_slice, sd_bus_creds_get_user_unit, sd_bus_creds_get_user_slice, sd_bus_creds_get_session, sd_bus_creds_get_owner_uid, sd_bus_creds_has_effective_cap, sd_bus_creds_has_permitted_cap, sd_bus_creds_has_inheritable_cap, sd_bus_creds_has_bounding_cap, sd_bus_creds_get_selinux_context, sd_bus_creds_get_audit_session_id, sd_bus_creds_get_audit_login_uid, sd_bus_creds_get_tty, sd_bus_creds_get_unique_name, sd_bus_creds_get_well_known_names, sd_bus_creds_get_description – Retrieve fields from a credentials object"
---

<p>sd_bus_creds_get_pid, sd_bus_creds_get_pidfd_dup, sd_bus_creds_get_ppid, sd_bus_creds_get_tid, sd_bus_creds_get_uid, sd_bus_creds_get_euid, sd_bus_creds_get_suid, sd_bus_creds_get_fsuid, sd_bus_creds_get_gid, sd_bus_creds_get_egid, sd_bus_creds_get_sgid, sd_bus_creds_get_fsgid, sd_bus_creds_get_supplementary_gids, sd_bus_creds_get_comm, sd_bus_creds_get_tid_comm, sd_bus_creds_get_exe, sd_bus_creds_get_cmdline, sd_bus_creds_get_cgroup, sd_bus_creds_get_unit, sd_bus_creds_get_slice, sd_bus_creds_get_user_unit, sd_bus_creds_get_user_slice, sd_bus_creds_get_session, sd_bus_creds_get_owner_uid, sd_bus_creds_has_effective_cap, sd_bus_creds_has_permitted_cap, sd_bus_creds_has_inheritable_cap, sd_bus_creds_has_bounding_cap, sd_bus_creds_get_selinux_context, sd_bus_creds_get_audit_session_id, sd_bus_creds_get_audit_login_uid, sd_bus_creds_get_tty, sd_bus_creds_get_unique_name, sd_bus_creds_get_well_known_names, sd_bus_creds_get_description - Retrieve fields from a credentials object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_creds_get_pid(sd_bus_creds *c, pid_t *pid);
int sd_bus_creds_get_pidfd_dup(sd_bus_creds *c, int *ret_fd);
int sd_bus_creds_get_ppid(sd_bus_creds *c, pid_t *ppid);
int sd_bus_creds_get_tid(sd_bus_creds *c, pid_t *tid);
int sd_bus_creds_get_uid(sd_bus_creds *c, uid_t *uid);
int sd_bus_creds_get_euid(sd_bus_creds *c, uid_t *uid);
int sd_bus_creds_get_suid(sd_bus_creds *c, uid_t *uid);
int sd_bus_creds_get_fsuid(sd_bus_creds *c, uid_t *uid);
int sd_bus_creds_get_gid(sd_bus_creds *c, gid_t *gid);
int sd_bus_creds_get_egid(sd_bus_creds *c, gid_t *gid);
int sd_bus_creds_get_sgid(sd_bus_creds *c, gid_t *gid);
int sd_bus_creds_get_fsgid(sd_bus_creds *c, gid_t *gid);
int sd_bus_creds_get_supplementary_gids(sd_bus_creds *c, const gid_t **gids);
int sd_bus_creds_get_comm(sd_bus_creds *c, const char **comm);
int sd_bus_creds_get_tid_comm(sd_bus_creds *c, const char **comm);
int sd_bus_creds_get_exe(sd_bus_creds *c, const char **exe);
int sd_bus_creds_get_cmdline(sd_bus_creds *c, char ***cmdline);
int sd_bus_creds_get_cgroup(sd_bus_creds *c, const char **cgroup);
int sd_bus_creds_get_unit(sd_bus_creds *c, const char **unit);
int sd_bus_creds_get_slice(sd_bus_creds *c, const char **slice);
int sd_bus_creds_get_user_unit(sd_bus_creds *c, const char **unit);
int sd_bus_creds_get_user_slice(sd_bus_creds *c, const char **slice);
int sd_bus_creds_get_session(sd_bus_creds *c, const char **slice);
int sd_bus_creds_get_owner_uid(sd_bus_creds *c, uid_t *uid);
int sd_bus_creds_has_effective_cap(sd_bus_creds *c, int capability);
int sd_bus_creds_has_permitted_cap(sd_bus_creds *c, int capability);
int sd_bus_creds_has_inheritable_cap(sd_bus_creds *c, int capability);
int sd_bus_creds_has_bounding_cap(sd_bus_creds *c, int capability);
int sd_bus_creds_get_selinux_context(sd_bus_creds *c, const char **context);
int sd_bus_creds_get_audit_session_id(sd_bus_creds *c, uint32_t *sessionid);
int sd_bus_creds_get_audit_login_uid(sd_bus_creds *c, uid_t *loginuid);
int sd_bus_creds_get_tty(sd_bus_creds *c, const char **tty);
int sd_bus_creds_get_unique_name(sd_bus_creds *c, const char **name);
int sd_bus_creds_get_well_known_names(sd_bus_creds *c, char ***name);
int sd_bus_creds_get_description(sd_bus_creds *c, const char **name);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return credential information from an <i>sd_bus_creds</i> object. Credential objects may be created with <b>sd_bus_creds_new_from_pid</b>(3), in which case they describe the credentials of the process identified by the specified PID, with <b>sd_bus_get_name_creds</b>(3), in which case they describe the credentials of a bus peer identified by the specified bus name, with <b>sd_bus_get_owner_creds</b>(3), in which case they describe the credentials of the creator of a bus, or with <b>sd_bus_message_get_creds</b>(3), in which case they describe the credentials of the sender of the message.</p>
<p>Not all credential fields are part of every &quot;sd_bus_creds&quot; object. Use <b>sd_bus_creds_get_mask</b>(3) to determine the mask of fields available.</p>
<p><b>sd_bus_creds_get_pid()</b> will retrieve the PID (process identifier). Similarly, <b>sd_bus_creds_get_ppid()</b> will retrieve the parent PID. Note that PID 1 has no parent process, in which case -ENXIO is returned.</p>
<p><b>sd_bus_creds_get_pidfd_dup()</b> will retrieve the PID file descriptor (pidfd), see <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) for details. The file descriptor is duplicated and thus must be closed by the caller.</p>
<p><b>sd_bus_creds_get_tid()</b> will retrieve the TID (thread identifier).</p>
<p><b>sd_bus_creds_get_uid()</b> will retrieve the numeric UID (user identifier). Similarly, <b>sd_bus_creds_get_euid()</b> returns the effective UID, <b>sd_bus_creds_get_suid()</b> the saved UID and <b>sd_bus_creds_get_fsuid()</b> the file system UID.</p>
<p><b>sd_bus_creds_get_gid()</b> will retrieve the numeric GID (group identifier). Similarly, <b>sd_bus_creds_get_egid()</b> returns the effective GID, <b>sd_bus_creds_get_sgid()</b> the saved GID and <b>sd_bus_creds_get_fsgid()</b> the file system GID.</p>
<p><b>sd_bus_creds_get_supplementary_gids()</b> will retrieve the supplementary GIDs list.</p>
<p><b>sd_bus_creds_get_comm()</b> will retrieve the comm field (truncated name of the executable, as stored in /proc/<i>pid</i>/comm).</p>
<p><b>sd_bus_creds_get_tid_comm()</b> will retrieve the comm field of the thread (as stored in /proc/<i>pid</i>/task/<i>tid</i>/comm).</p>
<p><b>sd_bus_creds_get_exe()</b> will retrieve the path to the program executable (as stored in the /proc/<i>pid</i>/exe link, but with the &quot; (deleted)&quot; suffix removed). Note that kernel threads do not have an executable path, in which case -ENXIO is returned. Note that this property should not be used for more than explanatory information, in particular it should not be used for security-relevant decisions. That's because the executable might have been replaced or removed by the time the value can be processed. Moreover, the kernel exports this information in an ambiguous way (i.e. a deleted executable cannot be safely distinguished from one whose name suffix is &quot; (deleted)&quot;).</p>
<p><b>sd_bus_creds_get_cmdline()</b> will retrieve an array of command line arguments (as stored in /proc/<i>pid</i>/cmdline). Note that kernel threads do not have a command line, in which case -ENXIO is returned.</p>
<p><b>sd_bus_creds_get_cgroup()</b> will retrieve the control group path. See <b>Control Groups v2</b>[1].</p>
<p><b>sd_bus_creds_get_unit()</b> will retrieve the systemd unit name (in the system instance of systemd) that the process is a part of. See <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5). For processes that are not part of a unit, returns -ENXIO.</p>
<p><b>sd_bus_creds_get_user_unit()</b> will retrieve the systemd unit name (in the user instance of systemd) that the process is a part of. See <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5). For processes that are not part of a user unit, returns -ENXIO.</p>
<p><b>sd_bus_creds_get_slice()</b> will retrieve the systemd slice (a unit in the system instance of systemd) that the process is a part of. See <b><a href="/docs/linux/man/5-systemd-slice/">systemd.slice</a></b>(5). Similarly, <b>sd_bus_creds_get_user_slice()</b> retrieves the systemd slice of the process, in the user instance of systemd.</p>
<p><b>sd_bus_creds_get_session()</b> will retrieve the identifier of the login session that the process is a part of. Please note the login session may be limited to a stub process or two. User processes may instead be started from their systemd user manager, e.g. GUI applications started using DBus activation, as well as service processes which are shared between multiple logins of the same user. For processes that are not part of a session, returns -ENXIO.</p>
<p><b>sd_bus_creds_get_owner_uid()</b> will retrieve the numeric UID (user identifier) of the user who owns the user unit or login session that the process is a part of. See <b><a href="/docs/linux/man/8-systemd-logind-service/">systemd-logind.service</a></b>(8). For processes that are not part of a user unit or session, returns -ENXIO.</p>
<p><b>sd_bus_creds_has_effective_cap()</b> will check whether the capability specified by <i>capability</i> was set in the effective capabilities mask. A positive return value means that it was set, zero means that it was not set, and a negative return value indicates an error. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) and the <i>AmbientCapabilities=</i> and <i>CapabilityBoundingSet=</i> settings in <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5).</p>
<p><b>sd_bus_creds_has_permitted_cap()</b> is similar to <b>sd_bus_creds_has_effective_cap()</b>, but will check the permitted capabilities mask.</p>
<p><b>sd_bus_creds_has_inheritable_cap()</b> is similar to <b>sd_bus_creds_has_effective_cap()</b>, but will check the inheritable capabilities mask.</p>
<p><b>sd_bus_creds_has_bounding_cap()</b> is similar to <b>sd_bus_creds_has_effective_cap()</b>, but will check the bounding capabilities mask.</p>
<p><b>sd_bus_creds_get_selinux_context()</b> will retrieve the SELinux security context (label) of the process.</p>
<p><b>sd_bus_creds_get_audit_session_id()</b> will retrieve the audit session identifier of the process. Returns -ENXIO for processes that are not part of an audit session.</p>
<p><b>sd_bus_creds_get_audit_login_uid()</b> will retrieve the audit user login identifier (the identifier of the user who is &quot;responsible&quot; for the session). Returns -ENXIO for processes that are not part of an audit session.</p>
<p><b>sd_bus_creds_get_tty()</b> will retrieve the controlling TTY, without the prefixing &quot;/dev/&quot;. Returns -ENXIO for processes that have no controlling TTY.</p>
<p><b>sd_bus_creds_get_unique_name()</b> will retrieve the D-Bus unique name. See <b>The D-Bus specification</b>[2].</p>
<p><b>sd_bus_creds_get_well_known_names()</b> will retrieve the set of D-Bus well-known names. See <b>The D-Bus specification</b>[2].</p>
<p><b>sd_bus_creds_get_description()</b> will retrieve a descriptive name of the bus connection of the peer. This name is useful to discern multiple bus connections by the same peer, and may be altered by the peer with the <b>sd_bus_set_description</b>(3) call.</p>
<p>All functions that take a <i>const char**</i> parameter will store the answer there as an address of a <b>NUL</b>-terminated string. It will be valid as long as <i>c</i> remains valid, and should not be freed or modified by the caller.</p>
<p>All functions that take a <i>char***</i> parameter will store the answer there as an address of an array of strings. Each individual string is <b>NUL</b>-terminated, and the array is <b>NULL</b>-terminated as a whole. It will be valid as long as <i>c</i> remains valid, and should not be freed or modified by the caller.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, these calls return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENODATA</b></p>
<p>The given field is not available in the credentials object <i>c</i>.</p>
<p><b>-ENXIO</b></p>
<p>The given field is not specified for the described process or peer. This will be returned by <b>sd_bus_creds_get_unit()</b>, <b>sd_bus_creds_get_slice()</b>, <b>sd_bus_creds_get_user_unit()</b>, <b>sd_bus_creds_get_user_slice()</b>, and <b>sd_bus_creds_get_session()</b> if the process is not part of a systemd system unit, systemd user unit, systemd slice, or logind session. It will be returned by <b>sd_bus_creds_get_owner_uid()</b> if the process is not part of a systemd user unit or logind session. It will also be returned by <b>sd_bus_creds_get_exe()</b> and <b>sd_bus_creds_get_cmdline()</b> for kernel threads (since these are not started from an executable binary, nor have a command line), and by <b>sd_bus_creds_get_audit_session_id()</b> and <b>sd_bus_creds_get_audit_login_uid()</b> when the process is not part of an audit session, and <b>sd_bus_creds_get_tty()</b> if the process has no controlling TTY.</p>
<p><b>-EINVAL</b></p>
<p>Specified pointer parameter is <b>NULL</b>.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_creds_get_pid()</b>, <b>sd_bus_creds_get_tid()</b>, <b>sd_bus_creds_get_gid()</b>, <b>sd_bus_creds_get_comm()</b>, <b>sd_bus_creds_get_tid_comm()</b>, <b>sd_bus_creds_get_exe()</b>, <b>sd_bus_creds_get_cmdline()</b>, <b>sd_bus_creds_get_cgroup()</b>, <b>sd_bus_creds_get_unit()</b>, <b>sd_bus_creds_get_user_unit()</b>, <b>sd_bus_creds_get_slice()</b>, <b>sd_bus_creds_get_session()</b>, <b>sd_bus_creds_get_owner_uid()</b>, <b>sd_bus_creds_has_effective_cap()</b>, <b>sd_bus_creds_has_permitted_cap()</b>, <b>sd_bus_creds_has_inheritable_cap()</b>, <b>sd_bus_creds_has_bounding_cap()</b>, <b>sd_bus_creds_get_selinux_context()</b>, <b>sd_bus_creds_get_audit_session_id()</b>, <b>sd_bus_creds_get_audit_login_uid()</b>, <b>sd_bus_creds_get_unique_name()</b>, <b>sd_bus_creds_get_well_known_names()</b>, <b>sd_bus_creds_get_ppid()</b>, <b>sd_bus_creds_get_uid()</b>, <b>sd_bus_creds_get_euid()</b>, <b>sd_bus_creds_get_suid()</b>, <b>sd_bus_creds_get_fsuid()</b>, <b>sd_bus_creds_get_egid()</b>, <b>sd_bus_creds_get_sgid()</b>, <b>sd_bus_creds_get_fsgid()</b>, <b>sd_bus_creds_get_supplementary_gids()</b>, <b>sd_bus_creds_get_tty()</b>, <b>sd_bus_creds_get_description()</b>, and <b>sd_bus_creds_get_user_slice()</b> were added in version 221.</p>
<p><b>sd_bus_creds_get_pidfd_dup()</b> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_creds_new_from_pid</b>(3), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Control Groups v2</dd>
</dl>
<p>https://docs.kernel.org/admin-guide/cgroup-v2.html</p>
<dl> 
<dt> 2.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#message-protocol-names-bus</p>
