---
title: "arch-test(1)"
name: "arch-test"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arch-test/"
description: "arch-test – detect architectures your kernel can run binaries of"
---

<p>arch-test – detect architectures your kernel can run binaries of</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>arch-test</b> [<b>-n</b>]</dt> 
<dd>enumerates the architectures</dd> 
<dt><b>arch-test</b> [<b>-n</b>]<b> </b>[<b>-c</b> <b><i>&lt;chroot&gt;</i></b>]<b> </b><i>&lt;arch&gt;</i></dt> 
<dd>tests a single arch</dd>
</dl><h2>DESCRIPTION</h2>
<p>When called without an argument, <b>arch-test</b> outputs the list of architectures executable by your running kernel, one per line, using Debian arch names. <i>Libc</i> or other libraries are neither needed nor checked — an arch is listed if its machine code can be executed and the appropriate syscall ABI is supported by the kernel. This means, you can run these architectures in a <i>chroot</i> or a container, execute them using multiarch, run static binaries, etc. The ability to run additional architectures can be gained via <i>binfmt</i>s on Linux, Linux emulation on BSD, etc.</p>
<p>An architecture is considered runnable only if your kernel can run <i>unmodified</i> binaries, without extra steps such as recompiling (Raspbian armhf) or using <b>brandelf</b> on binaries you'd want to run (FreeBSD emulation of Linux). Also, as Debian requires 686 on i386 as of the stretch release, 686 support is checked for.</p>
<p>If <b>-n</b> is specified, <b>arch-test</b> will try to disable known emulators (currently <b>qemu</b> and <b>wine</b>). Note that a whole-machine emulator appears to be native as far as the kernel is concerned.</p>
<p>With <b>-c</b> <i>&lt;chroot&gt;</i>, the test is done inside a given chroot (qemu-user before 2.12 required the interpreter to live <i>inside</i> the chroot). Root privileges are required here.</p>
<p>When called with an arch name as an argument, <b>arch-test</b> tests the specified architecture. A human-friendly message will be printed, and the exit code can be:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>congratulations, the arch can be run on your kernel</dd> 
<dt><b>1</b></dt> 
<dd>failure</dd> 
<dt><b>2</b></dt> 
<dd>cannot check — <b>arch-test</b> lacks a helper for this arch  </dd> 
<dt>(Shell hint: with <i>set -e</i> you write: <i>ret=0; arch-test $ARCH || ret=$?</i>)</dt> 

</dl> <h3>Helper programs</h3>
<p>The detection is done by small programs located in <i>/usr/libexec/arch-test/</i>. These programs check whether the running kernel can execute binaries of a given architecture. When run, if successful, each such program prints <i>&quot;ok&quot;</i> on stdout and returns exit code 0.</p>
<p>When the check fails, these helper programs may die horribly — always with a non-zero exit code. Usually the kernel will notice the incompatibility and nicely abort the attempt, but in some near-miss cases the failure is more messy, such as <i>SIGILL</i> or <i>SIGSEGV</i>. If you want to run the helpers directly, you'd want to redirect <i>stderr</i> to <i>/dev/null</i> and to disable core dumps (<b>ulimit -c 0</b>).</p>
