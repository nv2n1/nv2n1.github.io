---
title: "sudoers_timestamp(5)"
name: "sudoers_timestamp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sudoers_timestamp/"
description: "sudoers_timestamp – Sudoers Time Stamp Format"
---

<p><code>sudoers_timestamp</code> – Sudoers Time Stamp Format</p> <h2>DESCRIPTION</h2>
<p>The <code>sudoers</code> plugin uses per-user-ID time stamp files for credential caching. Once a user has been authenticated, they may use <code>sudo</code> without a password for a short period of time (<i>15</i> minutes unless overridden by the <i>timestamp_timeout</i> option). By default, <code>sudoers</code> uses a separate record for each terminal, which means that a user's login sessions are authenticated separately. The <i>timestamp_type</i> option can be used to select the type of time stamp record <code>sudoers</code> will use.</p>
<p>A multi-record time stamp file format was introduced in <code>sudo</code> 1.8.10 that uses a single file per user. Previously, a separate file was used for each user and terminal combination unless tty-based time stamps were disabled. The new format is extensible and records of multiple types and versions may coexist within the same file.</p>
<p>All records, regardless of type or version, begin with a 16-bit version number and a 16-bit record size.</p>
<p>Time stamp records have the following structure:</p> <pre>/* Time stamp entry types */
#define TS_GLOBAL               0x01U   /* not restricted by tty or ppid */
#define TS_TTY                  0x02U   /* restricted by tty */
#define TS_PPID                 0x03U   /* restricted by ppid */
#define TS_LOCKEXCL             0x04U   /* special lock record */

/* Time stamp flags */
#define TS_DISABLED             0x01U   /* entry disabled */
#define TS_ANYUID               0x02U   /* ignore uid, only valid in key */

struct timestamp_entry {
    unsigned short version;     /* version number */
    unsigned short size;        /* entry size */
    unsigned short type;        /* TS_GLOBAL, TS_TTY, TS_PPID */
    unsigned short flags;       /* TS_DISABLED, TS_ANYUID */
    uid_t auth_uid;             /* uid to authenticate as */
    pid_t sid;                  /* session ID associated with tty/ppid */
    struct timespec start_time; /* session/ppid start time */
    struct timespec ts;         /* time stamp (CLOCK_MONOTONIC) */
    union {
        dev_t ttydev;           /* tty device number */
        pid_t ppid;             /* parent pid */
    } u;
};</pre> <p>The timestamp_entry struct fields are as follows:</p>
<dl> 
<dt>version</dt> 
<dd>The version number of the timestamp_entry struct. New entries are created with a version number of 2. Records with different version numbers may coexist in the same file but are not inter-operable.</dd> 
<dt>size</dt> 
<dd>The size of the record in bytes.</dd> 
<dt>type</dt> 
<dd>The record type, currently <code>TS_GLOBAL</code>, <code>TS_TTY</code>, or <code>TS_PPID</code>.</dd> 
<dt>flags</dt> 
<dd>Zero or more record flags which can be bit-wise ORed together. Supported flags are <code>TS_DISABLED</code>, for records disabled via <code>sudo</code> <code>-k</code> and <code>TS_ANYUID</code>, which is used only when matching records.</dd> 
<dt>auth_uid</dt> 
<dd>The user-ID that was used for authentication. Depending on the value of the <i>rootpw</i>, <i>runaspw</i> and <i>targetpw</i> options, the user-ID may be that of the invoking user, the root user, the default runas user or the target user.</dd> 
<dt>sid</dt> 
<dd>The ID of the user's terminal session, if present. The session ID is only used when matching records of type <code>TS_TTY</code>.</dd> 
<dt>start_time</dt> 
<dd>The start time of the session leader for records of type <code>TS_TTY</code> or of the parent process for records of type <code>TS_PPID</code>. The <i>start_time</i> is used to help prevent reuse of a time stamp record after a user has logged out. Not all systems support a method to easily retrieve a process's start time. The <i>start_time</i> field was added in <code>sudoers</code> version 1.8.22 for the second revision of the timestamp_entry struct.</dd> 
<dt>ts</dt> 
<dd>The actual time stamp. A monotonic time source (which does not move backward) is used if the system supports it. Where possible, <code>sudoers</code> uses a monotonic timer that increments even while the system is suspended. The value of <i>ts</i> is updated each time a command is run via <code>sudo</code>. If the difference between <i>ts</i> and the current time is less than the value of the <i>timestamp_timeout</i> option, no password is required.</dd> 
<dt>u.ttydev</dt> 
<dd>The device number of the terminal associated with the session for records of type <code>TS_TTY</code>.</dd> 
<dt>u.ppid</dt> 
<dd>The ID of the parent process for records of type <code>TS_PPID</code>.</dd>
</dl>
<p>The <code>tsdump</code> utility, included with the sudo source distribution, can be used to display the contents of a <i>sudoers</i> time stamp file.</p> <h2>LOCKING</h2>
<p>In <code>sudoers</code> versions 1.8.10 through 1.8.14, the entire time stamp file was locked for exclusive access when reading or writing to the file. Starting in <code>sudoers</code> 1.8.15, individual records are locked in the time stamp file instead of the entire file and the lock is held for a longer period of time. This scheme is described below.</p>
<p>The first record in the time stamp file is of type <code>TS_LOCKEXCL</code> and is used as a <i>lock</i> record to prevent more than one <code>sudo</code> process from adding a new record at the same time. Once the desired time stamp record has been located or created (and locked), the <code>TS_LOCKEXCL</code> record is unlocked. The lock on the individual time stamp record, however, is held until authentication is complete. This allows <code>sudoers</code> to avoid prompting for a password multiple times when it is used more than once in a pipeline.</p>
<p>Records of type <code>TS_GLOBAL</code> cannot be locked for a long period of time since doing so would interfere with other <code>sudo</code> processes. Instead, a separate lock record is used to prevent multiple <code>sudo</code> processes using the same terminal (or parent process ID) from prompting for a password as the same time.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-sudoers/">sudoers</a>(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8)</p> <h2>HISTORY</h2>
<p>Originally, <code>sudo</code> used a single zero-length file per user and the file's modification time was used as the time stamp. Later versions of <code>sudo</code> added restrictions on the ownership of the time stamp files and directory as well as checks on the validity of the time stamp itself. Notable changes were introduced in the following <code>sudo</code> versions:</p>
<dl> 
<dt>1.4.0</dt> 
<dd>Support for tty-based time stamp file was added by appending the terminal name to the time stamp file name.</dd> 
<dt>1.6.2</dt> 
<dd>The time stamp file was replaced by a per-user directory which contained any tty-based time stamp files.</dd> 
<dt>1.6.3p2</dt> 
<dd>The target user name was added to the time stamp file name when the <i>targetpw</i> option was set.</dd> 
<dt>1.7.3</dt> 
<dd>Information about the terminal device was stored in tty-based time stamp files for validity checks. This included the terminal device numbers, inode number and, on systems where it was not updated when the device was written to, the inode change time. This helped prevent reuse of the time stamp file after logout.</dd> 
<dt>1.8.6p7</dt> 
<dd>The terminal session ID was added to tty-based time stamp files to prevent reuse of the time stamp by the same user in a different terminal session. It also helped prevent reuse of the time stamp file on systems where the terminal device's inode change time was updated by writing.</dd> 
<dt>1.8.10</dt> 
<dd>A new, multi-record time stamp file format was introduced that uses a single file per user. The terminal device's change time was not included since most systems now update the change time after a write is performed as required by POSIX.</dd> 
<dt>1.8.15</dt> 
<dd>Individual records are locked in the time stamp file instead of the entire file and the lock is held until authentication is complete.</dd> 
<dt>1.8.22</dt> 
<dd>The start time of the terminal session leader or parent process is now stored in non-global time stamp records. This prevents reuse of the time stamp file after logout in most cases. <p>Support was added for the kernel-based tty time stamps available in OpenBSD which do not use an on-disk time stamp file.</p> </dd> 
<dt>1.9.15</dt> 
<dd>Time stamp file path names are now based on the invoking user-ID instead of the user name. This avoids problems with user names that include a path separator character.</dd>
</dl> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>sudoers_timestamp</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>sudo</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
