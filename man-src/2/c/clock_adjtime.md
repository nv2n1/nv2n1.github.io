---

title: "clock_adjtime(2)"
name: "clock_adjtime"
section: "2"
letter: "c"
url: "/docs/linux/man/2-clock_adjtime/"
description: "adjtimex, clock_adjtime, ntp_adjtime – tune kernel clock"
---

<p>adjtimex, clock_adjtime, ntp_adjtime – tune kernel clock</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timex.h&gt;
int adjtimex(struct timex *buf);
int clock_adjtime(clockid_t clk_id, struct timex *buf);
int ntp_adjtime(struct timex *buf);</code></pre><h2>DESCRIPTION</h2>
<p>Linux uses David L. Mills' clock adjustment algorithm (see RFC 5905). The system call <b>adjtimex</b>() reads and optionally sets adjustment parameters for this algorithm. It takes a pointer to a <i>timex</i> structure, updates kernel parameters from (selected) field values, and returns the same structure updated with the current kernel values. This structure is declared as follows:</p>

<pre>struct timex {
    int  modes;      /* Mode selector */
    long offset;     /* Time offset; nanoseconds, if STA_NANO
                        status flag is set, otherwise
                        microseconds */
    long freq;       /* Frequency offset; see NOTES for units */
    long maxerror;   /* Maximum error (microseconds) */
    long esterror;   /* Estimated error (microseconds) */
    int  status;     /* Clock command/status */
    long constant;   /* PLL (phase-locked loop) time constant */
    long precision;  /* Clock precision
                        (microseconds, read-only) */
    long tolerance;  /* Clock frequency tolerance (read-only);
                        see NOTES for units */
    struct timeval time;
                     /* Current time (read-only, except for
                        ADJ_SETOFFSET); upon return, time.tv_usec
                        contains nanoseconds, if STA_NANO status
                        flag is set, otherwise microseconds */
    long tick;       /* Microseconds between clock ticks */
    long ppsfreq;    /* PPS (pulse per second) frequency
                        (read-only); see NOTES for units */
    long jitter;     /* PPS jitter (read-only); nanoseconds, if
                        STA_NANO status flag is set, otherwise
                        microseconds */
    int  shift;      /* PPS interval duration
                        (seconds, read-only) */
    long stabil;     /* PPS stability (read-only);
                        see NOTES for units */
    long jitcnt;     /* PPS count of jitter limit exceeded
                        events (read-only) */
    long calcnt;     /* PPS count of calibration intervals
                        (read-only) */
    long errcnt;     /* PPS count of calibration errors
                        (read-only) */
    long stbcnt;     /* PPS count of stability limit exceeded
                        events (read-only) */
    int tai;         /* TAI offset, as set by previous ADJ_TAI
                        operation (seconds, read-only,
                        since Linux 2.6.26) */
    /* Further padding bytes to allow for future expansion */
};
</pre><p>The <i>modes</i> field determines which parameters, if any, to set. (As described later in this page, the constants used for <b>ntp_adjtime</b>() are equivalent but differently named.) It is a bit mask containing a bitwise OR combination of zero or more of the following bits:</p>
<dl> 
<dt><b>ADJ_OFFSET</b></dt> 
<dd>Set time offset from <i>buf.offset</i>. Since Linux 2.6.26, the supplied value is clamped to the range (-0.5s, +0.5s). In older kernels, an <b>EINVAL</b> error occurs if the supplied value is out of range.</dd> 
<dt><b>ADJ_FREQUENCY</b></dt> 
<dd>Set frequency offset from <i>buf.freq</i>. Since Linux 2.6.26, the supplied value is clamped to the range (-32768000, +32768000). In older kernels, an <b>EINVAL</b> error occurs if the supplied value is out of range.</dd> 
<dt><b>ADJ_MAXERROR</b></dt> 
<dd>Set maximum time error from <i>buf.maxerror</i>.</dd> 
<dt><b>ADJ_ESTERROR</b></dt> 
<dd>Set estimated time error from <i>buf.esterror</i>.</dd> 
<dt><b>ADJ_STATUS</b></dt> 
<dd>Set clock status bits from <i>buf.status</i>. A description of these bits is provided below.</dd> 
<dt><b>ADJ_TIMECONST</b></dt> 
<dd>Set PLL time constant from <i>buf.constant</i>. If the <b>STA_NANO</b> status flag (see below) is clear, the kernel adds 4 to this value.</dd> 
<dt><b>ADJ_SETOFFSET</b> (since Linux 2.6.39)</dt> 
<dd>Add <i>buf.time</i> to the current time. If <i>buf.status</i> includes the <b>ADJ_NANO</b> flag, then <i>buf.time.tv_usec</i> is interpreted as a nanosecond value; otherwise it is interpreted as microseconds.</dd>
<dd>The value of <i>buf.time</i> is the sum of its two fields, but the field <i>buf.time.tv_usec</i> must always be nonnegative. The following example shows how to normalize a <i>timeval</i> with nanosecond resolution.</dd> 
 
<dd><pre>while (buf.time.tv_usec &lt; 0) {
    buf.time.tv_sec  -= 1;
    buf.time.tv_usec += 1000000000;
}
    </pre> </dd></dl>
<dl> 
<dt><b>ADJ_MICRO</b> (since Linux 2.6.26)</dt> 
<dd>Select microsecond resolution.</dd> 
<dt><b>ADJ_NANO</b> (since Linux 2.6.26)</dt> 
<dd>Select nanosecond resolution. Only one of <b>ADJ_MICRO</b> and <b>ADJ_NANO</b> should be specified.</dd> 
<dt><b>ADJ_TAI</b> (since Linux 2.6.26)</dt> 
<dd>Set TAI (Atomic International Time) offset from <i>buf.constant</i>.</dd>
<dd><b>ADJ_TAI</b> should not be used in conjunction with <b>ADJ_TIMECONST</b>, since the latter mode also employs the <i>buf.constant</i> field.</dd> 
 
<dd>For a complete explanation of TAI and the difference between TAI and UTC, see <a href="http://www.bipm.org/en/bipm/tai/tai.html"><i>BIPM</i></a></dd></dl>
<dl> 
<dt><b>ADJ_TICK</b></dt> 
<dd>Set tick value from <i>buf.tick</i>.</dd>
</dl>
<p>Alternatively, <i>modes</i> can be specified as either of the following (multibit mask) values, in which case other bits should not be specified in <i>modes</i>:</p>
<dl> 
<dt><b>ADJ_OFFSET_SINGLESHOT</b></dt> 
<dd>Old-fashioned <b><a href="/docs/linux/man/3-adjtime/">adjtime</a></b>(3): (gradually) adjust time by value specified in <i>buf.offset</i>, which specifies an adjustment in microseconds.</dd> 
<dt><b>ADJ_OFFSET_SS_READ</b> (functional since Linux 2.6.28)</dt> 
<dd>Return (in <i>buf.offset</i>) the remaining amount of time to be adjusted after an earlier <b>ADJ_OFFSET_SINGLESHOT</b> operation. This feature was added in Linux 2.6.24, but did not work correctly until Linux 2.6.28.</dd>
</dl>
<p>Ordinary users are restricted to a value of either 0 or <b>ADJ_OFFSET_SS_READ</b> for <i>modes</i>. Only the superuser may set any parameters.</p>
<p>The <i>buf.status</i> field is a bit mask that is used to set and/or retrieve status bits associated with the NTP implementation. Some bits in the mask are both readable and settable, while others are read-only.</p>
<dl> 
<dt><b>STA_PLL</b> (read-write)</dt> 
<dd>Enable phase-locked loop (PLL) updates via <b>ADJ_OFFSET</b>.</dd> 
<dt><b>STA_PPSFREQ</b> (read-write)</dt> 
<dd>Enable PPS (pulse-per-second) frequency discipline.</dd> 
<dt><b>STA_PPSTIME</b> (read-write)</dt> 
<dd>Enable PPS time discipline.</dd> 
<dt><b>STA_FLL</b> (read-write)</dt> 
<dd>Select frequency-locked loop (FLL) mode.</dd> 
<dt><b>STA_INS</b> (read-write)</dt> 
<dd>Insert a leap second after the last second of the UTC day, thus extending the last minute of the day by one second. Leap-second insertion will occur each day, so long as this flag remains set.</dd> 
<dt><b>STA_DEL</b> (read-write)</dt> 
<dd>Delete a leap second at the last second of the UTC day. Leap second deletion will occur each day, so long as this flag remains set.</dd> 
<dt><b>STA_UNSYNC</b> (read-write)</dt> 
<dd>Clock unsynchronized.</dd> 
<dt><b>STA_FREQHOLD</b> (read-write)</dt> 
<dd>Hold frequency. Normally adjustments made via <b>ADJ_OFFSET</b> result in dampened frequency adjustments also being made. So a single call corrects the current offset, but as offsets in the same direction are made repeatedly, the small frequency adjustments will accumulate to fix the long-term skew.</dd>
<dd>This flag prevents the small frequency adjustment from being made when correcting for an <b>ADJ_OFFSET</b> value.</dd></dl>
<dl> 
<dt><b>STA_PPSSIGNAL</b> (read-only)</dt> 
<dd>A valid PPS (pulse-per-second) signal is present.</dd> 
<dt><b>STA_PPSJITTER</b> (read-only)</dt> 
<dd>PPS signal jitter exceeded.</dd> 
<dt><b>STA_PPSWANDER</b> (read-only)</dt> 
<dd>PPS signal wander exceeded.</dd> 
<dt><b>STA_PPSERROR</b> (read-only)</dt> 
<dd>PPS signal calibration error.</dd> 
<dt><b>STA_CLOCKERR</b> (read-only)</dt> 
<dd>Clock hardware fault.</dd> 
<dt><b>STA_NANO</b> (read-only; since Linux 2.6.26)</dt> 
<dd>Resolution (0 = microsecond, 1 = nanoseconds). Set via <b>ADJ_NANO</b>, cleared via <b>ADJ_MICRO</b>.</dd> 
<dt><b>STA_MODE</b> (since Linux 2.6.26)</dt> 
<dd>Mode (0 = Phase Locked Loop, 1 = Frequency Locked Loop).</dd> 
<dt><b>STA_CLK</b> (read-only; since Linux 2.6.26)</dt> 
<dd>Clock source (0 = A, 1 = B); currently unused.</dd>
</dl>
<p>Attempts to set read-only <i>status</i> bits are silently ignored.</p> <h3>clock_adjtime ()</h3>
<p>The <b>clock_adjtime</b>() system call (added in Linux 2.6.39) behaves like <b>adjtimex</b>() but takes an additional <i>clk_id</i> argument to specify the particular clock on which to act.</p> <h3>ntp_adjtime ()</h3>
<p>The <b>ntp_adjtime</b>() library function (described in the NTP &quot;Kernel Application Program API&quot;, KAPI) is a more portable interface for performing the same task as <b>adjtimex</b>(). Other than the following points, it is identical to <b>adjtimex</b>():</p>
<dl> 
<dt>•</dt> 
<dd>The constants used in <i>modes</i> are prefixed with &quot;MOD_&quot; rather than &quot;ADJ_&quot;, and have the same suffixes (thus, <b>MOD_OFFSET</b>, <b>MOD_FREQUENCY</b>, and so on), other than the exceptions noted in the following points.</dd> 
<dt>•</dt> 
<dd><b>MOD_CLKA</b> is the synonym for <b>ADJ_OFFSET_SINGLESHOT</b>.</dd> 
<dt>•</dt> 
<dd><b>MOD_CLKB</b> is the synonym for <b>ADJ_TICK</b>.</dd> 
<dt>•</dt> 
<dd>The is no synonym for <b>ADJ_OFFSET_SS_READ</b>, which is not described in the KAPI.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>adjtimex</b>() and <b>ntp_adjtime</b>() return the clock state; that is, one of the following values:</p>
<dl> 
<dt><b>TIME_OK</b></dt> 
<dd>Clock synchronized, no leap second adjustment pending.</dd> 
<dt><b>TIME_INS</b></dt> 
<dd>Indicates that a leap second will be added at the end of the UTC day.</dd> 
<dt><b>TIME_DEL</b></dt> 
<dd>Indicates that a leap second will be deleted at the end of the UTC day.</dd> 
<dt><b>TIME_OOP</b></dt> 
<dd>Insertion of a leap second is in progress.</dd> 
<dt><b>TIME_WAIT</b></dt> 
<dd>A leap-second insertion or deletion has been completed. This value will be returned until the next <b>ADJ_STATUS</b> operation clears the <b>STA_INS</b> and <b>STA_DEL</b> flags.</dd> 
<dt><b>TIME_ERROR</b></dt> 
<dd>The system clock is not synchronized to a reliable server. This value is returned when any of the following holds true:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Either <b>STA_UNSYNC</b> or <b>STA_CLOCKERR</b> is set.</dd> 
<dt>•</dt> 
<dd><b>STA_PPSSIGNAL</b> is clear and either <b>STA_PPSFREQ</b> or <b>STA_PPSTIME</b> is set.</dd> 
<dt>•</dt> 
<dd><b>STA_PPSTIME</b> and <b>STA_PPSJITTER</b> are both set.</dd> 
<dt>•</dt> 
<dd><b>STA_PPSFREQ</b> is set and either <b>STA_PPSWANDER</b> or <b>STA_PPSJITTER</b> is set.</dd>
<dd>The symbolic name <b>TIME_BAD</b> is a synonym for <b>TIME_ERROR</b>, provided for backward compatibility.</dd></dl>
<p>Note that starting with Linux 3.4, the call operates asynchronously and the return value usually will not reflect a state change caused by the call itself.</p>
<p>On failure, these calls return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>buf</i> does not point to writable memory.</dd> 
<dt><b>EINVAL</b> (before Linux 2.6.26)</dt> 
<dd>An attempt was made to set <i>buf.freq</i> to a value outside the range (-33554432, +33554432).</dd> 
<dt><b>EINVAL</b> (before Linux 2.6.26)</dt> 
<dd>An attempt was made to set <i>buf.offset</i> to a value outside the permitted range. Before Linux 2.0, the permitted range was (-131072, +131072). From Linux 2.0 onwards, the permitted range was (-512000, +512000).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An attempt was made to set <i>buf.status</i> to a value other than those listed above.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>clk_id</i> given to <b>clock_adjtime</b>() is invalid for one of two reasons. Either the System-V style hard-coded positive clock ID value is out of range, or the dynamic <i>clk_id</i> does not refer to a valid instance of a clock object. See <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for a discussion of dynamic clocks.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An attempt was made to set <i>buf.tick</i> to a value outside the range 900000/<b>HZ</b> to 1100000/<b>HZ</b>, where <b>HZ</b> is the system timer interrupt frequency.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The hot-pluggable device (like USB for example) represented by a dynamic <i>clk_id</i> has disappeared after its character device was opened. See <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for a discussion of dynamic clocks.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The given <i>clk_id</i> does not support adjustment.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>buf.modes</i> is neither 0 nor <b>ADJ_OFFSET_SS_READ</b>, and the caller does not have sufficient privilege. Under Linux, the <b>CAP_SYS_TIME</b> capability is required.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ntp_adjtime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>adjtimex</b>()</dt> 
 
<dt><b>clock_adjtime</b>()</dt> 
<dd>Linux.</dd>
</dl>
<p>The preferred API for the NTP daemon is <b>ntp_adjtime</b>().</p> <h2>NOTES</h2>
<p>In struct <i>timex</i>, <i>freq</i>, <i>ppsfreq</i>, and <i>stabil</i> are ppm (parts per million) with a 16-bit fractional part, which means that a value of 1 in one of those fields actually means 2^-16 ppm, and 2^16=65536 is 1 ppm. This is the case for both input values (in the case of <i>freq</i>) and output values.</p>
<p>The leap-second processing triggered by <b>STA_INS</b> and <b>STA_DEL</b> is done by the kernel in timer context. Thus, it will take one tick into the second for the leap second to be inserted or deleted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2), <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/3-adjtime/">adjtime</a></b>(3), <b><a href="/docs/linux/man/3-ntp_gettime/">ntp_gettime</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/8-adjtimex/">adjtimex</a></b>(8), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p>
<p><a href="http://www.slac.stanford.edu/comp/unix/package/rtems/src/ssrlApps/ntpNanoclock/api.htm">NTP &quot;Kernel Application Program Interface&quot;</a></p>
