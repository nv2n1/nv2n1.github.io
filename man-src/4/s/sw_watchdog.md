---
title: "SW_WATCHDOG(4)"
name: "sw_watchdog"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sw_watchdog/"
description: "watchdog – hardware and software watchdog"
---

<p><code>watchdog</code> – hardware and software watchdog</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/watchdog.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>watchdog</code> facility is used for controlling hardware and software watchdogs.</p>
<p>The device /dev/fido supports several optional <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls for configuration, and responds to a single operational ioctl call, <code>WDIOCPATPAT</code>. It takes a single argument which represents a timeout value specified as a power of two nanoseconds, or-ed with a flag selecting active or passive control of the watchdog.</p>
<p><code>WD_ACTIVE</code> indicates that the <code>watchdog</code> will be kept from timing out from userland, for instance by the watchdogd(8) daemon. <code>WD_PASSIVE</code> indicates that the <code>watchdog</code> will be kept from timing out from the kernel.</p>
<p>The <code>WDIOCPATPAT</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call will return success if just one of the available watchdog(9) implementations supports setting the timeout to the specified timeout. This means that at least one watchdog is armed. By default, this will be a hardware watchdog if one is present, but if no hardware watchdog is able to process the request, a default software watchdog is enabled. If the call fails, for instance if none of watchdog(9) implementations support the timeout length, all watchdogs are disabled and must be explicitly re-enabled.</p>
<p>To disable the watchdogs pass <code>WD_TO_NEVER</code>. If disarming the watchdog(s) failed an error is returned. The watchdog might still be armed!</p>
<p>The optional configuration ioctl commands are listed here, along with the type of the parameter used. Examples of their use can be found in watchdogd(8).</p>
<dl> 
<dt><code>WDIOC_SETTIMEOUT</code> <var>int</var></dt> 
<dd>set/reset the timer</dd> 
<dt><code>WDIOC_GETTIMEOUT</code> <var>int</var></dt> 
<dd>get total timeout</dd> 
<dt><code>WDIOC_GETTIMELEFT</code> <var>int</var></dt> 
<dd>get time left</dd> 
<dt><code>WDIOC_GETPRETIMEOUT</code> <var>int</var></dt> 
<dd>get the pre-timeout</dd> 
<dt><code>WDIOC_SETPRETIMEOUT</code> <var>int</var></dt> 
<dd>set the pre-timeout</dd> 
<dt><code>WDIOC_SETPRETIMEOUTACT</code> <var>int</var></dt> 
<dd>Set the action when a pre-timeout occurs (see <code>WD_SOFT_*</code> below).</dd> 
<dt><code>WDIOC_SETSOFT</code> <var>int</var></dt> 
<dd>Use an internal software watchdog instead of hardware. There is also an external software watchdog, which is used by default if no hardware watchdog was attached.</dd> 
<dt><code>WDIOC_SETSOFTTIMEOUTACT</code> <var>int</var></dt> 
<dd>Set the action whan a soft timeout occurs.</dd>
</dl>
<p>The actions that may be specified for the pre-timeout or the internal software watchdog are listed here. Multiple actions can be specified by ORing values together.</p>
<dl> 
<dt><code>WD_SOFT_PANIC</code></dt> 
<dd>panic</dd> 
<dt><code>WD_SOFT_DDB</code></dt> 
<dd>enter debugger</dd> 
<dt><code>WD_SOFT_LOG</code></dt> 
<dd>log(9)</dd> 
<dt><code>WD_SOFT_PRINT</code></dt> 
<dd>printf(9)</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>WDIOCPATPAT</code> ioctl returns zero on success and non-zero on failure.</p>
<dl> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>No watchdog present in the kernel or none of the watchdogs supports the requested timeout value (timeout value other than 0).</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>Watchdog could not be disabled (timeout value of 0).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Invalid flag combination passed.</dd>
</dl>
<p>The configuration ioctl operations return zero on success and non-zero on failure.</p> <h2>EXAMPLES</h2> <pre>#include &lt;paths.h&gt;
#include &lt;sys/watchdog.h&gt;

#define WDPATH	&quot;/dev/&quot; _PATH_WATCHDOG
int wdfd = -1;

static void
wd_init(void)
{
	wdfd = open(WDPATH, O_RDWR);
	if (wdfd == -1)
		err(1, WDPATH);
}
static void
wd_reset(u_int timeout)
{
	if (ioctl(wdfd, WDIOCPATPAT, &amp;timeout) == -1)
		err(1, &quot;WDIOCPATPAT&quot;);
}

/* in main() */
wd_init();
wd_reset(WD_ACTIVE|WD_TO_8SEC);
/* potential freeze point */
wd_reset(WD_TO_NEVER);</pre> <p>Enables a watchdog to recover from a potentially freezing piece of code.</p>

<p><code>options SW_WATCHDOG</code></p>
<p>in your kernel config forces a software watchdog in the kernel to be configured even if a hardware watchdog is configured, dropping to KDB or panicking when firing, depending on the KDB and KDB_UNATTENDED kernel configuration options.</p> <h2>SEE ALSO</h2>
<p>watchdogd(8), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>watchdog</code> code first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>The <code>watchdog</code> facility was written by Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;. The software watchdog code and this manual page were written by Sean Kelly &lt;<a href="mailto:smkelly@FreeBSD.org">smkelly@FreeBSD.org</a>&gt;. Some contributions were made by Jeff Roberson &lt;<a href="mailto:jeff@FreeBSD.org">jeff@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>WD_PASSIVE</code> option has not yet been implemented.</p>
