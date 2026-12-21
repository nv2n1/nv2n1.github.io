---

title: "sysinfo(2)"
name: "sysinfo"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sysinfo/"
description: "sysinfo – return system information"
---

<p>sysinfo – return system information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sysinfo.h&gt;
int sysinfo(struct sysinfo *info);</code></pre><h2>DESCRIPTION</h2>
<p><b>sysinfo</b>() returns certain statistics on memory and swap usage, as well as the load average.</p>
<p>Until Linux 2.3.16, <b>sysinfo</b>() returned information in the following structure:</p>

<pre>struct sysinfo {
    long uptime;             /* Seconds since boot */
    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */
    unsigned long totalram;  /* Total usable main memory size */
    unsigned long freeram;   /* Available memory size */
    unsigned long sharedram; /* Amount of shared memory */
    unsigned long bufferram; /* Memory used by buffers */
    unsigned long totalswap; /* Total swap space size */
    unsigned long freeswap;  /* Swap space still available */
    unsigned short procs;    /* Number of current processes */
    char _f[22];             /* Pads structure to 64 bytes */
};
</pre><p>In the above structure, the sizes of the memory and swap fields are given in bytes.</p>
<p>Since Linux 2.3.23 (i386) and Linux 2.3.48 (all architectures) the structure is:</p>

<pre>struct sysinfo {
    long uptime;             /* Seconds since boot */
    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */
    unsigned long totalram;  /* Total usable main memory size */
    unsigned long freeram;   /* Available memory size */
    unsigned long sharedram; /* Amount of shared memory */
    unsigned long bufferram; /* Memory used by buffers */
    unsigned long totalswap; /* Total swap space size */
    unsigned long freeswap;  /* Swap space still available */
    unsigned short procs;    /* Number of current processes */
    unsigned long totalhigh; /* Total high memory size */
    unsigned long freehigh;  /* Available high memory size */
    unsigned int mem_unit;   /* Memory unit size in bytes */
    char _f[20-2*sizeof(long)-sizeof(int)];
                             /* Padding to 64 bytes */
};
</pre><p>In the above structure, sizes of the memory and swap fields are given as multiples of <i>mem_unit</i> bytes.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sysinfo</b>() returns zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>info</i> is not a valid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 0.98.pl6.</p> <h2>NOTES</h2>
<p>All of the information provided by this system call is also available via <i>/proc/meminfo</i> and <i>/proc/loadavg</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
