---
title: "mlx-mkbfb(1)"
name: "mlx-mkbfb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlx-mkbfb/"
description: "mlx-mkbfb – Create, dump, check, and update BlueField BFB files"
---

<p>mlx-mkbfb – Create, dump, check, and update BlueField BFB files</p> <h2>SYNOPSIS</h2>
<p>mlx-mkbfb [--help|-h]</p><p>mlx-mkbfb [options...] [INFILE(S)...] OUTFILE</p><p>mlx-mkbfb -[x|d|c] [options...] INFILE</p><p>mlx-mkbfb -f VERSION [options...] INFILE OUTFILE</p><h2>DESCRIPTION</h2>
<p>BFB (BlueField Bootstream) files are used to boot BlueField SoCs. These files consist of firmware images, kernel images, kernel arguments, and sometimes an entire initramfs. These files are used to boot the system, either getting pushed over the rshim device, or installed directly to one of two eMMC boot partitions. To install to or dump BFB files from the eMMC, use <b>mlxbf-bootctl</b>(8).</p>
<p>When not using -x, -d, -c, or -f, <b>mlx-mkbfb</b> will use each INFILE and images specified by <b>Image Options</b> to build a new BFB, and write it to OUTFILE. Later images will replace preceding ones. Take the following example:</p>

<p><b>mlx-mkbfb</b> <i>infile1.bfb</i> <i>infile2.bfb</i> <b>--bl2=</b><i>bl2.bin</i> <i>outfile.bfb</i></p>
<p>If the image bl31 exists in <i>infile1.bfb</i> and <i>infile2.bfb</i>, then the bl31 image contained in <i>infile2.bfb</i> will be emitted to <i>outfile.bfb.</i> On the other hand, since the argument <b>--bl2</b> is specified, <i>bl2.bin</i> will replace any bl2 image contained in either <i>infile1.bfb</i> or <i>infile2.bfb</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d | --dump</dt> 
<dd>Print a listing of images inside INFILE.</dd> 
<dt>-x | --extract</dt> 
<dd>Extract all images from INFILE and write to files in the current directory.</dd> 
<dt>-c | --check</dt> 
<dd>Check the integrity of INFILE.</dd> 
<dt>-p | --prefix PREFIX</dt> 
<dd>Prefix for files extracted by -x, default is &quot;dump-&quot;.</dd> 
<dt>-f | --filter VERSION</dt> 
<dd>Filter away all images from INFILE that are not needed to boot VERSION. This will remove images with versions higher than VERSION, and also remove any images that are overridden with a later version. By default this is done carefully, so that at least one compatible image is present in OUTFILE per ID in INFILE.</dd> 
<dt>-s | --strip VERSION</dt> 
<dd>Modifies -f. Instead of filtering out everything unneeded, only filter out the version specified by VERSION. Note that -s and -f may be different versions.</dd> 
<dt>--no-careful</dt> 
<dd>Modifies -f. Disables &quot;careful&quot; image preservation, so that everything matching the -s/-f filter is removed. Resulting images will likely not boot on their own.</dd> 
<dt>-v | --verbose</dt> 
<dd>Provide more verbose output.</dd> 
<dt>-e | --expert</dt> 
<dd>Expert mode. Orders images within OUTFILE to match the order they are specified on the command line by <b>Image Options</b>. This option cannot be used with -x, -d, or -c.</dd>
</dl>
<p><b>Image Options</b></p>
<p>When running without options -d, -x, or -c, image options control which images are added to OUTFILE. All image options are of one of the following forms:</p>

<p><b>--image-name=</b><i>IMAGE</i>
<br/>
<b>--image-name-v0=</b><i>IMAGE</i>
<br/>
<b>--image-name-v1=</b><i>IMAGE</i></p>
<p>If no version (v0/v1) is specified, 0 is the default. The versions reflect which platform the image is meant for, v0 for BlueField 1 and v1 for BlueField 2. IMAGE is the path to the desired image. If IMAGE begins with &quot;=&quot;, IMAGE will be taken as a literal string and inserted directly into the BFB file, minus the leading &quot;=&quot;. For example,</p>

<p><b>--boot-args=</b>'=debug isolcpus=10'</p>
<p>will insert those arguments into the BFB, and use them to boot the kernel image.</p>
<p>The list of image options is quite large. To see an up-to-date list of images supported by the BFB format, run</p>

<p>mlx-mkbfb <b>--help</b></p> <h2>SEE ALSO</h2>
<p><b>mlxbf-bootctl</b>(8)</p>
