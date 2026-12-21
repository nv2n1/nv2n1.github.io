---
title: "rtc(4)"
name: "rtc"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rtc/"
description: "rtc – real-time clock"
---

<p>rtc – real-time clock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/rtc.h&gt;
int ioctl(fd, RTC_request, param);</code></pre><h2>DESCRIPTION</h2>
<p>This is the interface to drivers for real-time clocks (RTCs).</p>
<p>Most computers have one or more hardware clocks which record the current &quot;wall clock&quot; time. These are called &quot;Real Time Clocks&quot; (RTCs). One of these usually has battery backup power so that it tracks the time even while the computer is turned off. RTCs often provide alarms and other interrupts.</p>
<p>All i386 PCs, and ACPI-based systems, have an RTC that is compatible with the Motorola MC146818 chip on the original PC/AT. Today such an RTC is usually integrated into the mainboard's chipset (south bridge), and uses a replaceable coin-sized backup battery.</p>
<p>Non-PC systems, such as embedded systems built around system-on-chip processors, use other implementations. They usually won't offer the same functionality as the RTC from a PC/AT.</p> <h3>RTC vs system clock</h3>
<p>RTCs should not be confused with the system clock, which is a software clock maintained by the kernel and used to implement <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2) and <b><a href="/docs/linux/man/2-time/">time</a></b>(2), as well as setting timestamps on files, and so on. The system clock reports seconds and microseconds since a start point, defined to be the POSIX Epoch: 1970-01-01 00:00:00 +0000 (UTC). (One common implementation counts timer interrupts, once per &quot;jiffy&quot;, at a frequency of 100, 250, or 1000 Hz.) That is, it is supposed to report wall clock time, which RTCs also do.</p>
<p>A key difference between an RTC and the system clock is that RTCs run even when the system is in a low power state (including &quot;off&quot;), and the system clock can't. Until it is initialized, the system clock can only report time since system boot, not since the POSIX Epoch. So at boot time, and after resuming from a system low power state, the system clock will often be set to the current wall clock time using an RTC. Systems without an RTC need to set the system clock using another clock, maybe across the network or by entering that data manually.</p> <h3>RTC functionality</h3>
<p>RTCs can be read and written with <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), or directly with the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) requests listed below.</p>
<p>Besides tracking the date and time, many RTCs can also generate interrupts</p>
<dl> 
<dt>•</dt> 
<dd>on every clock update (i.e., once per second);</dd> 
<dt>•</dt> 
<dd>at periodic intervals with a frequency that can be set to any power-of-2 multiple in the range 2 Hz to 8192 Hz;</dd> 
<dt>•</dt> 
<dd>on reaching a previously specified alarm time.</dd>
</dl>
<p>Each of those interrupt sources can be enabled or disabled separately. On many systems, the alarm interrupt can be configured as a system wakeup event, which can resume the system from a low power state such as Suspend-to-RAM (STR, called S3 in ACPI systems), Hibernation (called S4 in ACPI systems), or even &quot;off&quot; (called S5 in ACPI systems). On some systems, the battery backed RTC can't issue interrupts, but another one can.</p>
<p>The <i>/dev/rtc</i> (or <i>/dev/rtc0</i>, <i>/dev/rtc1</i>, etc.) device can be opened only once (until it is closed) and it is read-only. On <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-select/">select</a></b>(2) the calling process is blocked until the next interrupt from that RTC is received. Following the interrupt, the process can read a long integer, of which the least significant byte contains a bit mask encoding the types of interrupt that occurred, while the remaining 3 bytes contain the number of interrupts since the last <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</p> <h3>ioctl(2) interface</h3>
<p>The following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) requests are defined on file descriptors connected to RTC devices:</p>
<dl> 
<dt><b>RTC_RD_TIME</b></dt> 
<dd>Returns this RTC's time in the following structure:</dd>
<dd><pre>struct rtc_time {
    int tm_sec;
    int tm_min;
    int tm_hour;
    int tm_mday;
    int tm_mon;
    int tm_year;
    int tm_wday;     /* unused */
    int tm_yday;     /* unused */
    int tm_isdst;    /* unused */
};
    </pre> </dd> 
 
<dd>The fields in this structure have the same meaning and ranges as for the <i>tm</i> structure described in <b><a href="/docs/linux/man/3-gmtime/">gmtime</a></b>(3). A pointer to this structure should be passed as the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument.</dd></dl>
<dl> 
<dt><b>RTC_SET_TIME</b></dt> 
<dd>Sets this RTC's time to the time specified by the <i>rtc_time</i> structure pointed to by the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument. To set the RTC's time the process must be privileged (i.e., have the <b>CAP_SYS_TIME</b> capability).</dd> 
<dt><b>RTC_ALM_READ</b></dt> 
 
<dt><b>RTC_ALM_SET</b></dt> 
<dd>Read and set the alarm time, for RTCs that support alarms. The alarm interrupt must be separately enabled or disabled using the <b>RTC_AIE_ON</b>, <b>RTC_AIE_OFF</b> requests. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is a pointer to an <i>rtc_time</i> structure. Only the <i>tm_sec</i>, <i>tm_min</i>, and <i>tm_hour</i> fields of this structure are used.</dd> 
<dt><b>RTC_IRQP_READ</b></dt> 
 
<dt><b>RTC_IRQP_SET</b></dt> 
<dd>Read and set the frequency for periodic interrupts, for RTCs that support periodic interrupts. The periodic interrupt must be separately enabled or disabled using the <b>RTC_PIE_ON</b>, <b>RTC_PIE_OFF</b> requests. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is an <i>unsigned long *</i> or an <i>unsigned long</i>, respectively. The value is the frequency in interrupts per second. The set of allowable frequencies is the multiples of two in the range 2 to 8192. Only a privileged process (i.e., one having the <b>CAP_SYS_RESOURCE</b> capability) can set frequencies above the value specified in <i>/proc/sys/dev/rtc/max-user-freq</i>. (This file contains the value 64 by default.)</dd> 
<dt><b>RTC_AIE_ON</b></dt> 
 
<dt><b>RTC_AIE_OFF</b></dt> 
<dd>Enable or disable the alarm interrupt, for RTCs that support alarms. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is ignored.</dd> 
<dt><b>RTC_UIE_ON</b></dt> 
 
<dt><b>RTC_UIE_OFF</b></dt> 
<dd>Enable or disable the interrupt on every clock update, for RTCs that support this once-per-second interrupt. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is ignored.</dd> 
<dt><b>RTC_PIE_ON</b></dt> 
 
<dt><b>RTC_PIE_OFF</b></dt> 
<dd>Enable or disable the periodic interrupt, for RTCs that support these periodic interrupts. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is ignored. Only a privileged process (i.e., one having the <b>CAP_SYS_RESOURCE</b> capability) can enable the periodic interrupt if the frequency is currently set above the value specified in <i>/proc/sys/dev/rtc/max-user-freq</i>.</dd> 
<dt><b>RTC_EPOCH_READ</b></dt> 
 
<dt><b>RTC_EPOCH_SET</b></dt> 
<dd>Many RTCs encode the year in an 8-bit register which is either interpreted as an 8-bit binary number or as a BCD number. In both cases, the number is interpreted relative to this RTC's Epoch. The RTC's Epoch is initialized to 1900 on most systems but on Alpha and MIPS it might also be initialized to 1952, 1980, or 2000, depending on the value of an RTC register for the year. With some RTCs, these operations can be used to read or to set the RTC's Epoch, respectively. The third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument is an <i>unsigned long *</i> or an <i>unsigned long</i>, respectively, and the value returned (or assigned) is the Epoch. To set the RTC's Epoch the process must be privileged (i.e., have the <b>CAP_SYS_TIME</b> capability).</dd> 
<dt><b>RTC_WKALM_RD</b></dt> 
 
<dt><b>RTC_WKALM_SET</b></dt> 
<dd>Some RTCs support a more powerful alarm interface, using these ioctls to read or write the RTC's alarm time (respectively) with this structure:</dd>
</dl>

<pre>struct rtc_wkalrm {
    unsigned char enabled;
    unsigned char pending;
    struct rtc_time time;
};
</pre>
<dl> 
 
<dd>The <i>enabled</i> flag is used to enable or disable the alarm interrupt, or to read its current status; when using these calls, <b>RTC_AIE_ON</b> and <b>RTC_AIE_OFF</b> are not used. The <i>pending</i> flag is used by <b>RTC_WKALM_RD</b> to report a pending interrupt (so it's mostly useless on Linux, except when talking to the RTC managed by EFI firmware). The <i>time</i> field is as used with <b>RTC_ALM_READ</b> and <b>RTC_ALM_SET</b> except that the <i>tm_mday</i>, <i>tm_mon</i>, and <i>tm_year</i> fields are also valid. A pointer to this structure should be passed as the third <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) argument.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/rtc</i></dt> 
 
<dt><i>/dev/rtc0</i></dt> 
 
<dt><i>/dev/rtc1</i></dt> 
 
<dt>...</dt> 
<dd>RTC special character device files.</dd> 
<dt><i>/proc/driver/rtc</i></dt> 
<dd>status of the (first) RTC.</dd>
</dl> <h2>NOTES</h2>
<p>When the kernel's system time is synchronized with an external reference using <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2) it will update a designated RTC periodically every 11 minutes. To do so, the kernel has to briefly turn off periodic interrupts; this might affect programs using that RTC.</p>
<p>An RTC's Epoch has nothing to do with the POSIX Epoch which is used only for the system clock.</p>
<p>If the year according to the RTC's Epoch and the year register is less than 1970 it is assumed to be 100 years later, that is, between 2000 and 2069.</p>
<p>Some RTCs support &quot;wildcard&quot; values in alarm fields, to support scenarios like periodic alarms at fifteen minutes after every hour, or on the first day of each month. Such usage is nonportable; portable user-space code expects only a single alarm interrupt, and will either disable or reinitialize the alarm after receiving it.</p>
<p>Some RTCs support periodic interrupts with periods that are multiples of a second rather than fractions of a second; multiple alarms; programmable output clock signals; nonvolatile memory; and other hardware capabilities that are not currently exposed by this API.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/2-stime/">stime</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-gmtime/">gmtime</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p>
<p><i>Documentation/rtc.rst</i> in the Linux kernel source tree</p>
