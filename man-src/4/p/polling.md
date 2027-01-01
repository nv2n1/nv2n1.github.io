---
title: "polling(4)"
name: "polling"
section: "4"
letter: "p"
url: "/docs/linux/man/4-polling/"
description: "polling – device polling support"
---

<p><code>polling</code> – device polling support</p> <h2>SYNOPSIS</h2>
<pre><code>options DEVICE_POLLING</code></pre><h2>DESCRIPTION</h2>
<p>Device polling ( <code>polling</code> for brevity) refers to a technique that lets the operating system periodically poll devices, instead of relying on the devices to generate interrupts when they need attention. This might seem inefficient and counterintuitive, but when done properly, <code>polling</code> gives more control to the operating system on when and how to handle devices, with a number of advantages in terms of system responsiveness and performance.</p>
<p>In particular, <code>polling</code> reduces the overhead for context switches which is incurred when servicing interrupts, and gives more control on the scheduling of the CPU between various tasks (user processes, software interrupts, device handling) which ultimately reduces the chances of livelock in the system.</p> <h3>Principles of Operation</h3>
<p>In the normal, interrupt-based mode, devices generate an interrupt whenever they need attention. This in turn causes a context switch and the execution of an interrupt handler which performs whatever processing is needed by the device. The duration of the interrupt handler is potentially unbounded unless the device driver has been programmed with real-time concerns in mind (which is generally not the case for FreeBSD drivers). Furthermore, under heavy traffic load, the system might be persistently processing interrupts without being able to complete other work, either in the kernel or in userland.</p>
<p>Device polling disables interrupts by polling devices at appropriate times, i.e., on clock interrupts and within the idle loop. This way, the context switch overhead is removed. Furthermore, the operating system can control accurately how much work to spend in handling device events, and thus prevent livelock by reserving some amount of CPU to other tasks.</p>
<p>Enabling <code>polling</code> also changes the way software network interrupts are scheduled, so there is never the risk of livelock because packets are not processed to completion.</p> <h3>Enabling polling</h3>
<p>Currently only network interface drivers support the <code>polling</code> feature. It is turned on and off with help of <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command.</p>
<p>The historic <var>kern.polling.enable</var>, which enabled polling for all interfaces, can be replaced with the following code:</p> <pre>for i in `ifconfig -l` ;
  do ifconfig $i polling; # use -polling to disable
done</pre> <h3>MIB Variables</h3>
<p>The operation of <code>polling</code> is controlled by the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB variables:</p>

<dl> 
<dt><var>kern.polling.user_frac</var></dt> 
<dd>When <code>polling</code> is enabled, and provided that there is some work to do, up to this percent of the CPU cycles is reserved to userland tasks, the remaining fraction being available for <code>polling</code> processing. Default is 50.  </dd> 
<dt><var>kern.polling.burst</var></dt> 
<dd>Maximum number of packets grabbed from each network interface in each timer tick. This number is dynamically adjusted by the kernel, according to the programmed <var>user_frac</var>, <var>burst_max</var>, CPU speed, and system load.  </dd> 
<dt><var>kern.polling.each_burst</var></dt> 
<dd>The burst above is split into smaller chunks of this number of packets, going round-robin among all interfaces registered for <code>polling</code>. This prevents the case that a large burst from a single interface can saturate the IP interrupt queue (<var>net.inet.ip.intr_queue_maxlen</var>). Default is 5.  </dd> 
<dt><var>kern.polling.burst_max</var></dt> 
<dd>Upper bound for <var>kern.polling.burst</var>. Note that when <code>polling</code> is enabled, each interface can receive at most (<var>HZ</var> * <var>burst_max</var>) packets per second unless there are spare CPU cycles available for <code>polling</code> in the idle loop. This number should be tuned to match the expected load (which can be quite high with GigE cards). Default is 150 which is adequate for 100Mbit network and HZ=1000.  </dd> 
<dt><var>kern.polling.idle_poll</var></dt> 
<dd>Controls if <code>polling</code> is enabled in the idle loop. There are no reasons (other than power saving or bugs in the scheduler's handling of idle priority kernel threads) to disable this.  </dd> 
<dt><var>kern.polling.reg_frac</var></dt> 
<dd>Controls how often (every <var>reg_frac</var> / <var>HZ</var> seconds) the status registers of the device are checked for error conditions and the like. Increasing this value reduces the load on the bus, but also delays the error detection. Default is 20.  </dd> 
<dt><var>kern.polling.handlers</var></dt> 
<dd>How many active devices have registered for <code>polling</code>.  </dd> 
<dt><var>kern.polling.short_ticks</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.lost_polls</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.pending_polls</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.residual_burst</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.phase</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.suspect</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>kern.polling.stalled</var></dt> 
<dd>Debugging variables.</dd>
</dl> <h2>SUPPORTED DEVICES</h2>
<p>Device polling requires explicit modifications to the device drivers. As of this writing, the bge(4), dc(4), em(4), fwe(4), fwip(4), fxp(4), igb(4), nfe(4), nge(4), re(4), rl(4), sf(4), <a href="/docs/linux/man/4-sis/">sis</a>(4), ste(4), stge(4), vge(4), vr(4), and xl(4) devices are supported, with others in the works. The modifications are rather straightforward, consisting in the extraction of the inner part of the interrupt service routine and writing a callback function, <code>*_poll</code>(), which is invoked to probe the device for events and process them. (See the conditionally compiled sections of the devices mentioned above for more details.)</p>
<p>As in the worst case the devices are only polled on clock interrupts, in order to reduce the latency in processing packets, it is not advisable to decrease the frequency of the clock below 1000 Hz.</p> <h2>HISTORY</h2>
<p>Device polling first appeared in FreeBSD 4.6 and FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Device polling was written by Luigi Rizzo &lt;<a href="mailto:luigi@iet.unipi.it">luigi@iet.unipi.it</a>&gt;.</p>
