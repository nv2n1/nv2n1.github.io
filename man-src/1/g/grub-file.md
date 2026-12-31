---

title: "grub-file(1)"
name: "grub-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-file/"
description: "grub-file – check file type"
---

<p>grub-file – check file type</p> <h2>SYNOPSIS</h2>
<pre><code>file OPTIONS FILE</code></pre><h2>DESCRIPTION</h2>
<p>Check if FILE is of specified type.</p>
<dl> 
<dt><b>--is-i386-xen-pae-domu</b></dt> 
<dd>Check if FILE can be booted as i386 PAE Xen unprivileged guest kernel</dd> 
<dt><b>--is-x86_64-xen-domu</b></dt> 
<dd>Check if FILE can be booted as x86_64 Xen unprivileged guest kernel</dd> 
<dt><b>--is-x86-xen-dom0</b></dt> 
<dd>Check if FILE can be used as Xen x86 privileged guest kernel</dd> 
<dt><b>--is-x86-multiboot</b></dt> 
<dd>Check if FILE can be used as x86 multiboot kernel</dd>
</dl>
<p><b>--is-x86-multiboot2</b> Check if FILE can be used as x86 multiboot2 kernel</p>
<dl> 
<dt><b>--is-arm-linux</b></dt> 
<dd>Check if FILE is ARM Linux</dd> 
<dt><b>--is-arm64-linux</b></dt> 
<dd>Check if FILE is ARM64 Linux</dd> 
<dt><b>--is-ia64-linux</b></dt> 
<dd>Check if FILE is IA64 Linux</dd> 
<dt><b>--is-mips-linux</b></dt> 
<dd>Check if FILE is MIPS Linux</dd> 
<dt><b>--is-mipsel-linux</b></dt> 
<dd>Check if FILE is MIPSEL Linux</dd> 
<dt><b>--is-sparc64-linux</b></dt> 
<dd>Check if FILE is SPARC64 Linux</dd> 
<dt><b>--is-powerpc-linux</b></dt> 
<dd>Check if FILE is POWERPC Linux</dd> 
<dt><b>--is-x86-linux</b></dt> 
<dd>Check if FILE is x86 Linux</dd> 
<dt><b>--is-x86-linux32</b></dt> 
<dd>Check if FILE is x86 Linux supporting 32-bit protocol</dd> 
<dt><b>--is-x86-kfreebsd</b></dt> 
<dd>Check if FILE is x86 kFreeBSD</dd> 
<dt><b>--is-i386-kfreebsd</b></dt> 
<dd>Check if FILE is i386 kFreeBSD</dd> 
<dt><b>--is-x86_64-kfreebsd</b></dt> 
<dd>Check if FILE is x86_64 kFreeBSD</dd> 
<dt><b>--is-x86-knetbsd</b></dt> 
<dd>Check if FILE is x86 kNetBSD</dd> 
<dt><b>--is-i386-knetbsd</b></dt> 
<dd>Check if FILE is i386 kNetBSD</dd>
</dl>
<p><b>--is-x86_64-knetbsd</b> Check if FILE is x86_64 kNetBSD</p>
<dl> 
<dt><b>--is-i386-efi</b></dt> 
<dd>Check if FILE is i386 EFI file</dd> 
<dt><b>--is-x86_64-efi</b></dt> 
<dd>Check if FILE is x86_64 EFI file</dd> 
<dt><b>--is-ia64-efi</b></dt> 
<dd>Check if FILE is IA64 EFI file</dd> 
<dt><b>--is-arm64-efi</b></dt> 
<dd>Check if FILE is ARM64 EFI file</dd> 
<dt><b>--is-arm-efi</b></dt> 
<dd>Check if FILE is ARM EFI file</dd> 
<dt><b>--is-riscv32-efi</b></dt> 
<dd>Check if FILE is RISC-V 32bit EFI file</dd> 
<dt><b>--is-riscv64-efi</b></dt> 
<dd>Check if FILE is RISC-V 64bit EFI file</dd> 
<dt><b>--is-hibernated-hiberfil</b></dt> 
<dd>Check if FILE is hiberfil.sys in hibernated state</dd> 
<dt><b>--is-x86_64-xnu</b></dt> 
<dd>Check if FILE is x86_64 XNU (Mac OS X kernel)</dd> 
<dt><b>--is-i386-xnu</b></dt> 
<dd>Check if FILE is i386 XNU (Mac OS X kernel)</dd> 
<dt><b>--is-xnu-hibr</b></dt> 
<dd>Check if FILE is XNU (Mac OS X kernel) hibernated image</dd> 
<dt><b>--is-x86-bios-bootsector</b></dt> 
<dd>Check if FILE is BIOS bootsector</dd>
</dl>
<p><b>-h</b>, <b>--help</b> Display this help and exit. <b>-u</b>, <b>--usage</b> Display the usage of this command and exit.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>grub-file</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-file</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-file</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
