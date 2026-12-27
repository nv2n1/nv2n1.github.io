---
title: "Time::HiRes(3)"
name: "time-hires"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-hires/"
description: "Time::HiRes – High resolution alarm, sleep, gettimeofday, interval timers"
---

<p>Time::HiRes – High resolution alarm, sleep, gettimeofday, interval timers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Time::HiRes qw( usleep ualarm gettimeofday tv_interval nanosleep
                      clock_gettime clock_getres clock_nanosleep clock
                      stat lstat utime);
  usleep ($microseconds);
  nanosleep ($nanoseconds);
  ualarm ($microseconds);
  ualarm ($microseconds, $interval_microseconds);
  $t0 = [gettimeofday];
  ($seconds, $microseconds) = gettimeofday;
  $elapsed = tv_interval ( $t0, [$seconds, $microseconds]);
  $elapsed = tv_interval ( $t0, [gettimeofday]);
  $elapsed = tv_interval ( $t0 );
  use Time::HiRes qw ( time alarm sleep );
  $now_fractions = time;
  sleep ($floating_seconds);
  alarm ($floating_seconds);
  alarm ($floating_seconds, $floating_interval);
  use Time::HiRes qw( setitimer getitimer );
  setitimer ($which, $floating_seconds, $floating_interval );
  getitimer ($which);
  use Time::HiRes qw( clock_gettime clock_getres clock_nanosleep
            CLOCK_REALTIME ITIMER_REAL ITIMER_VIRTUAL ITIMER_PROF
            ITIMER_REALPROF );
  $realtime   = clock_gettime(CLOCK_REALTIME);
  $resolution = clock_getres(CLOCK_REALTIME);
  clock_nanosleep(CLOCK_REALTIME, 1.5e9);
  clock_nanosleep(CLOCK_REALTIME, time()*1e9 + 10e9, TIMER_ABSTIME);
  my $ticktock = clock();
  use Time::HiRes qw( stat lstat );
  my @stat = stat("file");
  my @stat = stat(FH);
  my @stat = lstat("file");
  use Time::HiRes qw( utime );
  utime $floating_seconds, $floating_seconds, file...;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Time::HiRes&quot; module implements a Perl interface to the &quot;usleep&quot;, &quot;nanosleep&quot;, &quot;ualarm&quot;, &quot;gettimeofday&quot;, and &quot;setitimer&quot;/&quot;getitimer&quot; system calls, in other words, high resolution time and timers. See the &quot;EXAMPLES&quot; section below and the test scripts for usage; see your system documentation for the description of the underlying &quot;nanosleep&quot; or &quot;usleep&quot;, &quot;ualarm&quot;, &quot;gettimeofday&quot;, and &quot;setitimer&quot;/&quot;getitimer&quot; calls.</p>
<p>If your system lacks gettimeofday() or an emulation of it you don't get gettimeofday() or the one-argument form of tv_interval(). If your system lacks all of nanosleep(), usleep(), select(), and &quot;poll&quot;, you don't get Time::HiRes::usleep(), Time::HiRes::nanosleep(), or Time::HiRes::sleep(). If your system lacks both ualarm() and setitimer() you don't get Time::HiRes::ualarm() or Time::HiRes::alarm().</p>
<p>If you try to import an unimplemented function in the &quot;use&quot; statement it will fail at compile time.</p>
<p>If your subsecond sleeping is implemented with nanosleep() instead of usleep(), you can mix subsecond sleeping with signals since nanosleep() does not use signals. This, however, is not portable, and you should first check for the truth value of &amp;Time::HiRes::d_nanosleep to see whether you have nanosleep, and then carefully read your nanosleep() C API documentation for any peculiarities.</p>
<p>If you are using &quot;nanosleep&quot; for something else than mixing sleeping with signals, give some thought to whether Perl is the tool you should be using for work requiring nanosecond accuracies.</p>
<p>Remember that unless you are working on a <i>hard realtime</i> system, any clocks and timers will be imprecise, especially so if you are working in a pre-emptive multiuser system. Understand the difference between <i>wallclock time</i> and process time (in UNIX-like systems the sum of <i>user</i> and <i>system</i> times). Any attempt to sleep for X seconds will most probably end up sleeping <b>more</b> than that, but don't be surprised if you end up sleeping slightly <b>less</b>.</p>
<p>The following functions can be imported from this module. No functions are exported by default.</p>
<dl> 
<dt>gettimeofday ()</dt> 
<dd>In array context returns a two-element array with the seconds and microseconds since the epoch. In scalar context returns floating seconds like Time::HiRes::time() (see below).</dd> 
<dt>usleep ( $useconds )</dt> 
<dd>Sleeps for the number of microseconds (millionths of a second) specified. Returns the number of microseconds actually slept. Can sleep for more than one second, unlike the &quot;usleep&quot; system call. Can also sleep for zero seconds, which often works like a <i>thread yield</i>. See also Time::HiRes::sleep(), and clock_nanosleep(). <p>Do not expect <b>usleep()</b> to be exact down to one microsecond.</p> </dd> 
<dt>nanosleep ( $nanoseconds )</dt> 
<dd>Sleeps for the number of nanoseconds (1e9ths of a second) specified. Returns the number of nanoseconds actually slept (accurate only to microseconds, the nearest thousand of them). Can sleep for more than one second. Can also sleep for zero seconds, which often works like a <i>thread yield</i>. See also Time::HiRes::sleep(), Time::HiRes::usleep(), and clock_nanosleep(). <p>Do not expect <b>nanosleep()</b> to be exact down to one nanosecond. Getting even accuracy of one thousand nanoseconds is good.</p> </dd> 
<dt>ualarm ( $useconds [, $interval_useconds ] )</dt> 
<dd>Issues a &quot;ualarm&quot; call; the $interval_useconds is optional and will be zero if unspecified, resulting in &quot;alarm&quot;-like behaviour. <p>Returns the remaining time in the alarm in microseconds, or &quot;undef&quot; if an error occurred.</p> <p><b>ualarm</b>(0) will cancel an outstanding <b>ualarm()</b>.</p> <p>Note that the interaction between alarms and sleeps is unspecified.</p> </dd> 
<dt>tv_interval</dt> 
<dd>tv_interval ( $ref_to_gettimeofday [, $ref_to_later_gettimeofday] ) <p>Returns the floating seconds between the two times, which should have been returned by gettimeofday(). If the second argument is omitted, then the current time is used.</p> </dd> 
<dt>time ()</dt> 
<dd>Returns a floating seconds since the epoch. This function can be imported, resulting in a nice drop-in replacement for the &quot;time&quot; provided with core Perl; see the &quot;EXAMPLES&quot; below. <p><b>NOTE 1</b>: This higher resolution timer can return values either less or more than the core time(), depending on whether your platform rounds the higher resolution timer values up, down, or to the nearest second to get the core time(), but naturally the difference should be never more than half a second. See also &quot;clock_getres&quot;, if available in your system.</p> <p><b>NOTE 2</b>: Since Sunday, September 9th, 2001 at 01:46:40 AM GMT, when the time() seconds since epoch rolled over to 1_000_000_000, the default floating point format of Perl and the seconds since epoch have conspired to produce an apparent bug: if you print the value of Time::HiRes::time() you seem to be getting only five decimals, not six as promised (microseconds). Not to worry, the microseconds are there (assuming your platform supports such granularity in the first place). What is going on is that the default floating point format of Perl only outputs 15 digits. In this case that means ten digits before the decimal separator and five after. To see the microseconds you can use either &quot;printf&quot;/&quot;sprintf&quot; with &quot;%.6f&quot;, or the gettimeofday() function in list context, which will give you the seconds and microseconds as two separate values.</p> </dd> 
<dt>sleep ( $floating_seconds )</dt> 
<dd>Sleeps for the specified amount of seconds. Returns the number of seconds actually slept (a floating point value). This function can be imported, resulting in a nice drop-in replacement for the &quot;sleep&quot; provided with perl, see the &quot;EXAMPLES&quot; below. <p>Note that the interaction between alarms and sleeps is unspecified.</p> </dd> 
<dt>alarm ( $floating_seconds [, $interval_floating_seconds ] )</dt> 
<dd>The &quot;SIGALRM&quot; signal is sent after the specified number of seconds. Implemented using setitimer() if available, ualarm() if not. The $interval_floating_seconds argument is optional and will be zero if unspecified, resulting in alarm()-like behaviour. This function can be imported, resulting in a nice drop-in replacement for the &quot;alarm&quot; provided with perl, see the &quot;EXAMPLES&quot; below. <p>Returns the remaining time in the alarm in seconds, or &quot;undef&quot; if an error occurred.</p> <p><b>NOTE 1</b>: With some combinations of operating systems and Perl releases &quot;SIGALRM&quot; restarts select(), instead of interrupting it. This means that an alarm() followed by a select() may together take the sum of the times specified for the alarm() and the select(), not just the time of the alarm().</p> <p>Note that the interaction between alarms and sleeps is unspecified.</p> </dd> 
<dt>setitimer ( $which, $floating_seconds [, $interval_floating_seconds ] )</dt> 
<dd>Start up an interval timer: after a certain time, a signal ($which) arrives, and more signals may keep arriving at certain intervals. To disable an &quot;itimer&quot;, use $floating_seconds of zero. If the $interval_floating_seconds is set to zero (or unspecified), the timer is disabled <b>after</b> the next delivered signal. <p>Use of interval timers may interfere with alarm(), sleep(), and usleep(). In standard-speak the &quot;interaction is unspecified&quot;, which means that <i>anything</i> may happen: it may work, it may not.</p> <p>In scalar context, the remaining time in the timer is returned.</p> <p>In list context, both the remaining time and the interval are returned.</p> <p>There are usually three or four interval timers (signals) available: the $which can be &quot;ITIMER_REAL&quot;, &quot;ITIMER_VIRTUAL&quot;, &quot;ITIMER_PROF&quot;, or &quot;ITIMER_REALPROF&quot;. Note that which ones are available depends: true UNIX platforms usually have the first three, but only Solaris seems to have &quot;ITIMER_REALPROF&quot; (which is used to profile multithreaded programs). Win32 unfortunately does not have interval timers.</p> <p>&quot;ITIMER_REAL&quot; results in alarm()-like behaviour. Time is counted in <i>real time</i>; that is, wallclock time. &quot;SIGALRM&quot; is delivered when the timer expires.</p> <p>&quot;ITIMER_VIRTUAL&quot; counts time in (process) <i>virtual time</i>; that is, only when the process is running. In multiprocessor/user/CPU systems this may be more or less than real or wallclock time. (This time is also known as the <i>user time</i>.) &quot;SIGVTALRM&quot; is delivered when the timer expires.</p> <p>&quot;ITIMER_PROF&quot; counts time when either the process virtual time or when the operating system is running on behalf of the process (such as I/O). (This time is also known as the <i>system time</i>.) (The sum of user time and system time is known as the <i>CPU time</i>.) &quot;SIGPROF&quot; is delivered when the timer expires. &quot;SIGPROF&quot; can interrupt system calls.</p> <p>The semantics of interval timers for multithreaded programs are system-specific, and some systems may support additional interval timers. For example, it is unspecified which thread gets the signals. See your &quot;<b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2)&quot; documentation.</p> </dd> 
<dt>getitimer ( $which )</dt> 
<dd>Return the remaining time in the interval timer specified by $which. <p>In scalar context, the remaining time is returned.</p> <p>In list context, both the remaining time and the interval are returned. The interval is always what you put in using setitimer().</p> </dd> 
<dt>clock_gettime ( $which )</dt> 
<dd>Return as seconds the current value of the POSIX high resolution timer specified by $which. All implementations that support POSIX high resolution timers are supposed to support at least the $which value of &quot;CLOCK_REALTIME&quot;, which is supposed to return results close to the results of &quot;gettimeofday&quot;, or the number of seconds since 00:00:00:00 January 1, 1970 Greenwich Mean Time (GMT). Do not assume that CLOCK_REALTIME is zero, it might be one, or something else. Another potentially useful (but not available everywhere) value is &quot;CLOCK_MONOTONIC&quot;, which guarantees a monotonically increasing time value (unlike <b>time()</b> or <b>gettimeofday()</b>, which can be adjusted). See your system documentation for other possibly supported values.</dd> 
<dt>clock_getres ( $which )</dt> 
<dd>Return as seconds the resolution of the POSIX high resolution timer specified by $which. All implementations that support POSIX high resolution timers are supposed to support at least the $which value of &quot;CLOCK_REALTIME&quot;, see &quot;clock_gettime&quot;. <p><b>NOTE</b>: the resolution returned may be highly optimistic. Even if the resolution is high (a small number), all it means is that you'll be able to specify the arguments to <b>clock_gettime()</b> and <b>clock_nanosleep()</b> with that resolution. The system might not actually be able to measure events at that resolution, and the various overheads and the overall system load are certain to affect any timings.</p> </dd> 
<dt>clock_nanosleep ( $which, $nanoseconds, $flags = 0)</dt> 
<dd>Sleeps for the number of nanoseconds (1e9ths of a second) specified. Returns the number of nanoseconds actually slept. The $which is the &quot;clock id&quot;, as with <b>clock_gettime()</b> and <b>clock_getres()</b>. The flags default to zero but &quot;TIMER_ABSTIME&quot; can specified (must be exported explicitly) which means that $nanoseconds is not a time interval (as is the default) but instead an absolute time. Can sleep for more than one second. Can also sleep for zero seconds, which often works like a <i>thread yield</i>. See also Time::HiRes::sleep(), Time::HiRes::usleep(), and Time::HiRes::nanosleep(). <p>Do not expect <b>clock_nanosleep()</b> to be exact down to one nanosecond. Getting even accuracy of one thousand nanoseconds is good.</p> </dd> 
<dt><b>clock()</b></dt> 
<dd>Return as seconds the <i>process time</i> (user + system time) spent by the process since the first call to <b>clock()</b> (the definition is <b>not</b> &quot;since the start of the process&quot;, though if you are lucky these times may be quite close to each other, depending on the system). What this means is that you probably need to store the result of your first call to <b>clock()</b>, and subtract that value from the following results of <b>clock()</b>. <p>The time returned also includes the process times of the terminated child processes for which <b>wait()</b> has been executed. This value is somewhat like the second value returned by the <b>times()</b> of core Perl, but not necessarily identical. Note that due to backward compatibility limitations the returned value may wrap around at about 2147 seconds or at about 36 minutes.</p> </dd> 
<dt>stat</dt> 
 
<dt>stat FH</dt> 
 
<dt>stat EXPR</dt> 
 
<dt>lstat</dt> 
 
<dt>lstat FH</dt> 
 
<dt>lstat EXPR</dt> 
<dd>As &quot;stat&quot; in perlfunc or &quot;lstat&quot; in perlfunc but with the access/modify/change file timestamps in subsecond resolution, if the operating system and the filesystem both support such timestamps. To override the standard <b>stat()</b>:  <pre>    use Time::HiRes qw(stat);
    </pre> <p>Test for the value of &amp;Time::HiRes::d_hires_stat to find out whether the operating system supports subsecond file timestamps: a value larger than zero means yes. There are unfortunately no easy ways to find out whether the filesystem supports such timestamps. UNIX filesystems often do; NTFS does; FAT doesn't (FAT timestamp granularity is <b>two</b> seconds).</p> <p>A zero return value of &amp;Time::HiRes::d_hires_stat means that Time::HiRes::stat is a no-op passthrough for <b>CORE::stat()</b> (and likewise for lstat), and therefore the timestamps will stay integers. The same thing will happen if the filesystem does not do subsecond timestamps, even if the &amp;Time::HiRes::d_hires_stat is non-zero.</p> <p>In any case do not expect nanosecond resolution, or even a microsecond resolution. Also note that the modify/access timestamps might have different resolutions, and that they need not be synchronized, e.g. if the operations are</p>  <pre>    write
    stat # t1
    read
    stat # t2
    </pre> <p>the access time stamp from t2 need not be greater-than the modify time stamp from t1: it may be equal or <i>less</i>.</p> </dd> 
<dt>utime LIST</dt> 
<dd>As &quot;utime&quot; in perlfunc but with the ability to set the access/modify file timestamps in subsecond resolution, if the operating system and the filesystem, and the mount options of the filesystem, all support such timestamps. <p>To override the standard <b>utime()</b>:</p>  <pre>    use Time::HiRes qw(utime);
    </pre> <p>Test for the value of &amp;Time::HiRes::d_hires_utime to find out whether the operating system supports setting subsecond file timestamps.</p> <p>As with <b>CORE::utime()</b>, passing undef as both the atime and mtime will call the syscall with a NULL argument.</p> <p>The actual achievable subsecond resolution depends on the combination of the operating system and the filesystem.</p> <p>Modifying the timestamps may not be possible at all: for example, the &quot;noatime&quot; filesystem mount option may prohibit you from changing the access time timestamp.</p> <p>Returns the number of files successfully changed.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>  use Time::HiRes qw(usleep ualarm gettimeofday tv_interval);
  $microseconds = 750_000;
  usleep($microseconds);
  # signal alarm in 2.5s &amp; every .1s thereafter
  ualarm(2_500_000, 100_000);
  # cancel that ualarm
  ualarm(0);
  # get seconds and microseconds since the epoch
  ($s, $usec) = gettimeofday();
  # measure elapsed time
  # (could also do by subtracting 2 gettimeofday return values)
  $t0 = [gettimeofday];
  # do bunch of stuff here
  $t1 = [gettimeofday];
  # do more stuff here
  $t0_t1 = tv_interval $t0, $t1;
  $elapsed = tv_interval ($t0, [gettimeofday]);
  $elapsed = tv_interval ($t0); # equivalent code
  #
  # replacements for time, alarm and sleep that know about
  # floating seconds
  #
  use Time::HiRes;
  $now_fractions = Time::HiRes::time;
  Time::HiRes::sleep (2.5);
  Time::HiRes::alarm (10.6666666);
  use Time::HiRes qw ( time alarm sleep );
  $now_fractions = time;
  sleep (2.5);
  alarm (10.6666666);
  # Arm an interval timer to go off first at 10 seconds and
  # after that every 2.5 seconds, in process virtual time
  use Time::HiRes qw ( setitimer ITIMER_VIRTUAL time );
  $SIG{VTALRM} = sub { print time, &quot;\n&quot; };
  setitimer(ITIMER_VIRTUAL, 10, 2.5);
  use Time::HiRes qw( clock_gettime clock_getres CLOCK_REALTIME );
  # Read the POSIX high resolution timer.
  my $high = clock_gettime(CLOCK_REALTIME);
  # But how accurate we can be, really?
  my $reso = clock_getres(CLOCK_REALTIME);
  use Time::HiRes qw( clock_nanosleep TIMER_ABSTIME );
  clock_nanosleep(CLOCK_REALTIME, 1e6);
  clock_nanosleep(CLOCK_REALTIME, 2e9, TIMER_ABSTIME);
  use Time::HiRes qw( clock );
  my $clock0 = clock();
  ... # Do something.
  my $clock1 = clock();
  my $clockd = $clock1 - $clock0;
  use Time::HiRes qw( stat );
  my ($atime, $mtime, $ctime) = (stat(&quot;istics&quot;))[8, 9, 10];
</pre> <h2>C API</h2>
<p>In addition to the perl API described above, a C API is available for extension writers. The following C functions are available in the modglobal hash:</p>

<pre>  name             C prototype
  ---------------  ----------------------
  Time::NVtime     NV (*)()
  Time::U2time     void (*)(pTHX_ UV ret[2])
</pre>
<p>Both functions return equivalent information (like &quot;gettimeofday&quot;) but with different representations. The names &quot;NVtime&quot; and &quot;U2time&quot; were selected mainly because they are operating system independent. (&quot;gettimeofday&quot; is Unix-centric, though some platforms like Win32 and VMS have emulations for it.)</p>
<p>Here is an example of using &quot;NVtime&quot; from C:</p>

<pre>  NV (*myNVtime)(); /* Returns -1 on failure. */
  SV **svp = hv_fetchs(PL_modglobal, &quot;Time::NVtime&quot;, 0);
  if (!svp)         croak(&quot;Time::HiRes is required&quot;);
  if (!SvIOK(*svp)) croak(&quot;Time::NVtime isn't a function pointer&quot;);
  myNVtime = INT2PTR(NV(*)(), SvIV(*svp));
  printf(&quot;The current time is: %&quot; NVff &quot;\n&quot;, (*myNVtime)());
</pre> <h2>DIAGNOSTICS</h2> <h3>useconds or interval more than ...</h3>
<p>In <b>ualarm()</b> you tried to use number of microseconds or interval (also in microseconds) more than 1_000_000 and <b>setitimer()</b> is not available in your system to emulate that case.</p> <h3>negative time not invented yet</h3>
<p>You tried to use a negative time argument.</p> <h3>internal error: useconds &lt; 0 (unsigned ... signed ...)</h3>
<p>Something went horribly wrong-- the number of microseconds that cannot become negative just became negative. Maybe your compiler is broken?</p> <h3>useconds or uinterval equal to or more than 1000000</h3>
<p>In some platforms it is not possible to get an alarm with subsecond resolution and later than one second.</p> <h3>unimplemented in this platform</h3>
<p>Some calls simply aren't available, real or emulated, on every platform.</p> <h2>CAVEATS</h2>
<p>Notice that the core time() maybe rounding rather than truncating. What this means is that the core time() may be reporting the time as one second later than gettimeofday() and Time::HiRes::time().</p>
<p>Adjusting the system clock (either manually or by services like ntp) may cause problems, especially for long running programs that assume a monotonously increasing time (note that all platforms do not adjust time as gracefully as UNIX ntp does). For example in Win32 (and derived platforms like Cygwin and MinGW) the <b>Time::HiRes::time()</b> may temporarily drift off from the system clock (and the original <b>time()</b>) by up to 0.5 seconds. Time::HiRes will notice this eventually and recalibrate. Note that since Time::HiRes 1.77 the clock_gettime(CLOCK_MONOTONIC) might help in this (in case your system supports CLOCK_MONOTONIC).</p>
<p>Some systems have APIs but not implementations: for example QNX and Haiku have the interval timer APIs but not the functionality.</p>
<p>In pre-Sierra macOS (pre-10.12, OS X) <b>clock_getres()</b>, <b>clock_gettime()</b> and <b>clock_nanosleep()</b> are emulated using the Mach timers; as a side effect of being emulated the CLOCK_REALTIME and CLOCK_MONOTONIC are the same timer.</p>
<p>gnukfreebsd seems to have non-functional <b>futimens()</b> and <b>utimensat()</b> (at least as of 10.1): therefore the hires <b>utime()</b> does not work.</p> <h2>SEE ALSO</h2>
<p>Perl modules BSD::Resource, Time::TAI64.</p>
<p>Your system documentation for &quot;<b><a href="/docs/linux/man/3-clock/">clock</a></b>(3)&quot;, &quot;<b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/3-clock_getres/">clock_getres</a></b>(3)&quot;, &quot;<b><a href="/docs/linux/man/3-clock_nanosleep/">clock_nanosleep</a></b>(3)&quot;, &quot;<b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/2-getitimer/">getitimer</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3)&quot;, &quot;<b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)&quot;, &quot;<b><a href="/docs/linux/man/3-ualarm/">ualarm</a></b>(3)&quot;.</p> <h2>AUTHORS</h2>
<p>D. Wegscheid &lt;wegscd@whirlpool.com&gt; R. Schertler &lt;roderick@argon.org&gt; J. Hietaniemi &lt;jhi@iki.fi&gt; G. Aas &lt;gisle@aas.no&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 1996-2002 Douglas E. Wegscheid. All rights reserved.</p>
<p>Copyright (c) 2002, 2003, 2004, 2005, 2006, 2007, 2008 Jarkko Hietaniemi. All rights reserved.</p>
<p>Copyright (C) 2011, 2012, 2013 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
