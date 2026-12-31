---
title: "adjtimex(8)"
name: "adjtimex"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adjtimex/"
description: "adjtimex – display or set the kernel time variables"
---

<p>adjtimex – display or set the kernel time variables</p> <h2>SYNOPSIS</h2>
<pre><code>adjtimex [option ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program gives you raw access to the kernel time variables. Anyone may print out the time variables, but only the superuser may change them.</p>
<p>Your computer has two clocks – the &quot;hardware clock&quot; that runs all the time, and the system clock that runs only while the computer is on. Normally, &quot;hwclock --hctosys&quot; should be run at startup to initialize the system clock. The system clock has much better precision (approximately 1 usec), but the hardware clock probably has better long-term stability. There are three basic strategies for managing these clocks.</p>
<p>For a machine connected to the Internet, or equipped with a precision oscillator or radio clock, the best way is to regulate the system clock with <b><a href="/docs/linux/man/8-ntpd/">ntpd</a></b>(8). The kernel will automatically update the hardware clock every eleven minutes.</p>
<p>In addition, <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) can be used to approximately correct for a constant drift in the hardware clock. In this case, &quot;hwclock --adjust&quot; is run occasionally. <b>hwclock</b> notes how long it has been since the last adjustment, and nudges the hardware clock forward or back by the appropriate amount. The user needs to set the time with &quot;hwclock --set&quot; several times over the course of a few days so <b>hwclock</b> can estimate the drift rate. During that time, <b>ntpd</b> should not be running, or else <b>hwclock</b> will conclude the hardware clock does not drift at all. After you have run &quot;hwclock --set&quot; for the last time, it's okay to start <b>ntpd</b>. Then, &quot;hwclock --systohc&quot; should be run when the machine is shut down. (To see why, suppose the machine runs for a week with <b>ntpd</b>, is shut down for a day, is restarted, and &quot;hwclock --adjust&quot; is run by a startup script. It should only correct for one day's worth of drift. However, it has no way of knowing that <b>ntpd</b> has been adjusting the hardware clock, so it bases its adjustment on the last time <b>hwclock</b> was run.)</p>
<p>For a standalone or intermittently connected machine, where it's not possible to run <b>ntpd</b>, you may use <b>adjtimex</b> instead to correct the system clock for systematic drift.</p>
<p>There are several ways to estimate the drift rate. If your computer can be connected to the net, you might run <b>ntpd</b> for at least several hours and run &quot;adjtimex --print&quot; to learn what values of tick and freq it settled on. Alternately, you could estimate values using as a reference the CMOS clock (see the <b>--compare</b> and <b>--adjust</b> switches), another host (see <b>--host</b> and <b>--review</b>), or some other source of time (see <b>--watch</b> and <b>--review</b>). You could then add a line to <i>rc.local</i> invoking <b>adjtimex</b>, or configure <i>/etc/init.d/adjtimex</i> or <i>/etc/default/adjtimex</i>, to set those parameters each time you reboot.</p> <h2>OPTIONS</h2>
<p>Options may be introduced by either <b>-</b> or <b>--</b>, and unique abbreviations may be used.</p>
<p>Here is a summary of the options, grouped by type. Explanations follow.</p>
<dl> 
<dt><b>Get/Set Kernel Time Parameters</b></dt> 
<dd>-p --print -t --tick<i> val</i> -f<i> newfreq</i> --frequency<i> newfreq</i> -o<i> val</i> --offset<i> val</i> -s<i> adjustment</i> --singleshot<i> adjustment</i> -S<i> status</i> --status<i> status</i> -m<i> val</i> -R<b></b> --reset<b></b> --maxerror<i> val</i> -e<i> val</i> --esterror<i> val</i> -T<i> val</i> --timeconstant<i> val</i> -a[<i>count</i>] --adjust[=<i>count</i>]</dd> 
<dt><b>Estimate Systematic Drifts</b></dt> 
<dd>-c[<i>count</i>] --compare[=<i>count</i>] -i<i> tim</i> --interval<i> tim</i> -l<i> file</i> --log=<i>file</i> -h<i> timeserver</i> --host<i> timeserver</i> -w --watch -r[<i>file</i>] --review[=<i>file</i>] --review[=<i>file</i>] -u --utc -d --directisa -n --nointerrupt</dd> 
<dt><b>Informative Output</b></dt> 
<dd>--help -v --version -V --verbose</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print the current values of the kernel time variables. NOTE: The time is &quot;raw&quot;, and may be off by up to one timer tick (10 msec). &quot;status&quot; gives the value of the <b>time_status</b> variable in the kernel. For Linux 1.0 and 1.2 kernels, the value is as follows: <pre>      0   clock is synchronized (so the kernel should
          periodically set the CMOS clock to match the
          system clock)
      1   inserting a leap second at midnight
      2   deleting a leap second at midnight
      3   leap second in progress
      4   leap second has occurred
      5   clock not externally synchronized (so the
          kernel should leave the CMOS clock alone)</pre> For Linux kernels 2.0 through 2.6, the value is a sum of these: <pre>      1   PLL updates enabled
      2   PPS freq discipline enabled
      4   PPS time discipline enabled
      8   frequency-lock mode enabled
     16   inserting leap second
     32   deleting leap second
     64   clock unsynchronized
    128   holding frequency
    256   PPS signal present
    512   PPS signal jitter exceeded
   1024   PPS signal wander exceeded
   2048   PPS signal calibration error
   4096   clock hardware fault
 * The following status value are appended since 2.6.26 (July 2008):
   8192   resolution (0 = us, 8192 = ns)
  16384   mode (0 = PLL, 16384 = FLL)
  32768   clock source (0 = A, 32768 = B)</pre> </dd> 
<dt><b>-t</b> <i>val</i>, <b>--tick</b> <i>val</i></dt> 
<dd>Set the number of microseconds that should be added to the system time for each kernel tick interrupt. For a kernel with USER_HZ=100, there are supposed to be 100 ticks per second, so <i>val</i> should be close to 10000. Increasing <i>val</i> by 1 speeds up the system clock by about 100 ppm, or 8.64 sec/day. <i>tick</i> must be in the range 900000/USER_HZ to 1100000/USER_HZ. If <i>val</i> is rejected by the kernel, <b>adjtimex</b> will determine the acceptable range through trial and error and print it. (After completing the search, it will restore the original value.)</dd> 
<dt><b>-f</b> <i>newfreq</i>, <b>--frequency</b> <i>newfreq</i></dt> 
<dd>Set the system clock frequency offset to <i>newfreq</i>. <i>newfreq</i> can be negative or positive, and gives a much finer adjustment than the <b>--tick</b> switch. When USER_HZ=100, the value is scaled such that <i>newfreq</i> = 65536 speeds up the system clock by about 1 ppm, or 0.0864 sec/day. Thus, all of these are about the same: <pre>     <b>--tick  9995 --frequency  32768000</b>
     <b>--tick 10000 --frequency         0</b>
     <b>--tick 10001 --frequency  -6553600</b>
     <b>--tick 10002 --frequency -13107200</b>
     <b>--tick 10005 --frequency -32768000</b></pre> To see the acceptable range for <i>newfreq</i>, use --print and look at &quot;tolerance&quot;, or try an invalid value (e.g., --tick 0).</dd> 
<dt><b>-s</b> <i>adj</i>, <b>--singleshot</b> <i>adj</i></dt> 
<dd>Slew the system clock by <i>adj</i> usec or nsec (using whichever unit the clock is presently denominated in). (Its rate is changed temporarily by about 1 part in 2000.)</dd> 
<dt><b>-o</b> <i>adj</i>, <b>--offset</b> <i>adj</i></dt> 
<dd>Add a time offset of <i>adj</i> usec or nsec (using whichever unit the clock is presently denominated in). The kernel code adjusts the time gradually by <i>adj</i>, notes how long it has been since the last time offset, and then adjusts the frequency offset to correct for the apparent drift. <i>adj</i> must be in the range -512000 to 512000.</dd> 
<dt><b>-S</b> <i>status</i>, <b>--status</b> <i>status</i></dt> 
<dd>Set kernel system clock status register to value <i>status</i>. Look here above at the <b>--print</b> switch section for the meaning of <i>status</i>, depending on your kernel.</dd> 
<dt><b>-R</b>, <b>--reset</b></dt> 
<dd>Reset clock status after setting a clock parameter. For early Linux kernels, using the <a href="/docs/linux/man/2-adjtimex/">adjtimex</a>(2) system call to set any time parameter the kernel think the clock is synchronized with an external time source, so it sets the kernel variable time_status to TIME_OK. Thereafter, at 11 minute intervals, it will adjust the CMOS clock to match. We prevent this &quot;eleven minute mode&quot; by setting the clock, because that has the side effect of resetting time_status to TIME_BAD. We try not to actually change the clock setting. Kernel versions 2.0.40 and later apparently don't need this. If your kernel does require it, use this option with: <b>-t</b> <b>-T</b> <b>-t</b> <b>-e</b> <b>-m</b> <b>-f</b> <b>-s</b> <b>-o</b> <b>-c</b> <b>-r</b>.</dd> 
<dt><b>-m</b> <i>val</i>, <b>--maxerror</b> <i>val</i></dt> 
<dd>Set maximum error (usec).</dd> 
<dt><b>-e</b> <i>val</i>, <b>--esterror</b> <i>val</i></dt> 
<dd>Set estimated error (usec). The maximum and estimated error are not used by the kernel. They are merely made available to user processes via the <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2) system call.</dd> 
<dt><b>-T</b> <i>val</i>, <b>--timeconstant</b> <i>val</i></dt> 
<dd>Set phase locked loop (PLL) time constant. <i>val</i> determines the bandwidth or &quot;stiffness&quot; of the PLL. The effective PLL time constant will be a multiple of (2^<i>val</i>). For room-temperature quartz oscillators, David Mills recommends the value 2, which corresponds to a PLL time constant of about 900 sec and a maximum update interval of about 64 sec. The maximum update interval scales directly with the time constant, so that at the maximum time constant of 6, the update interval can be as large as 1024 sec. <p>Values of <i>val</i> between zero and 2 give quick convergence; values between 2 and 6 can be used to reduce network load, but at a modest cost in accuracy.</p> </dd> 
<dt><b>-c</b>[<i>count</i>], <b>--compare</b>[<b>=</b><i>count</i>]</dt> 
<dd>Periodically compare the system clock with the CMOS clock. After the first two calls, print values for tick and frequency offset that would bring the system clock into approximate agreement with the CMOS clock. CMOS clock readings are adjusted for systematic drift using the correction in <i>/etc/adjtime</i> — see <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8). The interval between comparisons is 10 seconds, unless changed by the <b>--interval</b> switch. The optional argument is the number of comparisons. (If the argument is supplied, the &quot;<b>=</b>&quot; is required.) If the CMOS clock and the system clock differ by more than six minutes, <b>adjtimex</b> will try shifting the time from the CMOS clock by some multiple of one hour, up to plus or minus 13 hours in all. This should allow correct operation, including logging, if the --utc switch was used when the CMOS clock is set to local time (or vice-versa), or if summer time has started or stopped since the CMOS clock was last set.</dd> 
<dt><b>-a</b>[<b></b><i>count</i><b>], </b><b>--adjust</b><b>[</b><b>=</b><b></b><i>count</i><b>]</b></dt> 
<dd>By itself, same as <b>--compare</b>, except the recommended values are actually installed after every third comparison. With <b>--review</b>, the tick and frequency are set to the least-squares estimates. (In the latter case, any <i>count</i> value is ignored.)</dd> 
<dt><b>--force-adjust</b></dt> 
<dd>Override the sanity check that prevents changing the clock rate by more than 500 ppm.</dd> 
<dt><b>-i</b> <i>tim</i>, <b>--interval</b> <i>tim</i></dt> 
<dd>Set the interval in seconds between clock comparisons for the <b>--compare</b> and <b>--adjust</b> options.</dd> 
<dt><b>-u</b>, <b>--utc</b></dt> 
<dd>The CMOS clock is set to UTC (universal time) rather than local time.</dd> 
<dt><b>-d</b>, <b>--directisa</b></dt> 
<dd>To read the CMOS clock accurately, <b>adjtimex</b> usually accesses the clock via the /dev/rtc device driver of the kernel, and makes use of its CMOS update-ended interrupt to detect the beginning of seconds. It will also try /dev/rtc0 (for udev), /dev/misc/rtc (for the obsolete devfs) and possibly others. When the /dev/rtc driver is absent, or when the interrupt is not available, <b>adjtimex</b> can sometimes automatically fallback to a direct access method. This method detects the start of seconds by polling the update-in-progress (UIP) flag of the CMOS clock. You can force this direct access to the CMOS chip with the <b>--directisa</b> switch. <p>Note that the /dev/rtc interrupt method is more accurate, less sensible to perturbations due to system load, cleaner, cheaper, and is generally better than the direct access method. It is advisable to not use the <b>--directisa</b> switch, unless the CMOS chip or the motherboard don't properly provide the necessary interrupt.</p> </dd> 
<dt><b>-n</b>, <b>--nointerrupt</b></dt> 
<dd>Force immediate use of busywait access method, without first waiting for the interrupt timeout.</dd> 
<dt><b>-l</b>[<i>file</i>], <b>--log</b>[<b>=</b><i>file</i>]</dt> 
<dd>Save the current values of the system and CMOS clocks, and optionally a reference time, to <i>file</i> (default <i>/var/log/clocks.log</i>). The reference time is taken from a network timeserver (see the <b>--host</b> switch) or supplied by the user (see the <b>--watch</b> switch).</dd> 
<dt><b>-h</b> <i>timeserver</i>, <b>--host</b> <i>timeserver</i></dt> 
<dd>Use <b>ntpdate</b> to query the given timeserver for the current time. This will fail if <i>timeserver</i> is not running a Network Time Protocol (NTP) server, or if that server is not synchronized. Implies <b>--log</b>.</dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Ask for a keypress when the user knows the time, then ask what that time was, and its approximate accuracy. Implies <b>--log</b>.</dd> 
<dt><b>-r</b>[<i>file</i>], <b>--review</b>[<b>=</b><i>file</i>]</dt> 
<dd>Review the clock log <i>file</i> (default <i>/var/log/clocks.log</i>) and estimate, if possible, the rates of the CMOS and system clocks. Calculate least-squares rates using all suitable log entries. Suggest corrections to adjust for systematic drift. With <b>--adjust</b>, the frequency and tick are set to the suggested values. (The CMOS clock correction is not changed.)</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>--help</b></dt> 
<dd>Print the program options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the program version.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If your system clock gained 8 seconds in 24 hours, you could set the tick to 9999, and then it would lose 0.64 seconds a day (that is, 1 tick unit = 8.64 seconds per day). To correct the rest of the error, you could set the frequency offset to (2^16)*0.64/.0864 = 485452. Thus, putting the following in rc.local would approximately correct the system clock:</p>

<pre>     adjtimex  --tick 9999  --freq 485452</pre> <h2>NOTES</h2>
<p><b>adjtimex</b> adjusts only the system clock — the one that runs while the computer is powered up. To set or regulate the CMOS clock, see <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Steven S. Dick &lt;ssd at nevets.oau.org&gt;, Jim Van Zandt &lt;jrv at comcast.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>date</b>(1L), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/8-ntpdate/">ntpdate</a></b>(8), <b><a href="/docs/linux/man/8-ntpd/">ntpd</a></b>(8). <br/> Files in the directory <i>/usr/src/linux/include/linux</i>: <br/> <i>timex.h</i>, <i>sched.h</i> <br/> in the directory <i>/usr/src/linux/kernel</i>: <br/> <i>time.c</i>, <i>sched.c</i>.</p>
