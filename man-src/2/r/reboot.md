---

title: "reboot(2)"
name: "reboot"
section: "2"
letter: "r"
url: "/docs/linux/man/2-reboot/"
description: "reboot – reboot or enable/disable Ctrl-Alt-Del"
---

<p>reboot – reboot or enable/disable Ctrl-Alt-Del</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>/* Since Linux 2.1.30 there are symbolic names LINUX_REBOOT_*
   for the constants and a fourth argument to the call: */
#include &lt;linux/reboot.h&gt;  /* Definition of LINUX_REBOOT_* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_reboot, int magic, int magic2, int op, void *arg);
/* Under glibc and most alternative libc's (including uclibc, dietlibc,
   musl and a few others), some of the constants involved have gotten
   symbolic names RB_*, and the library call is a 1-argument
   wrapper around the system call: */
#include &lt;sys/reboot.h&gt;    /* Definition of RB_* constants */
#include &lt;unistd.h&gt;
int reboot(int op);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>reboot</b>() call reboots the system, or enables/disables the reboot keystroke (abbreviated CAD, since the default is Ctrl-Alt-Delete; it can be changed using <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1)).</p>
<p>This system call fails (with the error <b>EINVAL</b>) unless <i>magic</i> equals <b>LINUX_REBOOT_MAGIC1</b> (that is, 0xfee1dead) and <i>magic2</i> equals <b>LINUX_REBOOT_MAGIC2</b> (that is, 0x28121969). However, since Linux 2.1.17 also <b>LINUX_REBOOT_MAGIC2A</b> (that is, 0x05121996) and since Linux 2.1.97 also <b>LINUX_REBOOT_MAGIC2B</b> (that is, 0x16041998) and since Linux 2.5.71 also <b>LINUX_REBOOT_MAGIC2C</b> (that is, 0x20112000) are permitted as values for <i>magic2</i>. (The hexadecimal values of these constants are meaningful.)</p>
<p>The <i>op</i> argument can have the following values:</p>
<dl> 
<dt><b>LINUX_REBOOT_CMD_CAD_OFF</b></dt> 
<dd>(<b>RB_DISABLE_CAD</b>, 0). CAD is disabled. This means that the CAD keystroke will cause a <b>SIGINT</b> signal to be sent to init (process 1), whereupon this process may decide upon a proper action (maybe: kill all processes, sync, reboot).</dd> 
<dt><b>LINUX_REBOOT_CMD_CAD_ON</b></dt> 
<dd>(<b>RB_ENABLE_CAD</b>, 0x89abcdef). CAD is enabled. This means that the CAD keystroke will immediately cause the action associated with <b>LINUX_REBOOT_CMD_RESTART</b>.</dd> 
<dt><b>LINUX_REBOOT_CMD_HALT</b></dt> 
<dd>(<b>RB_HALT_SYSTEM</b>, 0xcdef0123; since Linux 1.1.76). The message &quot;System halted.&quot; is printed, and the system is halted. Control is given to the ROM monitor, if there is one. If not preceded by a <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), data will be lost.</dd> 
<dt><b>LINUX_REBOOT_CMD_KEXEC</b></dt> 
<dd>(<b>RB_KEXEC</b>, 0x45584543, since Linux 2.6.13). Execute a kernel that has been loaded earlier with <b><a href="/docs/linux/man/2-kexec_load/">kexec_load</a></b>(2). This option is available only if the kernel was configured with <b>CONFIG_KEXEC</b>.</dd> 
<dt><b>LINUX_REBOOT_CMD_POWER_OFF</b></dt> 
<dd>(<b>RB_POWER_OFF</b>, 0x4321fedc; since Linux 2.1.30). The message &quot;Power down.&quot; is printed, the system is stopped, and all power is removed from the system, if possible. If not preceded by a <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), data will be lost.</dd> 
<dt><b>LINUX_REBOOT_CMD_RESTART</b></dt> 
<dd>(<b>RB_AUTOBOOT</b>, 0x1234567). The message &quot;Restarting system.&quot; is printed, and a default restart is performed immediately. If not preceded by a <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), data will be lost.</dd> 
<dt><b>LINUX_REBOOT_CMD_RESTART2</b></dt> 
<dd>(0xa1b2c3d4; since Linux 2.1.30). The message &quot;Restarting system with command '%s'&quot; is printed, and a restart (using the command string given in <i>arg</i>) is performed immediately. If not preceded by a <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), data will be lost.</dd> 
<dt><b>LINUX_REBOOT_CMD_SW_SUSPEND</b></dt> 
<dd>(<b>RB_SW_SUSPEND</b>, 0xd000fce1; since Linux 2.5.18). The system is suspended (hibernated) to disk. This option is available only if the kernel was configured with <b>CONFIG_HIBERNATION</b>.</dd>
</dl>
<p>Only the superuser may call <b>reboot</b>().</p>
<p>The precise effect of the above actions depends on the architecture. For the i386 architecture, the additional argument does not do anything at present (2.1.122), but the type of reboot can be determined by kernel command-line arguments (&quot;reboot=...&quot;) to be either warm or cold, and either hard or through the BIOS.</p> <h3>Behavior inside PID namespaces</h3>
<p>Since Linux 3.4, if <b>reboot</b>() is called from a PID namespace other than the initial PID namespace with one of the <i>op</i> values listed below, it performs a &quot;reboot&quot; of that namespace: the &quot;init&quot; process of the PID namespace is immediately terminated, with the effects described in <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</p>
<p>The values that can be supplied in <i>op</i> when calling <b>reboot</b>() in this case are as follows:</p>
<dl> 
<dt><b>LINUX_REBOOT_CMD_RESTART</b></dt> 
 
<dt><b>LINUX_REBOOT_CMD_RESTART2</b></dt> 
<dd>The &quot;init&quot; process is terminated, and <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) in the parent process reports that the child was killed with a <b>SIGHUP</b> signal.</dd> 
<dt><b>LINUX_REBOOT_CMD_POWER_OFF</b></dt> 
 
<dt><b>LINUX_REBOOT_CMD_HALT</b></dt> 
<dd>The &quot;init&quot; process is terminated, and <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) in the parent process reports that the child was killed with a <b>SIGINT</b> signal.</dd>
</dl>
<p>For the other <i>op</i> values, <b>reboot</b>() returns -1 and <i>errno</i> is set to <b>EINVAL</b>.</p> <h2>RETURN VALUE</h2>
<p>For the values of <i>op</i> that stop or restart the system, a successful call to <b>reboot</b>() does not return. For the other <i>op</i> values, zero is returned on success. In all cases, -1 is returned on failure, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Problem with getting user-space data under <b>LINUX_REBOOT_CMD_RESTART2</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Bad magic numbers or <i>op</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege to call <b>reboot</b>(); the caller must have the <b>CAP_SYS_BOOT</b> inside its user namespace.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/2-kexec_load/">kexec_load</a></b>(2), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), <b><a href="/docs/linux/man/7-bootparam/">bootparam</a></b>(7), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/8-ctrlaltdel/">ctrlaltdel</a></b>(8), <b><a href="/docs/linux/man/8-halt/">halt</a></b>(8), <b><a href="/docs/linux/man/8-shutdown/">shutdown</a></b>(8)</p>
