---

title: "grub-mkrescue(1)"
name: "grub-mkrescue"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mkrescue/"
description: "grub-mkrescue – make a GRUB rescue image"
---

<p>grub-mkrescue – make a GRUB rescue image</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mkrescue [OPTION...] [OPTION] SOURCE...</code></pre><h2>DESCRIPTION</h2>
<p>Make GRUB CD-ROM, disk, pendrive and floppy bootable image.</p>
<dl> 
<dt><b>--appended-signature-size</b>=<i>SIZE</i></dt> 
<dd>Add a note segment reserving SIZE bytes for an appended signature</dd> 
<dt><b>--compress</b>=<i>no</i>|xz|gz|lzo</dt> 
<dd>compress GRUB files [optional]</dd> 
<dt><b>--disable-cli</b></dt> 
<dd>disabled command line interface access</dd> 
<dt><b>--disable-shim-lock</b></dt> 
<dd>disable shim_lock verifier</dd> 
<dt><b>--dtb</b>=<i>FILE</i></dt> 
<dd>embed a specific DTB</dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>DIR</i></dt> 
<dd>use images and modules under DIR [default=/usr/lib/grub/&lt;platform&gt;]</dd> 
<dt><b>--fonts</b>=<i>FONTS</i></dt> 
<dd>install FONTS [default=unicode]</dd> 
<dt><b>--install-modules</b>=<i>MODULES</i></dt> 
<dd>install only MODULES and their dependencies [default=all]</dd> 
<dt><b>-k</b>, <b>--pubkey</b>=<i>FILE</i></dt> 
<dd>embed FILE as public key for signature checking</dd> 
<dt><b>--locale-directory</b>=<i>DIR</i> use translations under DIR</dt> 
<dd>[default=/usr/share/locale]</dd> 
<dt><b>--locales</b>=<i>LOCALES</i></dt> 
<dd>install only LOCALES [default=all]</dd> 
<dt><b>--modules</b>=<i>MODULES</i></dt> 
<dd>pre-load specified modules MODULES</dd> 
<dt><b>--sbat</b>=<i>FILE</i></dt> 
<dd>SBAT metadata</dd> 
<dt><b>--themes</b>=<i>THEMES</i></dt> 
<dd>install THEMES [default=starfield]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt><b>-x</b>, <b>--x509key</b>=<i>FILE</i></dt> 
<dd>embed FILE as an x509 certificate for appended signature checking</dd> 
<dt><b>--arcs-boot</b></dt> 
<dd>enable ARCS (big-endian mips machines, mostly SGI) boot. Disables HFS+, APM, sparc64 and boot as disk image for i386-pc</dd> 
<dt><b>--core-compress</b>=<i>xz</i>|none|auto</dt> 
<dd>choose the compression to use for core image</dd> 
<dt><b>--label-bgcolor</b>=<i>COLOR</i></dt> 
<dd>use COLOR for label background</dd> 
<dt><b>--label-color</b>=<i>COLOR</i></dt> 
<dd>use COLOR for label</dd> 
<dt><b>--label-font</b>=<i>FILE</i></dt> 
<dd>use FILE as font for label</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE [required]</dd> 
<dt><b>--product-name</b>=<i>STRING</i></dt> 
<dd>use STRING as product name</dd> 
<dt><b>--product-version</b>=<i>STRING</i></dt> 
<dd>use STRING as product version</dd> 
<dt><b>--rom-directory</b>=<i>DIR</i></dt> 
<dd>save ROM images in DIR [optional]</dd> 
<dt><b>--sparc-boot</b></dt> 
<dd>enable sparc boot. Disables HFS+, APM, ARCS and boot as disk image for i386-pc</dd> 
<dt><b>--xorriso</b>=<i>FILE</i></dt> 
<dd>use FILE as xorriso [optional]</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>Generates a bootable CD/USB/floppy image. Arguments other than options to this program are passed to xorriso, and indicate source files, source directories, or any of the mkisofs options listed by the output of `xorriso <b>-as</b> mkisofs <b>-help</b>'.</p>
<p>Option <b>--</b> switches to native xorriso command mode.</p>
<p>Mail xorriso support requests to &lt;bug-xorriso@gnu.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grub-mkimage/">grub-mkimage</a></b>(1)</p>
<p>The full documentation for <b>grub-mkrescue</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mkrescue</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mkrescue</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
