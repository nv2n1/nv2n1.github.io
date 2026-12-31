---
title: "apm(4)"
name: "apm"
section: "4"
letter: "a"
url: "/docs/linux/man/4-apm/"
description: "apm – APM BIOS interface"
---

<p><code>apm</code> – APM BIOS interface</p> <h2>SYNOPSIS</h2>
<pre><code>device apm</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0.</p> <h2>DESCRIPTION</h2>
<p><code>apm</code> is an interface to the Intel / Microsoft APM (Advanced Power Management) BIOS on laptop PCs.</p>
<p><code>apm</code> provides the following power management functions.</p>
<ol> <li>When the system wakes up from suspended mode, <code>apm</code> adjusts the system clock to RTC.</li> <li>When the system wakes up from suspended mode, <code>apm</code> passes a message to syslogd(8) comprising of system wakeup time and elapsed time during suspended mode.</li> <li><code>apm</code> slows CPU clock when there are no system activities (runnable processes, interrupts, etc.). This function is available only on systems whose APM supports CPU idling.</li> <li><code>apm</code> exports an application interface as a character device. Applications can control APM, or retrieve APM status information via this interface. <code>apm</code> exports the following interfaces. These symbols are defined in <code>&lt;machine/apm_bios.h&gt;</code>. <dl> 
<dt><b>APMIO_SUSPEND</b></dt> 
<dd>Suspend system.</dd> 
<dt><b>APMIO_GET</b></dt> 
<dd>Get power management information.</dd> 
<dt><b>APMIO_ENABLE</b></dt> <dd style="width: auto;"> </dd> 
<dt><b>APMIO_DISABLE</b></dt> 
<dd>Enable / Disable power management.</dd> 
<dt><b>APMIO_HALTCPU</b></dt> <dd style="width: auto;"> </dd> 
<dt><b>APMIO_NOTHALTCPU</b></dt> 
<dd>Control execution of HLT in the kernel context switch routine.</dd> 
<dt><b>APMIO_GETPWSTATUS</b></dt> 
<dd>Get per battery information. <p>Some APM implementations execute the HLT (Halt CPU until an interrupt occurs) instruction in the “<i>Idle CPU</i>” call, while others do not. Thus enabling this may result in redundant HLT executions because “<i>Idle CPU</i>” is called from the kernel context switch routine that inherently executes HLT. This may reduce peak system performance.</p> <p>Also the system hangs up if HLT instruction is disabled in the kernel context switch routine, and if the APM implementation of the machine does not execute HLT in “<i>Idle CPU</i>”. On some implementations that do not support CPU clock slowdown, APM might not execute HLT. <code>apm</code> disables <b>APMIO_NOTHALTCPU</b> operation on such machines.</p> <p>The current version of <code>apm</code> does not call “<i>Idle CPU</i>” from the kernel context switch routine if clock slowdown is not supported, and it executes HLT instruction by default. Therefore, there is no need to use these two operations in most cases.</p> </dd> </dl> <p>These interfaces are used by apm(8).</p> </li> <li><code>apm</code> polls APM events and handles the following events. <table> <tr> <td><b>Name</b></td> <td><b>Action</b></td> <td><b>Description</b></td> </tr> <tr> <td><code>PMEV_STANDBYREQ</code></td> <td>suspend system</td> <td>standby request</td> </tr> <tr> <td><code>PMEV_SUSPENDREQ</code></td> <td>suspend system</td> <td>suspend request</td> </tr> <tr> <td><code>PMEV_USERSUSPENDREQ</code></td> <td>suspend system</td> <td>user suspend request</td> </tr> <tr> <td><code>PMEV_CRITSUSPEND</code></td> <td>suspend system</td> <td>critical suspend request</td> </tr> <tr> <td><code>PMEV_NORMRESUME</code></td> <td>resume system</td> <td>normal resume</td> </tr> <tr> <td><code>PMEV_CRITRESUME</code></td> <td>resume system</td> <td>critical resume</td> </tr> <tr> <td><code>PMEV_STANDBYRESUME</code></td> <td>resume system</td> <td>standby resume</td> </tr> <tr> <td><code>PMEV_BATTERYLOW</code></td> <td>notify message</td> <td>battery low</td> </tr> <tr> <td><code>PMEV_UPDATETIME</code></td> <td>adjust clock</td> <td>update time</td> </tr> </table> </li>
</ol> <h2>SEE ALSO</h2>
<p>apm(8), zzz(8)</p> <h2>AUTHORS</h2>
<p>Tatsumi Hosokawa &lt;<a href="mailto:hosokawa@jp.FreeBSD.org">hosokawa@jp.FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>WARNING! Many, if not most, of the implementations of APM-bios in laptops today are buggy. You may be putting your LCD-display and batteries at a risk by using this interface. (The reason this is not a problem for MS-Windows is that they use the real-mode interface.) If you see any weird behavior from your system with this code in use, unplug the power and batteries ASAP, if not immediately, and disable this code.</p>
<p>We are very interested in getting this code working, so please send your observations of any anomalous behavior to us.</p>
<p>When <code>apm</code> is active, calling the BIOS setup routine by using hot-keys, may cause serious trouble when resuming the system. BIOS setup programs should be called during bootstrap, or from DOS.</p>
<p>Some APM implementations cannot handle events such as pushing the power button or closing the cover. On such implementations, the system <var>must</var> be suspended <var>only</var> by using apm(8) or zzz(8).</p>
<p>Disk spin-down, LCD backlight control, and power on demand have not been supported on the current version.</p>
