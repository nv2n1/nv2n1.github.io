---
title: "boot(7)"
name: "boot"
section: "7"
letter: "b"
url: "/docs/linux/man/7-boot/"
description: "boot – System bootup process based on UNIX System V Release 4"
---

<p>boot – System bootup process based on UNIX System V Release 4</p> <h2>DESCRIPTION</h2>
<p>The <b>bootup process</b> (or &quot;<b>boot sequence</b>&quot;) varies in details among systems, but can be roughly divided into phases controlled by the following components:</p>
<dl> 
<dt>(1)</dt> 
<dd>hardware</dd> 
<dt>(2)</dt> 
<dd>operating system (OS) loader</dd> 
<dt>(3)</dt> 
<dd>kernel</dd> 
<dt>(4)</dt> 
<dd>root user-space process (<b><a href="/docs/linux/man/8-init/">init</a></b>(8) and <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5))</dd> 
<dt>(5)</dt> 
<dd>boot scripts</dd>
</dl>
<p>Each of these is described below in more detail.</p> <h3>Hardware</h3>
<p>After power-on or hard reset, control is given to a program stored in read-only memory (normally PROM); for historical reasons involving the personal computer, this program is often called &quot;the <b>BIOS</b>&quot;.</p>
<p>This program normally performs a basic self-test of the machine and accesses nonvolatile memory to read further parameters. This memory in the PC is battery-backed CMOS memory, so most people refer to it as &quot;the <b>CMOS</b>&quot;; outside of the PC world, it is usually called &quot;the <b>NVRAM</b>&quot; (nonvolatile RAM).</p>
<p>The parameters stored in the NVRAM vary among systems, but as a minimum, they should specify which device can supply an OS loader, or at least which devices may be probed for one; such a device is known as &quot;the <b>boot device</b>&quot;. The hardware boot stage loads the OS loader from a fixed position on the boot device, and then transfers control to it.</p>
<dl> 
<dt>Note:</dt> 
<dd>The device from which the OS loader is read may be attached via a network, in which case, the details of booting are further specified by protocols such as DHCP, TFTP, PXE, Etherboot, etc.</dd>
</dl> <h3>OS loader</h3>
<p>The main job of the OS loader is to locate the kernel on some device, load it, and run it. Most OS loaders allow interactive use, in order to enable specification of an alternative kernel (maybe a backup in case the one last compiled isn't functioning) and to pass optional parameters to the kernel.</p>
<p>In a traditional PC, the OS loader is located in the initial 512-byte block of the boot device; this block is known as &quot;the <b>MBR</b>&quot; (Master Boot Record).</p>
<p>In most systems, the OS loader is very limited due to various constraints. Even on non-PC systems, there are some limitations on the size and complexity of this loader, but the size limitation of the PC MBR (512 bytes, including the partition table) makes it almost impossible to squeeze much functionality into it.</p>
<p>Therefore, most systems split the role of loading the OS between a primary OS loader and a secondary OS loader; this secondary OS loader may be located within a larger portion of persistent storage, such as a disk partition.</p>
<p>In Linux, the OS loader is often <b><a href="/docs/linux/man/8-grub/">grub</a></b>(8) (an alternative is <b>lilo</b>(8)).</p> <h3>Kernel</h3>
<p>When the kernel is loaded, it initializes various components of the computer and operating system; each portion of software responsible for such a task is usually considered &quot;a <b>driver</b>&quot; for the applicable component. The kernel starts the virtual memory swapper (it is a kernel process, called &quot;kswapd&quot; in a modern Linux kernel), and mounts some filesystem at the root path, <i>/</i>.</p>
<p>Some of the parameters that may be passed to the kernel relate to these activities (for example, the default root filesystem can be overridden); for further information on Linux kernel parameters, read <b><a href="/docs/linux/man/7-bootparam/">bootparam</a></b>(7).</p>
<p>Only then does the kernel create the initial user-space process, which is given the number 1 as its <b>PID</b> (process ID). Traditionally, this process executes the program <i>/sbin/init</i>, to which are passed the parameters that haven't already been handled by the kernel.</p> <h3>Root user-space process</h3>
<dl> 
<dt>Note:</dt> 
<dd>The following description applies to an OS based on UNIX System V Release 4. However, a number of widely used systems have adopted a related but fundamentally different approach known as <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), for which the bootup process is detailed in its associated <b><a href="/docs/linux/man/7-bootup/">bootup</a></b>(7).</dd>
</dl>
<p>When <i>/sbin/init</i> starts, it reads <i>/etc/inittab</i> for further instructions. This file defines what should be run when the <i>/sbin/init</i> program is instructed to enter a particular run level, giving the administrator an easy way to establish an environment for some usage; each run level is associated with a set of services (for example, run level <b>S</b> is single-user mode, and run level <b>2</b> entails running most network services).</p>
<p>The administrator may change the current run level via <b><a href="/docs/linux/man/1-init/">init</a></b>(1), and query the current run level via <b><a href="/docs/linux/man/8-runlevel/">runlevel</a></b>(8).</p>
<p>However, since it is not convenient to manage individual services by editing this file, <i>/etc/inittab</i> only bootstraps a set of scripts that actually start/stop the individual services.</p> <h3>Boot scripts</h3>
<dl> 
<dt>Note:</dt> 
<dd>The following description applies to an OS based on UNIX System V Release 4. However, a number of widely used systems (Slackware Linux, FreeBSD, OpenBSD) have a somewhat different scheme for boot scripts.</dd>
</dl>
<p>For each managed service (mail, nfs server, cron, etc.), there is a single startup script located in a specific directory (<i>/etc/init.d</i> in most versions of Linux). Each of these scripts accepts as a single argument the word &quot;start&quot; (causing it to start the service) or the word &quot;stop&quot; (causing it to stop the service). The script may optionally accept other convenience parameters (e.g., &quot;restart&quot; to stop and then start, &quot;status&quot; to display the service status, etc.). Running the script without parameters displays the possible arguments.</p> <h3>Sequencing directories</h3>
<p>To make specific scripts start/stop at specific run levels and in a specific order, there are <i>sequencing directories</i>, normally of the form <i>/etc/rc[0-6S].d</i>. In each of these directories, there are links (usually symbolic) to the scripts in the <i>/etc/init.d</i> directory.</p>
<p>A primary script (usually <i>/etc/rc</i>) is called from <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5); this primary script calls each service's script via a link in the relevant sequencing directory. Each link whose name begins with 'S' is called with the argument &quot;start&quot; (thereby starting the service). Each link whose name begins with 'K' is called with the argument &quot;stop&quot; (thereby stopping the service).</p>
<p>To define the starting or stopping order within the same run level, the name of a link contains an <b>order-number</b>. Also, for clarity, the name of a link usually ends with the name of the service to which it refers. For example, the link <i>/etc/rc2.d/S80sendmail</i> starts the <b>sendmail</b>(8) service on run level 2. This happens after <i>/etc/rc2.d/S12syslog</i> is run but before <i>/etc/rc2.d/S90xfs</i> is run.</p>
<p>To manage these links is to manage the boot order and run levels; under many systems, there are tools to help with this task (e.g., <b><a href="/docs/linux/man/8-chkconfig/">chkconfig</a></b>(8)).</p> <h3>Boot configuration</h3>
<p>A program that provides a service is often called a &quot;<b>daemon</b>&quot;. Usually, a daemon may receive various command-line options and parameters. To allow a system administrator to change these inputs without editing an entire boot script, some separate configuration file is used, and is located in a specific directory where an associated boot script may find it (<i>/etc/sysconfig</i> on older Red Hat systems).</p>
<p>In older UNIX systems, such a file contained the actual command line options for a daemon, but in modern Linux systems (and also in HP-UX), it just contains shell variables. A boot script in <i>/etc/init.d</i> reads and includes its configuration file (that is, it &quot;<b>sources</b>&quot; its configuration file) and then uses the variable values.</p> <h2>FILES</h2>
<p><i>/etc/init.d/</i>, <i>/etc/rc[S0-6].d/</i>, <i>/etc/sysconfig/</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-init/">init</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-inittab/">inittab</a></b>(5), <b><a href="/docs/linux/man/7-bootparam/">bootparam</a></b>(7), <b><a href="/docs/linux/man/7-bootup/">bootup</a></b>(7), <b><a href="/docs/linux/man/8-runlevel/">runlevel</a></b>(8), <b><a href="/docs/linux/man/8-shutdown/">shutdown</a></b>(8)</p>
