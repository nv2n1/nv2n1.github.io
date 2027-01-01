---
title: "kld(4)"
name: "kld"
section: "4"
letter: "k"
url: "/docs/linux/man/4-kld/"
description: "kld – dynamic kernel linker facility"
---

<p><code>kld</code> – dynamic kernel linker facility</p> <h2>DESCRIPTION</h2>
<p>The LKM (Loadable Kernel Modules) facility has been deprecated in FreeBSD 3.0 and above in favor of the <code>kld</code> interface. This interface, like its predecessor, allows the system administrator to dynamically add and remove functionality from a running system. This ability also helps software developers to develop new parts of the kernel without constantly rebooting to test their changes.</p>
<p>Various types of modules can be loaded into the system. There are several defined module types, listed below, which can be added to the system in a predefined way. In addition, there is a generic type, for which the module itself handles loading and unloading.</p>
<p>The FreeBSD system makes extensive use of loadable kernel modules, and provides loadable versions of most file systems, the NFS client and server, all the screen-savers, and the iBCS2 and Linux emulators. <code>kld</code> modules are placed by default in the /boot/kernel directory along with their matching kernel.</p>
<p>The <code>kld</code> interface is used through the kldload(8), kldunload(8) and kldstat(8) programs.</p>
<p>The kldload(8) program can load either a.out(5) or ELF formatted loadable modules. The kldunload(8) program unloads any given loaded module, if no other module is dependent upon the given module. The kldstat(8) program is used to check the status of the modules currently loaded into the system.</p>
<p>Kernel modules may only be loaded or unloaded if the system security level <var>kern.securelevel</var> is less than one.</p> <h2>MODULE TYPES</h2>
<dl> 
<dt><i>Device Driver modules</i></dt> 
<dd>New block and character device drivers may be loaded into the system with <code>kld</code>. Device nodes for the loaded drivers are automatically created when a module is loaded and destroyed when it is unloaded by devfs(5). You can specify userland programs that will run when new devices become available as a result of loading modules, or existing devices go away when modules are unloaded, by configuring devd(8).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/boot/kernel</dt> 
<dd>directory containing module binaries built for the kernel also residing in the directory.</dd> 
<dt>/usr/include/sys/module.h</dt> 
<dd>file containing definitions required to compile a <code>kld</code> module</dd> 
<dt>/usr/share/examples/kld</dt> 
<dd>example source code implementing a sample kld module</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kldfind/">kldfind</a>(2), <a href="/docs/linux/man/2-kldfirstmod/">kldfirstmod</a>(2), <a href="/docs/linux/man/2-kldload/">kldload</a>(2), <a href="/docs/linux/man/2-kldnext/">kldnext</a>(2), <a href="/docs/linux/man/2-kldstat/">kldstat</a>(2), <a href="/docs/linux/man/2-kldunload/">kldunload</a>(2), devfs(5), devd(8), kldload(8), kldstat(8), kldunload(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>kld</code> facility appeared in FreeBSD 3.0 and was designed as a replacement for the <code>lkm</code> facility, which was similar in functionality to the loadable kernel modules facility provided by SunOS 4.1.3.</p> <h2>AUTHORS</h2>
<p>The <code>kld</code> facility was originally implemented by Doug Rabson &lt;<a href="mailto:dfr@FreeBSD.org">dfr@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>If a module B, is dependent on another module A, but is not compiled with module A as a dependency, then kldload(8) fails to load module B, even if module A is already present in the system.</p>
<p>If multiple modules are dependent on module A, and are compiled with module A as a dependency, then kldload(8) loads an instance of module A when any of the modules are loaded.</p>
<p>If a custom entry point is used for a module, and the module is compiled as an ‘ELF’ binary, then kldload(8) fails to execute the entry point.</p>
<p>kldload(8) points the user to read dmesg(8) for any error encountered while loading a module.</p>
<p>When system internal interfaces change, old modules often cannot detect this, and such modules when loaded will often cause crashes or mysterious failures.</p>
