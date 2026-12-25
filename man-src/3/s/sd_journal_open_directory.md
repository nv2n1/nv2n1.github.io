---
title: "sd_journal_open_directory(3)"
name: "sd_journal_open_directory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_open_directory/"
description: "sd_journal_open, sd_journal_open_directory, sd_journal_open_directory_fd, sd_journal_open_files, sd_journal_open_files_fd, sd_journal_open_namespace, sd_journal_close, sd_journal, SD_JOURNAL_LOCAL_ONLY, SD_JOURNAL_RUNTIME_ONLY, SD_JOURNAL_SYSTEM, SD_JOURNAL_CURRENT_USER, SD_JOURNAL_OS_ROOT, SD_JOURNAL_ALL_NAMESPACES, SD_JOURNAL_INCLUDE_DEFAULT_NAMESPACE, SD_JOURNAL_TAKE_DIRECTORY_FD – Open the system journal for reading"
---

<p>sd_journal_open, sd_journal_open_directory, sd_journal_open_directory_fd, sd_journal_open_files, sd_journal_open_files_fd, sd_journal_open_namespace, sd_journal_close, sd_journal, SD_JOURNAL_LOCAL_ONLY, SD_JOURNAL_RUNTIME_ONLY, SD_JOURNAL_SYSTEM, SD_JOURNAL_CURRENT_USER, SD_JOURNAL_OS_ROOT, SD_JOURNAL_ALL_NAMESPACES, SD_JOURNAL_INCLUDE_DEFAULT_NAMESPACE, SD_JOURNAL_TAKE_DIRECTORY_FD - Open the system journal for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_open(sd_journal **ret,
    int flags);
int
    sd_journal_open_namespace(sd_journal **ret,
    const char *namespace,
    int flags);
int
    sd_journal_open_directory(sd_journal **ret,
    const char *path,
    int flags);
int
    sd_journal_open_directory_fd(sd_journal **ret,
    int fd, int flags);
int
    sd_journal_open_files(sd_journal **ret,
    const char **paths,
    int flags);
int
    sd_journal_open_files_fd(sd_journal **ret,
    int fds[], unsigned n_fds,
    int flags);
void
    sd_journal_close(sd_journal *j);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_open()</b> opens the log journal for reading. It will find all journal files automatically and interleave them automatically when reading. As first argument it takes a pointer to a <i>sd_journal</i> pointer, which, on success, will contain a journal context object. The second argument is a flags field, which may consist of the following flags ORed together: <b>SD_JOURNAL_LOCAL_ONLY</b> makes sure only journal files generated on the local machine will be opened. <b>SD_JOURNAL_RUNTIME_ONLY</b> makes sure only volatile journal files will be opened, excluding those which are stored on persistent storage. <b>SD_JOURNAL_SYSTEM</b> will cause journal files of system services and the kernel (in opposition to user session processes) to be opened. <b>SD_JOURNAL_CURRENT_USER</b> will cause journal files of the current user to be opened. If neither <b>SD_JOURNAL_SYSTEM</b> nor <b>SD_JOURNAL_CURRENT_USER</b> are specified, all journal file types will be opened.</p>
<p><b>sd_journal_open_namespace()</b> is similar to <b>sd_journal_open()</b> but takes an additional <i>namespace</i> parameter that specifies which journal namespace to operate on. If specified as <b>NULL</b> the call is identical to <b>sd_journal_open()</b>. If non-<b>NULL</b> only data from the namespace identified by the specified parameter is accessed. This call understands two additional flags: if <b>SD_JOURNAL_ALL_NAMESPACES</b> is specified the <i>namespace</i> parameter is ignored and all defined namespaces are accessed simultaneously; if <b>SD_JOURNAL_INCLUDE_DEFAULT_NAMESPACE</b> the specified namespace and the default namespace are accessed but no others (this flag has no effect when <i>namespace</i> is passed as <b>NULL</b>). For details about journal namespaces see <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8).</p>
<p><b>sd_journal_open_directory()</b> is similar to <b>sd_journal_open()</b> but takes an absolute directory path as argument. All journal files in this directory will be opened and interleaved automatically. This call also takes a flags argument. The flags parameters accepted by this call are <b>SD_JOURNAL_OS_ROOT</b>, <b>SD_JOURNAL_SYSTEM</b>, and <b>SD_JOURNAL_CURRENT_USER</b>. If <b>SD_JOURNAL_OS_ROOT</b> is specified, journal files are searched for below the usual /var/log/journal and /run/log/journal relative to the specified path, instead of directly beneath it. The other two flags limit which files are opened, the same as for <b>sd_journal_open()</b>.</p>
<p><b>sd_journal_open_directory_fd()</b> is similar to <b>sd_journal_open_directory()</b>, but takes a file descriptor referencing a directory in the file system instead of an absolute file system path. In addition to the flags accepted by <b>sd_journal_open_directory()</b>, this function also accepts <b>SD_JOURNAL_TAKE_DIRECTORY_FD</b>. If <b>SD_JOURNAL_TAKE_DIRECTORY_FD</b> is specified, the function will take the ownership of the specified file descriptor on success, and it will be closed by <b>sd_journal_close()</b>, hence the caller of the function must not close the file descriptor. When the flag is not specified, <b>sd_journal_close()</b> will not close the file descriptor, so the caller should close it after <b>sd_journal_close()</b>.</p>
<p><b>sd_journal_open_files()</b> is similar to <b>sd_journal_open()</b> but takes a <b>NULL</b>-terminated list of file paths to open. All files will be opened and interleaved automatically. This call also takes a flags argument, but it must be passed as 0 as no flags are currently understood for this call. Please note that in the case of a live journal, this function is only useful for debugging, because individual journal files can be rotated at any moment, and the opening of specific files is inherently racy.</p>
<p><b>sd_journal_open_files_fd()</b> is similar to <b>sd_journal_open_files()</b> but takes an array of open file descriptors that must reference journal files, instead of an array of file system paths. Pass the array of file descriptors as second argument, and the number of array entries in the third. The flags parameter must be passed as 0.</p>
<p><i>sd_journal</i> objects cannot be used in the child after a fork. Functions which take a journal object as an argument (<b>sd_journal_next()</b> and others) will return <b>-ECHILD</b> after a fork.</p>
<p><b>sd_journal_close()</b> will close the journal context allocated with <b>sd_journal_open()</b> or <b>sd_journal_open_directory()</b> and free its resources.</p>
<p>When opening the journal only journal files accessible to the calling user will be opened. If journal files are not accessible to the caller, this will be silently ignored.</p>
<p>See <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) for an example of how to iterate through the journal after opening it with <b>sd_journal_open()</b>.</p>
<p>A journal context object returned by <b>sd_journal_open()</b> references a specific journal entry as <i>current</i> entry, similar to a file seek index in a classic file system file, but without absolute positions. It may be altered with <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) and <b><a href="/docs/linux/man/3-sd_journal_seek_head/">sd_journal_seek_head</a></b>(3) and related calls. The current entry position may be exported in <i>cursor</i> strings, as accessible via <b><a href="/docs/linux/man/3-sd_journal_get_cursor/">sd_journal_get_cursor</a></b>(3). Cursor strings may be used to globally identify a specific journal entry in a stable way and then later to seek to it (or if the specific entry is not available locally, to its closest entry in time) <b><a href="/docs/linux/man/3-sd_journal_seek_cursor/">sd_journal_seek_cursor</a></b>(3).</p>
<p>Notification of journal changes is available via <b>sd_journal_get_fd()</b> and related calls.</p> <h2>RETURN VALUE</h2>
<p>The <b>sd_journal_open()</b>, <b>sd_journal_open_directory()</b>, and <b>sd_journal_open_files()</b> calls return 0 on success or a negative errno-style error code. <b>sd_journal_close()</b> returns nothing.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_open()</b>, <b>sd_journal_open_directory()</b>, and <b>sd_journal_close()</b> were added in version 187.</p>
<p><b>sd_journal_open_files()</b> was added in version 205.</p>
<p><b>sd_journal_open_directory_fd()</b> and <b>sd_journal_open_files_fd()</b> were added in version 230.</p>
<p><b>sd_journal_open_namespace()</b> was added in version 245.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3)</p>
