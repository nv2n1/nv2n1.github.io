---
title: "ltsp-ipxe(8)"
name: "ltsp-ipxe"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-ipxe/"
description: "ltsp ipxe – install iPXE binaries and configuration in TFTP"
---

<p><b>ltsp ipxe</b> - install iPXE binaries and configuration in TFTP</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] ipxe [-b binaries]</code></pre><h2>DESCRIPTION</h2>
<p>Generate the ltsp.ipxe configuration file and install the required iPXE binaries in /srv/tftp/ltsp: memtest.0, memtest.efi, snponly.efi and undionly.kpxe.</p>

<p>An ltsp-binaries package is available in the LTSP PPA that provides them; otherwise, some of them are automatically found in the ipxe/memtest86+ packages.</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-b</b>, <b>--binaries</b>[=<i>0|1|&quot;&quot;</i>]</dt> 
<dd>Reinstall the iPXE binaries in TFTP even if they already exist. Defaults to &quot;&quot;, which means &quot;only install the missing ones&quot;. Note that the --overwrite flag doesn't affect the binaries, they're only controlled by the --binaries flag.  </dd>
</dl> <h2>ADVANCED IMAGE SOURCES</h2>
<p>This section is for advanced LTSP sysadmins. Normally, image sources are simple names like &quot;x86_64&quot; or full paths like &quot;../path/to/image&quot;. But the &quot;img_src&quot; parameters are much more flexible than that; specifically, they are series of mount sources:</p>

<pre>img1,mount-options1,,img2,mount-options2,,...
</pre>

<p>...where img1 may be a simple name or full path relative to the current directory, and img2+ are full paths relative to the target directory.</p>

<p>Let's see an advanced example: suppose that your clients came with Windows, and that you copied a live CD into C:\ltsp\ubuntu.iso, and you want your LTSP clients to use that for speed. First, disable Windows fast boot and hibernation, so that Linux is able to mount its partition. Then create the following &quot;method&quot; in ltsp.ipxe:</p>

<pre>:local_image
# The &quot;local_image&quot; method boots C:\ltsp\ubuntu.iso
set cmdline_method root=/dev/sda1 ltsp.image=ltsp/ubuntu.iso,fstype=iso9660,loop,ro,,casper/filesystem.squashfs,squashfs,loop,ro loop.max_part=9
goto ltsp
</pre>

<p>Explanation:</p>
<ul> <li>The root=/dev/sda1 parameter tells the initramfs to mount /dev/sda1 into /root.</li> <li>Then the LTSP code will look under /root/ltsp/ and mount ubuntu.iso using the loop,ro options over /root again.</li> <li>Then the LTSP code will look under /root/casper/ and mount filesystem.squashfs over /root again. This casper/filesystem.squashfs path is where the live filesystem exists inside the Ubuntu live CDs.  </li>
</ul>
<p>So while this long line gives a good example on using advanced image sources, the LTSP code is actually smart enough to autodetect Ubuntu live CDs and filesystem types, so one could simplify it to:</p>

<pre>:local_image
# The &quot;local_image&quot; method boots C:\ltsp\${img}.img
set cmdline_method root=/dev/sda1 ltsp.image=ltsp/${img}.img loop.max_part=9
goto ltsp
</pre>

<p>The ${img} parameter is the name of the menu; it would be &quot;ubuntu&quot; if you copied ubuntu.iso in /srv/ltsp/images/ubuntu.img and ran <b>ltsp ipxe</b>.</p>
 <h2>EXAMPLES</h2>
<p>Initial use:</p>

<pre>ltsp ipxe
</pre>

<p>Regenerate ltsp.ipxe and reinstall the binaries:</p>

<pre>ltsp ipxe -b
</pre>

<p>Copy the binaries from a USB stick before running ltsp ipxe:</p>

<pre>mkdir -p /srv/tftp/ltsp
cd /media/administrator/usb-stick
cp {memtest.0,memtest.efi,snponly.efi,undionly.kpxe} /srv/tftp/ltsp
ltsp ipxe
</pre>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8), <b>ltsp-remoteapps</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
