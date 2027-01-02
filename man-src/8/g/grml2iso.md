---
title: "grml2iso(8)"
name: "grml2iso"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grml2iso/"
description: "grml2iso – create a multiboot Grml ISO using grml2usb"
---

<p>grml2iso – create a multiboot Grml ISO using grml2usb</p> <h2>SYNOPSIS</h2>
<p>grml2iso -o &lt;target.iso&gt; &lt;ISO[s]&gt;</p><p>Important! The Grml team does not take responsibility for loss of any data!</p><h2>INTRODUCTION</h2>
<p>grml2iso allows you to create a multiboot Grml ISO. You can specify two or more Grml ISOs and will get one single multiboot ISO as a result. grml2iso requires and uses grml2usb for this task.</p> <h2>IMPORTANT</h2>
<p>The order of the provided ISOs matters for two reasons:</p>
<p>1) order in boot menu entries: the first ISO specified is listed as first (default) option in the boot menu, further ISOs will be listed below as next options</p>
<p>2) EFI image to be used: the EFI image for booting via (U)EFI will be taken from the last provided ISO. Therefore to be able to boot on 64bit EFI systems, you need to provide a 64bit ISO (like grml64-small or grml64-full) as <i>last</i> ISO in the grml2iso command line.</p> <h2>OPTIONS</h2>
<p>grml2iso supports the environment variables GRML2USB and WRKDIR. GRML2USB specifies the path to the grml2usb script you’d like to use. WRKDIR specifies the work directory for creating the filesystem. The work directory needs at least as much free disk space as the sum of all specified ISOs.</p>
<p><b>-o &lt;target.iso&gt;</b></p>
<p>This option is mandatory and specifies where the resulting multiboot Grml ISO should be placed. Note that (to avoid any possible data loss) grml2iso will exit if the specified target.iso exists already.</p>
<p><b>-c &lt;directory&gt;</b></p>
<p>The content of the specified directory will be copied to the resulting multiboot Grml ISO.</p>
<p><b>-b &lt;boot params&gt;</b></p>
<p>Use specified default bootoptions as default.</p>
<p><b>-f</b></p>
<p>Force the program to run and overwrite an existing ISO image.</p>
<p><b>-r &lt;boot param&gt;</b></p>
<p>Remove specified boot parameter from existing command line. Can be specified multiple times.</p>
<p><b>-p &lt;grml2usb param&gt;</b></p>
<p>Execute grml2usb with the specified parameters. For a list of valid parameters have a look at the grml2usb(8) manual page.</p>
<p><b>-s &lt;URI&gt;</b></p>
<p>Generate a small ISO file which downloads the squashfs file from the specified URI. Due to current limitations in busyboxs wget and DNS resolution, an URL can not contain a hostname but an IP only. This is useful if you want to boot systems which support booting ISO image from your local system. Besides the ISO image this command also copies the squashfs file to the output directory.</p> <h2>USAGE EXAMPLES</h2> <pre># grml2iso -o /tmp/grml-multiboot.iso grml32-small_2020.06.iso grml64-small_2020.06.iso</pre> <p>Create multiboot ISO /tmp/grml-multiboot.iso with grml32-small_2020.06.iso and grml64-small_2020.06.iso.</p>
 <pre># grml2iso -b 'lang=de ssh=passwd' -c /tmp/grml-content -o /srv/grml-multiboot.iso /srv/grml/grml32-small_2020.06.iso</pre> <p>Create a new ISO with additional boot parameters and copy the content from /tmp/grml-content to the generated ISO image.</p>
 <pre># grml2iso -r quiet -r vga=791 -o /srv/grml-multiboot.iso /srv/grml64-small_2020.06.iso</pre> <p>Create a new ISO and remove existing boot parameters quiet and vga=791.</p>
 <pre># GRML2USB=/srv/git/grml2usb/grml2usb grml2iso -o /srv/grml-multiboot.iso /srv/grml/grml32-small_2020.06.iso /srv/grml/grml64-medium_2020.06.iso</pre> <p>Create multiboot ISO /srv/grml-multiboot.iso with grml32-small_2020.06.iso and grml64-medium_2020.06.iso using /srv/git/grml2usb/grml2usb as grml2usb script.</p>
 <pre># WRKDIR=/mnt/test/grml-tmp grml2iso -o /mnt/test/grml-multiboot.iso grml32-small_2020.06.iso grml64-small_2020.06.iso</pre> <p>Use /mnt/test/grml-tmp as working directory for creating the multiboot ISO /mnt/test/grml-multiboot.iso with grml32-small_2020.06.iso and grml64-small_2020.06.iso.</p>
 <pre># grml2iso -p --skip-addons -o /srv/grml-multiboot.iso /srv/grml64-small_2020.06.iso /srv/grml64-small_2020.06.iso</pre> <p>Don’t copy the addons from the specified ISO images</p> <h2>BUGS</h2>
<p>Please report feedback, bug reports and wishes at <b>https://github.com/grml/grml2usb/</b></p> <h2>AUTHOR</h2>
<p>Michael Prokop &lt;<b>mika@grml.org</b>[1]&gt;</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>mika@grml.org</dd>
</dl>
<p>mailto:mika@grml.org</p>
