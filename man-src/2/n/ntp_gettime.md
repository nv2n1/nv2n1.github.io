---
title: "ntp_gettime(2)"
name: "ntp_gettime"
section: "2"
letter: "n"
url: "/docs/linux/man/2-ntp_gettime/"
description: "ntp_adjtime, ntp_gettime – Network Time Protocol (NTP) daemon interface system calls"
---

<p><code>ntp_adjtime</code>, <code>ntp_gettime</code> – Network Time Protocol (NTP) daemon interface system calls</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timex.h&gt;
int
ntp_adjtime(struct timex *);
int
ntp_gettime(struct ntptimeval *);</code></pre><h2>DESCRIPTION</h2>
<p>The two system calls <code>ntp_adjtime</code>() and <code>ntp_gettime</code>() are the kernel interface to the Network Time Protocol (NTP) daemon <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8).</p>
<p>The <code>ntp_adjtime</code>() function is used by the NTP daemon to adjust the system clock to an externally derived time. The time offset and related variables which are set by <code>ntp_adjtime</code>() are used by <code>hardclock</code>() to adjust the phase and frequency of the phase- or frequency-lock loop (PLL resp. FLL) which controls the system clock.</p>
<p>The <code>ntp_gettime</code>() function provides the time, maximum error (sync distance) and estimated error (dispersion) to client user application programs.</p>
<p>In the following, all variables that refer PPS are only relevant if the <i>PPS_SYNC</i> option is enabled in the kernel.</p>
<p><code>ntp_adjtime</code>() has as argument a <var>struct timex *</var> of the following form:</p> <pre>struct timex {
	unsigned int modes;	/* clock mode bits (wo) */
	long offset;		/* time offset (us) (rw) */
	long freq;		/* frequency offset (scaled ppm) (rw) */
	long maxerror;		/* maximum error (us) (rw) */
	long esterror;		/* estimated error (us) (rw) */
	int status;		/* clock status bits (rw) */
	long constant;		/* pll time constant (rw) */
	long precision;		/* clock precision (us) (ro) */
	long tolerance;		/* clock frequency tolerance (scaled
				 * ppm) (ro) */
	/*
	 * The following read-only structure members are implemented
	 * only if the PPS signal discipline is configured in the
	 * kernel.
	 */
	long ppsfreq;		/* pps frequency (scaled ppm) (ro) */
	long jitter;		/* pps jitter (us) (ro) */
	int shift;		/* interval duration (s) (shift) (ro) */
	long stabil;		/* pps stability (scaled ppm) (ro) */
	long jitcnt;		/* jitter limit exceeded (ro) */
	long calcnt;		/* calibration intervals (ro) */
	long errcnt;		/* calibration errors (ro) */
	long stbcnt;		/* stability limit exceeded (ro) */
};</pre> <p>The members of this struct have the following meanings when used as argument for <code>ntp_adjtime</code>():</p>
<dl> 
<dt><var>modes</var></dt> 
<dd>Defines what settings should be changed with the current <code>ntp_adjtime</code>() call (write-only). Bitwise OR of the following: <dl> 
<dt>MOD_OFFSET</dt> 
<dd>set time offset</dd> 
<dt>MOD_FREQUENCY</dt> 
<dd>set frequency offset</dd> 
<dt>MOD_MAXERROR</dt> 
<dd>set maximum time error</dd> 
<dt>MOD_ESTERROR</dt> 
<dd>set estimated time error</dd> 
<dt>MOD_STATUS</dt> 
<dd>set clock status bits</dd> 
<dt>MOD_TIMECONST</dt> 
<dd>set PLL time constant</dd> 
<dt>MOD_CLKA</dt> 
<dd>set clock A</dd> 
<dt>MOD_CLKB</dt> 
<dd>set clock B</dd> </dl> </dd> 
<dt><var>offset</var></dt> 
<dd>Time offset (in microseconds), used by the PLL/FLL to adjust the system time in small increments (read-write).</dd> 
<dt><var>freq</var></dt> 
<dd>Frequency offset (scaled ppm) (read-write).</dd> 
<dt><var>maxerror</var></dt> 
<dd>Maximum error (in microseconds). Initialized by an <code>ntp_adjtime</code>() call, and increased by the kernel once each second to reflect the maximum error bound growth (read-write).</dd> 
<dt><var>esterror</var></dt> 
<dd>Estimated error (in microseconds). Set and read by <code>ntp_adjtime</code>(), but unused by the kernel (read-write).</dd> 
<dt><var>status</var></dt> 
<dd>System clock status bits (read-write). Bitwise OR of the following: <dl> 
<dt>STA_PLL</dt> 
<dd>Enable PLL updates (read-write).</dd> 
<dt>STA_PPSFREQ</dt> 
<dd>Enable PPS freq discipline (read-write).</dd> 
<dt>STA_PPSTIME</dt> 
<dd>Enable PPS time discipline (read-write).</dd> 
<dt>STA_FLL</dt> 
<dd>Select frequency-lock mode (read-write).</dd> 
<dt>STA_INS</dt> 
<dd>Insert leap (read-write).</dd> 
<dt>STA_DEL</dt> 
<dd>Delete leap (read-write).</dd> 
<dt>STA_UNSYNC</dt> 
<dd>Clock unsynchronized (read-write).</dd> 
<dt>STA_FREQHOLD</dt> 
<dd>Hold frequency (read-write).</dd> 
<dt>STA_PPSSIGNAL</dt> 
<dd>PPS signal present (read-only).</dd> 
<dt>STA_PPSJITTER</dt> 
<dd>PPS signal jitter exceeded (read-only).</dd> 
<dt>STA_PPSWANDER</dt> 
<dd>PPS signal wander exceeded (read-only).</dd> 
<dt>STA_PPSERROR</dt> 
<dd>PPS signal calibration error (read-only).</dd> 
<dt>STA_CLOCKERR</dt> 
<dd>Clock hardware fault (read-only).</dd> </dl> </dd> 
<dt><var>constant</var></dt> 
<dd>PLL time constant, determines the bandwidth, or “stiffness”, of the PLL (read-write).</dd> 
<dt><var>precision</var></dt> 
<dd>Clock precision (in microseconds). In most cases the same as the kernel tick variable (see hz(9)). If a precision clock counter or external time-keeping signal is available, it could be much lower (and depend on the state of the signal) (read-only).</dd> 
<dt><var>tolerance</var></dt> 
<dd>Maximum frequency error, or tolerance of the CPU clock oscillator (scaled ppm). Ordinarily a property of the architecture, but could change under the influence of external time-keeping signals (read-only).</dd> 
<dt><var>ppsfreq</var></dt> 
<dd>PPS frequency offset produced by the frequency median filter (scaled ppm) (read-only).</dd> 
<dt><var>jitter</var></dt> 
<dd>PPS jitter measured by the time median filter in microseconds (read-only).</dd> 
<dt><var>shift</var></dt> 
<dd>Logarithm to base 2 of the interval duration in seconds (PPS, read-only).</dd> 
<dt><var>stabil</var></dt> 
<dd>PPS stability (scaled ppm); dispersion (wander) measured by the frequency median filter (read-only).</dd> 
<dt><var>jitcnt</var></dt> 
<dd>Number of seconds that have been discarded because the jitter measured by the time median filter exceeded the limit <i>MAXTIME</i> (PPS, read-only).</dd> 
<dt><var>calcnt</var></dt> 
<dd>Count of calibration intervals (PPS, read-only).</dd> 
<dt><var>errcnt</var></dt> 
<dd>Number of calibration intervals that have been discarded because the wander exceeded the limit <i>MAXFREQ</i> or where the calibration interval jitter exceeded two ticks (PPS, read-only).</dd> 
<dt><var>stbcnt</var></dt> 
<dd>Number of calibration intervals that have been discarded because the frequency wander exceeded the limit <i>MAXFREQ</i>/4 (PPS, read-only).</dd>
</dl><p>After the <code>ntp_adjtime</code>() call, the <var>struct timex *</var> structure contains the current values of the corresponding variables.</p><p><code>ntp_gettime</code>() has as argument a <var>struct ntptimeval *</var> with the following members:</p> <pre>struct ntptimeval {
	struct timeval time;	/* current time (ro) */
	long maxerror;		/* maximum error (us) (ro) */
	long esterror;		/* estimated error (us) (ro) */
};</pre> <p>These have the following meaning:</p>
<dl> 
<dt><var>time</var></dt> 
<dd>Current time (read-only).</dd> 
<dt><var>maxerror</var></dt> 
<dd>Maximum error in microseconds (read-only).</dd> 
<dt><var>esterror</var></dt> 
<dd>Estimated error in microseconds (read-only).</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>ntp_adjtime</code>() and <code>ntp_gettime</code>() return the current state of the clock on success, or any of the errors of copyin(9) and copyout(9). <code>ntp_adjtime</code>() may additionally return <code>EPERM</code> if the user calling <code>ntp_adjtime</code>() does not have sufficient permissions.</p>
<p>Possible states of the clock are:</p> <dl> 
<dt>TIME_OK</dt> 
<dd>Everything okay, no leap second warning.</dd> 
<dt>TIME_INS</dt> 
<dd>“insert leap second” warning. At the end of the day, a leap second will be inserted after 23:59:59.</dd> 
<dt>TIME_DEL</dt> 
<dd>“delete leap second” warning. At the end of the day, second 23:59:59 will be skipped.</dd> 
<dt>TIME_OOP</dt> 
<dd>Leap second in progress.</dd> 
<dt>TIME_WAIT</dt> 
<dd>Leap second has occurred within the last few seconds.</dd> 
<dt>TIME_ERROR</dt> 
<dd>Clock not synchronized.</dd>
</dl> <h2>ERRORS</h2>
<p>The <code>ntp_adjtime</code>() system call may return <code>EPERM</code> if the caller does not have sufficient permissions.</p> <h2>SEE ALSO</h2>
<p>options(4), <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8), hardclock(9), hz(9)</p>
<dl> 
<dt>http://www.bipm.fr/enus/5_Scientific/c_time/time_1.html</dt> <dd style="width: auto;"> </dd> 
<dt>http://www.boulder.nist.gov/timefreq/general/faq.htm</dt> <dd style="width: auto;"> </dd> 
<dt>ftp://time.nist.gov/pub/leap-seconds.list</dt> <dd style="width: auto;"> </dd>
</dl> <h2>BUGS</h2>
<p>Take note that this API is extremely complex and stateful. Users should not attempt modification without first reviewing the <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8) sources in depth.</p>
