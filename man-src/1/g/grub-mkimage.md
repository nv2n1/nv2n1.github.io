---

title: "grub-mkimage(1)"
name: "grub-mkimage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkimage/"
description: "grub-mkimage – make a bootable image of GRUB"
---

<p>grub-mkimage – make a bootable image of GRUB</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mkimage [OPTION...] [OPTION]... [MODULES]</code></pre><h2>DESCRIPTION</h2>
<p>Make a bootable image of GRUB.</p>
<dl> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>embed FILE as an early config</dd> 
<dt><b>-C</b>, <b>--compression=</b>(xz|none|auto)</dt> 
<dd>choose the compression to use for core image</dd> 
<dt><b>--disable-cli</b></dt> 
<dd>disable command line interface access</dd> 
<dt><b>--disable-shim-lock</b></dt> 
<dd>disable shim_lock verifier</dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>DIR</i></dt> 
<dd>use images and modules under DIR [default=/usr/lib/grub/&lt;platform&gt;]</dd> 
<dt><b>-D</b>, <b>--dtb</b>=<i>FILE</i></dt> 
<dd>embed FILE as a device tree (DTB)</dd> 
<dt><b>-k</b>, <b>--pubkey</b>=<i>FILE</i></dt> 
<dd>embed FILE as public key for PGP signature checking</dd> 
<dt><b>-m</b>, <b>--memdisk</b>=<i>FILE</i></dt> 
<dd>embed FILE as a memdisk image</dd>
</dl>
<p>Implies `-p (memdisk)/boot/grub' and overrides</p>
<dl> 
<dt>any prefix supplied previously, but the prefix</dt> 
<dd>itself can be overridden by later options</dd> 
<dt><b>-n</b>, <b>--note</b></dt> 
<dd>add NOTE segment for CHRP IEEE1275</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>output a generated image to FILE [default=stdout]</dd> 
<dt><b>-O</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>generate an image in FORMAT available formats: i386-coreboot, i386-multiboot, i386-pc, i386-xen_pvh, i386-pc-pxe, i386-pc-eltorito, i386-efi, i386-ieee1275, i386-qemu, x86_64-efi, i386-xen, x86_64-xen, mipsel-yeeloong-flash, mipsel-fuloong2f-flash, mipsel-loongson-elf, powerpc-ieee1275, sparc64-ieee1275-raw, sparc64-ieee1275-cdcore, sparc64-ieee1275-aout, ia64-efi, mips-arc, mipsel-arc, mipsel-qemu_mips-elf, mips-qemu_mips-flash, mipsel-qemu_mips-flash, mips-qemu_mips-elf, arm-uboot, arm-coreboot-vexpress, arm-coreboot-veyron, arm-efi, arm64-efi, loongarch64-efi, riscv32-efi, riscv64-efi</dd> 
<dt><b>-p</b>, <b>--prefix</b>=<i>DIR</i></dt> 
<dd>set prefix directory</dd> 
<dt><b>-s</b>, <b>--sbat</b>=<i>FILE</i></dt> 
<dd>SBAT metadata</dd> 
<dt><b>-S</b>, <b>--appended-signature-size</b>=<i>SIZE</i></dt> 
<dd>Add a note segment reserving SIZE bytes for an appended signature</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt><b>-x</b>, <b>--x509key</b>=<i>FILE</i></dt> 
<dd>embed FILE as an x509 certificate for appended signature checking</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-install/">grub-install</a></b>(8), <b><a href="/docs/linux/man/1-grub-mkrescue/">grub-mkrescue</a></b>(1), <b>grub-mknetdir</b>(8)</p>
<p>The full documentation for <b>grub-mkimage</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mkimage</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mkimage</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
