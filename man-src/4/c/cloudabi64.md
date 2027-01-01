---
title: "cloudabi64(4)"
name: "cloudabi64"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cloudabi64/"
description: "cloudabi, cloudabi32, cloudabi64 – CloudABI support"
---

<p><code>cloudabi</code>, <code>cloudabi32</code>, <code>cloudabi64</code> – CloudABI support</p> <h2>SYNOPSIS</h2>
<p>Support for 32-bit CloudABI executables can be compiled into the kernel by adding this line to the kernel configuration file:</p><p>options COMPAT_CLOUDABI32</p><p>Similarly, support for 64-bit CloudABI executables can be enabled by adding this line:</p><p>options COMPAT_CLOUDABI64</p><p>CloudABI support can also be loaded at boot time from <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>cloudabi_load="YES"
cloudabi32_load="YES"
cloudabi64_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>CloudABI is a POSIX-like pure capability-based runtime environment, similar to capsicum(4). It can be used to develop applications that are cross-platform, easier to test, and hardened against security exploits.</p>
<p>Support for CloudABI on FreeBSD consists of three separate kernel modules. The <code>cloudabi</code> kernel module implements all of the system calls that do not depend on data structures that differ between hardware architectures.</p>
<p>The <code>cloudabi32</code> and <code>cloudabi64</code> kernel modules provide implementations of all of the machine-dependent system calls, assuming that pointers stored in data structures are either 32 bits or 64 bits in size. These modules also provide the image activators that load and start ELF executables.</p>
<p>Though the <code>cloudabi</code> module can be loaded on any architecture supported by FreeBSD, the <code>cloudabi32</code> module is only available on amd64, arm64, armv6, armv7 and i386. The same holds for the <code>cloudabi64</code> module, which is only available for amd64 and arm64.</p>
<p>A full cross compilation toolchain for CloudABI is available in the devel/cloudabi-toolchain port.</p>
<p>The sysutils/cloudabi-utils port provides the cloudabi-run(1) utility. cloudabi-run(1) can be used to safely execute CloudABI processes with access to a restricted set of resources.</p> <h2>SEE ALSO</h2>
<p>cloudabi-run(1), capsicum(4), linux(4), <a href="/docs/linux/man/5-elf/">elf</a>(5)</p>
<p>CloudABI for FreeBSD: https://nuxi.nl/cloudabi/freebsd/.</p>
<p>cloudlibc on GitHub: https://github.com/NuxiNL/cloudlibc.</p>
<p>The CloudABI Ports Collection on GitHub: https://github.com/NuxiNL/cloudabi-ports.</p> <h2>HISTORY</h2>
<p>CloudABI support first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>Nuxi: https://nuxi.nl/.</p>
