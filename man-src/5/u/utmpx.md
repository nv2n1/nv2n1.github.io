---
title: "utmpx(5)"
name: "utmpx"
section: "5"
letter: "u"
url: "/docs/linux/man/5-utmpx/"
description: "utmp, wtmp – login records"
---

<p>utmp, wtmp – login records</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utmp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>utmp</i> file allows one to discover information about who is currently using the system. There may be more users currently using the system, because not all programs use utmp logging.</p>
<p><b>Warning:</b> <i>utmp</i> must not be writable by the user class &quot;other&quot;, because many system programs (foolishly) depend on its integrity. You risk faked system logfiles and modifications of system files if you leave <i>utmp</i> writable to any user other than the owner and group owner of the file.</p>
<p>The file is a sequence of <i>utmp</i> structures, declared as follows in <i>&lt;utmp.h&gt;</i> (note that this is only one of several definitions around; details depend on the version of libc):</p>

<pre>/* Values for ut_type field, below */
#define EMPTY         0 /* Record does not contain valid info
                           (formerly known as UT_UNKNOWN on Linux) */
#define RUN_LVL       1 /* Change in system run-level (see
                           
<b>init</b>(1)) 
*/
#define BOOT_TIME     2 /* Time of system boot (in <i>ut_tv</i>) */
#define NEW_TIME      3 /* Time after system clock change
                           (in <i>ut_tv</i>) */
#define OLD_TIME      4 /* Time before system clock change
                           (in <i>ut_tv</i>) */
#define INIT_PROCESS  5 /* Process spawned by 
<b>init</b>(1) 
*/
#define LOGIN_PROCESS 6 /* Session leader process for user login */
#define USER_PROCESS  7 /* Normal process */
#define DEAD_PROCESS  8 /* Terminated process */
#define ACCOUNTING    9 /* Not implemented */
#define UT_LINESIZE      32
#define UT_NAMESIZE      32
#define UT_HOSTSIZE     256
struct exit_status {              /* Type for ut_exit, below */
    short e_termination;          /* Process termination status */
    short e_exit;                 /* Process exit status */
};
struct utmp {
    short   ut_type;              /* Type of record */
    pid_t   ut_pid;               /* PID of login process */
    char    ut_line[UT_LINESIZE]; /* Device name of tty - &quot;/dev/&quot; */
    char    ut_id[4];             /* Terminal name suffix,
                                     or inittab(5) ID */
    char    ut_user[UT_NAMESIZE]; /* Username */
    char    ut_host[UT_HOSTSIZE]; /* Hostname for remote login, or
                                     kernel version for run-level
                                     messages */
    struct  exit_status ut_exit;  /* Exit status of a process
                                     marked as DEAD_PROCESS; not
                                     used by Linux 
<b>init</b>(1) 
*/
    /* The ut_session and ut_tv fields must be the same size when
       compiled 32- and 64-bit.  This allows data files and shared
       memory to be shared between 32- and 64-bit applications.  */
#if __WORDSIZE == 64 &amp;&amp; defined __WORDSIZE_COMPAT32
    int32_t ut_session;           /* Session ID (
<b>getsid</b>(2)),
                                     used for windowing */
    struct {
        int32_t tv_sec;           /* Seconds */
        int32_t tv_usec;          /* Microseconds */
    } ut_tv;                      /* Time entry was made */
#else
     long   ut_session;           /* Session ID */
     struct timeval ut_tv;        /* Time entry was made */
#endif
    int32_t ut_addr_v6[4];        /* Internet address of remote
                                     host; IPv4 address uses
                                     just ut_addr_v6[0] */
    char __unused[20];            /* Reserved for future use */
};
/* Backward compatibility hacks */
#define ut_name ut_user
#ifndef _NO_UT_TIME
#define ut_time ut_tv.tv_sec
#endif
#define ut_xtime ut_tv.tv_sec
#define ut_addr ut_addr_v6[0]
</pre><p>This structure gives the name of the special file associated with the user's terminal, the user's login name, and the time of login in the form of <b><a href="/docs/linux/man/2-time/">time</a></b>(2). String fields are terminated by a null byte ('\0') if they are shorter than the size of the field.</p>
<p>The first entries ever created result from <b><a href="/docs/linux/man/1-init/">init</a></b>(1) processing <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5). Before an entry is processed, though, <b><a href="/docs/linux/man/1-init/">init</a></b>(1) cleans up utmp by setting <i>ut_type</i> to <b>DEAD_PROCESS</b>, clearing <i>ut_user</i>, <i>ut_host</i>, and <i>ut_time</i> with null bytes for each record which <i>ut_type</i> is not <b>DEAD_PROCESS</b> or <b>RUN_LVL</b> and where no process with PID <i>ut_pid</i> exists. If no empty record with the needed <i>ut_id</i> can be found, <b><a href="/docs/linux/man/1-init/">init</a></b>(1) creates a new one. It sets <i>ut_id</i> from the inittab, <i>ut_pid</i> and <i>ut_time</i> to the current values, and <i>ut_type</i> to <b>INIT_PROCESS</b>.</p>
<p><b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8) (or <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)) locates the entry by the PID, changes <i>ut_type</i> to <b>LOGIN_PROCESS</b>, changes <i>ut_time</i>, sets <i>ut_line</i>, and waits for connection to be established. <b><a href="/docs/linux/man/1-login/">login</a></b>(1), after a user has been authenticated, changes <i>ut_type</i> to <b>USER_PROCESS</b>, changes <i>ut_time</i>, and sets <i>ut_host</i> and <i>ut_addr</i>. Depending on <b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8) (or <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)) and <b><a href="/docs/linux/man/1-login/">login</a></b>(1), records may be located by <i>ut_line</i> instead of the preferable <i>ut_pid</i>.</p>
<p>When <b><a href="/docs/linux/man/1-init/">init</a></b>(1) finds that a process has exited, it locates its utmp entry by <i>ut_pid</i>, sets <i>ut_type</i> to <b>DEAD_PROCESS</b>, and clears <i>ut_user</i>, <i>ut_host</i>, and <i>ut_time</i> with null bytes.</p>
<p><b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) and other terminal emulators directly create a <b>USER_PROCESS</b> record and generate the <i>ut_id</i> by using the string that suffix part of the terminal name (the characters following <i>/dev/</i>[pt]<i>ty</i>). If they find a <b>DEAD_PROCESS</b> for this ID, they recycle it, otherwise they create a new entry. If they can, they will mark it as <b>DEAD_PROCESS</b> on exiting and it is advised that they null <i>ut_line</i>, <i>ut_time</i>, <i>ut_user</i>, and <i>ut_host</i> as well.</p>
<p><b>telnetd</b>(8) sets up a <b>LOGIN_PROCESS</b> entry and leaves the rest to <b><a href="/docs/linux/man/1-login/">login</a></b>(1) as usual. After the telnet session ends, <b>telnetd</b>(8) cleans up utmp in the described way.</p>
<p>The <i>wtmp</i> file records all logins and logouts. Its format is exactly like <i>utmp</i> except that a null username indicates a logout on the associated terminal. Furthermore, the terminal name <b>~</b> with username <b>shutdown</b> or <b>reboot</b> indicates a system shutdown or reboot and the pair of terminal names <b>|</b>/<b>}</b> logs the old/new system time when <b><a href="/docs/linux/man/1-date/">date</a></b>(1) changes it. <i>wtmp</i> is maintained by <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-init/">init</a></b>(1), and some versions of <b><a href="/docs/linux/man/8-getty/">getty</a></b>(8) (e.g., <b><a href="/docs/linux/man/8-mingetty/">mingetty</a></b>(8) or <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)). None of these programs creates the file, so if it is removed, record-keeping is turned off.</p> <h2>FILES</h2>
<p><i>/var/run/utmp</i> <br/> <i>/var/log/wtmp</i></p> <h2>VERSIONS</h2>
<p>POSIX.1 does not specify a <i>utmp</i> structure, but rather one named <i>utmpx</i> (as part of the XSI extension), with specifications for the fields <i>ut_type</i>, <i>ut_pid</i>, <i>ut_line</i>, <i>ut_id</i>, <i>ut_user</i>, and <i>ut_tv</i>. POSIX.1 does not specify the lengths of the <i>ut_line</i> and <i>ut_user</i> fields.</p>
<p>Linux defines the <i>utmpx</i> structure to be the same as the <i>utmp</i> structure.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux utmp entries conform neither to v7/BSD nor to System V; they are a mix of the two.</p>
<p>v7/BSD has fewer fields; most importantly it lacks <i>ut_type</i>, which causes native v7/BSD-like programs to display (for example) dead or login entries. Further, there is no configuration file which allocates slots to sessions. BSD does so because it lacks <i>ut_id</i> fields.</p>
<p>In Linux (as in System V), the <i>ut_id</i> field of a record will never change once it has been set, which reserves that slot without needing a configuration file. Clearing <i>ut_id</i> may result in race conditions leading to corrupted utmp entries and potential security holes. Clearing the abovementioned fields by filling them with null bytes is not required by System V semantics, but makes it possible to run many programs which assume BSD semantics and which do not modify utmp. Linux uses the BSD conventions for line contents, as documented above.</p>
<p>System V has no <i>ut_host</i> or <i>ut_addr_v6</i> fields.</p> <h2>NOTES</h2>
<p>Unlike various other systems, where utmp logging can be disabled by removing the file, utmp must always exist on Linux. If you want to disable <b><a href="/docs/linux/man/1-who/">who</a></b>(1), then do not make utmp world readable.</p>
<p>The file format is machine-dependent, so it is recommended that it be processed only on the machine architecture where it was created.</p>
<p>Note that on <i>biarch</i> platforms, that is, systems which can run both 32-bit and 64-bit applications (x86-64, ppc64, s390x, etc.), <i>ut_tv</i> is the same size in 32-bit mode as in 64-bit mode. The same goes for <i>ut_session</i> and <i>ut_time</i> if they are present. This allows data files and shared memory to be shared between 32-bit and 64-bit applications. This is achieved by changing the type of <i>ut_session</i> to <i>int32_t</i>, and that of <i>ut_tv</i> to a struct with two <i>int32_t</i> fields <i>tv_sec</i> and <i>tv_usec</i>. Since <i>ut_tv</i> may not be the same as <i>struct timeval</i>, then instead of the call:</p>

<pre>gettimeofday((struct timeval *) &amp;ut.ut_tv, NULL);
</pre><p>the following method of setting this field is recommended:</p>

<pre>struct utmp ut;
struct timeval tv;
gettimeofday(&amp;tv, NULL);
ut.ut_tv.tv_sec = tv.tv_sec;
ut.ut_tv.tv_usec = tv.tv_usec;
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ac/">ac</a></b>(1), <b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/1-init/">init</a></b>(1), <b><a href="/docs/linux/man/1-last/">last</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-logname/">logname</a></b>(1), <b><a href="/docs/linux/man/1-lslogins/">lslogins</a></b>(1), <b><a href="/docs/linux/man/1-users/">users</a></b>(1), <b><a href="/docs/linux/man/1-utmpdump/">utmpdump</a></b>(1), <b><a href="/docs/linux/man/1-who/">who</a></b>(1), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), <b><a href="/docs/linux/man/3-getutmp/">getutmp</a></b>(3), <b><a href="/docs/linux/man/3-login/">login</a></b>(3), <b><a href="/docs/linux/man/3-logout/">logout</a></b>(3), <b><a href="/docs/linux/man/3-logwtmp/">logwtmp</a></b>(3), <b><a href="/docs/linux/man/3-updwtmp/">updwtmp</a></b>(3)</p>
