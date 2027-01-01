---
title: "dcons(4)"
name: "dcons"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dcons/"
description: "dcons – dumb console device driver"
---

<p><code>dcons</code> – dumb console device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>options GDB device firewire device dcons</p><p>Alternatively, to load the driver as a module at boot time, place the following line in your kernel configuration file:</p><p>options GDB</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><p>dcons_load="YES"</p><h2>DESCRIPTION</h2>
<p>The <code>dcons</code> device is a simple console device which just reads from and writes to an allocated buffer for input and output respectively. It is of no use by itself and it is supposed that the buffer is accessed via a bus like firewire(4) or kvm(3) for interaction.</p>
<p>The buffer consists of 4 channels. There are 2 ports, one for the console TTY and another is GDB port, then each port has an input channel and an output channel.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/dcons</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ttys</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>If you want to run <a href="/docs/linux/man/8-getty/">getty</a>(8) on <code>dcons</code>, insert the following line into ttys(5) and send a <code>HUP</code> signal to <a href="/docs/linux/man/8-init/">init</a>(8) using <a href="/docs/linux/man/1-kill/">kill</a>(1).</p> <pre>dcons	&quot;/usr/libexec/getty std.9600&quot;	vt100	on  secure</pre> <p>Once the fwohci(4) device is initialized to allow physical access, the buffer can be accessed from another host via a firewire(4) bus using the dconschat(8) application. See dconschat(8) for more details.</p>
<p>If you want to use <code>dcons</code> as a <a href="/docs/linux/man/1-gdb/">gdb</a>(1) port, add the following line into <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>dcons_gdb=&quot;1&quot;</pre> <h2>SEE ALSO</h2>
<p>dcons_crom(4), ddb(4), firewire(4), fwohci(4), gdb(4), ttys(5), conscontrol(8), dconschat(8), fwcontrol(8)</p> <h2>AUTHORS</h2>
<p>Hidetoshi Shimokawa &lt;<a href="mailto:simokawa@FreeBSD.org">simokawa@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>This driver is currently under development.</p>
