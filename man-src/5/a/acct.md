---
title: "acct(5)"
name: "acct"
section: "5"
letter: "a"
url: "/docs/linux/man/5-acct/"
description: "acct – process accounting file"
---

<p>acct – process accounting file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/acct.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>If the kernel is built with the process accounting option enabled (<b>CONFIG_BSD_PROCESS_ACCT</b>), then calling <b><a href="/docs/linux/man/2-acct/">acct</a></b>(2) starts process accounting, for example:</p>
<p> <br/> acct(&quot;/var/log/pacct&quot;); <br/>
</p>
<p>When process accounting is enabled, the kernel writes a record to the accounting file as each process on the system terminates. This record contains information about the terminated process, and is defined in <i>&lt;sys/acct.h&gt;</i> as follows:</p>

<pre>#define ACCT_COMM 16
typedef u_int16_t comp_t;
struct acct {
    char ac_flag;           /* Accounting flags */
    u_int16_t ac_uid;       /* Accounting user ID */
    u_int16_t ac_gid;       /* Accounting group ID */
    u_int16_t ac_tty;       /* Controlling terminal */
    u_int32_t ac_btime;     /* Process creation time
                               (seconds since the Epoch) */
    comp_t    ac_utime;     /* User CPU time */
    comp_t    ac_stime;     /* System CPU time */
    comp_t    ac_etime;     /* Elapsed time */
    comp_t    ac_mem;       /* Average memory usage (kB) */
    comp_t    ac_io;        /* Characters transferred (unused) */
    comp_t    ac_rw;        /* Blocks read or written (unused) */
    comp_t    ac_minflt;    /* Minor page faults */
    comp_t    ac_majflt;    /* Major page faults */
    comp_t    ac_swaps;     /* Number of swaps (unused) */
    u_int32_t ac_exitcode;  /* Process termination status
                               (see wait(2)) */
    char      ac_comm[ACCT_COMM+1];
                            /* Command name (basename of last
                               executed command; null-terminated) */
    char      ac_pad[<i>X</i>];    /* padding bytes */
};
enum {          /* Bits that may be set in ac_flag field */
    AFORK = 0x01,           /* Has executed fork, but no exec */
    ASU   = 0x02,           /* Used superuser privileges */
    ACORE = 0x08,           /* Dumped core */
    AXSIG = 0x10            /* Killed by a signal */
};
</pre><p>The <i>comp_t</i> data type is a floating-point value consisting of a 3-bit, base-8 exponent, and a 13-bit mantissa. A value, <i>c</i>, of this type can be converted to a (long) integer as follows:</p>

<pre>    v = (c &amp; 0x1fff) &lt;&lt; (((c &gt;&gt; 13) &amp; 0x7) * 3);</pre>
<p>The <i>ac_utime</i>, <i>ac_stime</i>, and <i>ac_etime</i> fields measure time in &quot;clock ticks&quot;; divide these values by <i>sysconf(_SC_CLK_TCK)</i> to convert them to seconds.</p> <h3>Version 3 accounting file format</h3>
<p>Since Linux 2.6.8, an optional alternative version of the accounting file can be produced if the <b>CONFIG_BSD_PROCESS_ACCT_V3</b> option is set when building the kernel. With this option is set, the records written to the accounting file contain additional fields, and the width of <i>c_uid</i> and <i>ac_gid</i> fields is widened from 16 to 32 bits (in line with the increased size of UID and GIDs in Linux 2.4 and later). The records are defined as follows:</p>

<pre>struct acct_v3 {
    char      ac_flag;      /* Flags */
    char      ac_version;   /* Always set to ACCT_VERSION (3) */
    u_int16_t ac_tty;       /* Controlling terminal */
    u_int32_t ac_exitcode;  /* Process termination status */
    u_int32_t ac_uid;       /* Real user ID */
    u_int32_t ac_gid;       /* Real group ID */
    u_int32_t ac_pid;       /* Process ID */
    u_int32_t ac_ppid;      /* Parent process ID */
    u_int32_t ac_btime;     /* Process creation time */
    float     ac_etime;     /* Elapsed time */
    comp_t    ac_utime;     /* User CPU time */
    comp_t    ac_stime;     /* System time */
    comp_t    ac_mem;       /* Average memory usage (kB) */
    comp_t    ac_io;        /* Characters transferred (unused) */
    comp_t    ac_rw;        /* Blocks read or written
                               (unused) */
    comp_t    ac_minflt;    /* Minor page faults */
    comp_t    ac_majflt;    /* Major page faults */
    comp_t    ac_swaps;     /* Number of swaps (unused) */
    char      ac_comm[ACCT_COMM]; /* Command name */
};
</pre><h2>VERSIONS</h2>
<p>Although it is present on most systems, it is not standardized, and the details vary somewhat between systems.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.6.</p>
<p>Process accounting originated on BSD.</p> <h2>NOTES</h2>
<p>Records in the accounting file are ordered by termination time of the process.</p>
<p>Up to and including Linux 2.6.9, a separate accounting record is written for each thread created using the NPTL threading library; since Linux 2.6.10, a single accounting record is written for the entire process on termination of the last thread in the process.</p>
<p>The <i>/proc/sys/kernel/acct</i> file, described in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), defines settings that control the behavior of process accounting when disk space runs low.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lastcomm/">lastcomm</a></b>(1), <b><a href="/docs/linux/man/2-acct/">acct</a></b>(2), <b><a href="/docs/linux/man/8-accton/">accton</a></b>(8), <b><a href="/docs/linux/man/8-sa/">sa</a></b>(8)</p>
