---
title: "vn(4)"
name: "vn"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vn/"
description: "md – memory disk"
---

<p><code>md</code> – memory disk</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device md</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>geom_md_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>md</code> driver provides support for four kinds of memory backed virtual disks:</p>
<dl> 
<dt><code>malloc</code></dt> 
<dd>Backing store is allocated using malloc(9). Only one malloc-bucket is used, which means that all <code>md</code> devices with <code>malloc</code> backing must share the malloc-per-bucket-quota. The exact size of this quota varies, in particular with the amount of RAM in the system. The exact value can be determined with <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8).</dd> 
<dt><code>preload</code></dt> 
<dd>A module loaded by loader(8) with type ‘md_image’ is used for backing store. For backwards compatibility the type ‘mfs_root’ is also recognized. See the description of module loading directives in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) and note that the module name will either be an absolute path to the image file or the name of a file in the <var>module_path</var>. <p>If the kernel is created with option <code>MD_ROOT</code> the first preloaded image found will become the root file system.</p> </dd> 
<dt><code>vnode</code></dt> 
<dd>A regular file is used as backing store. This allows for mounting ISO images without the tedious detour over actual physical media.</dd> 
<dt><code>swap</code></dt> 
<dd>Backing store is allocated from buffer memory. Pages get pushed out to the swap when the system is under memory pressure, otherwise they stay in the operating memory. Using <code>swap</code> backing is generally preferable over <code>malloc</code> backing.</dd>
</dl>
<p>For more information, please see mdconfig(8).</p> <h2>EXAMPLES</h2>
<p>To create a kernel with a ramdisk or MD file system, your kernel config needs the following options:</p> <pre>options 	MD_ROOT			# MD is a potential root device
options 	MD_ROOT_READONLY	# disallow mounting root writeable
options 	MD_ROOT_SIZE=8192	# 8MB ram disk
makeoptions	MFS_IMAGE=/h/foo/ARM-MD
options 	ROOTDEVNAME=\&quot;ufs:md0\&quot;</pre> <p>The image in /h/foo/ARM-MD will be loaded as the initial image each boot. To create the image to use, please follow the steps to create a file-backed disk found in the mdconfig(8) man page. Other tools will also create these images, such as NanoBSD.</p> <h2>ARM KERNEL OPTIONS</h2>
<p>On armv6 and armv7 architectures, an MD_ROOT image larger than approximately 55 MiB may require building a custom kernel using several tuning options related to kernel memory usage.</p>
<dl> 
<dt><code>options LOCORE_MAP_MB=&lt;num&gt;</code></dt> 
<dd>This configures how much memory is mapped for the kernel during the early initialization stages. The value must be at least as large as the kernel plus all preloaded modules, including the root image. There is no downside to setting this value too large, as long as it does not exceed the amount of physical memory. The default is 64 MiB.</dd> 
<dt><code>options NKPT2PG=&lt;num&gt;</code></dt> 
<dd>This configures the number of kernel L2 page table pages to preallocate during kernel initialization. Each L2 page can map 4 MiB of kernel space. The value must be large enough to map the kernel plus all preloaded modules, including the root image. The default value is 32, which is sufficient to map 128 MiB.</dd> 
<dt><code>options VM_KMEM_SIZE_SCALE=&lt;num&gt;</code></dt> 
<dd>This configures the amount of kernel virtual address (KVA) space to dedicate to the kmem_arena map. The scale value is the ratio of physical to virtual pages. The default value of 3 allocates a page of KVA for each 3 pages of physical ram in the system. <p>The kernel and modules, including the root image, also consume KVA. The combination of a large root image and the default scaling may preallocate so much KVA that there is not enough remaining address space to allocate kernel stacks, IO buffers, and other resources that are not part of kmem_arena. Overallocating kmem_arena space is likely to manifest as failure to launch userland processes with &quot;cannot allocate kernel stack&quot; messages.</p> <p>Setting the scale value too high may result in kernel failure to allocate memory because kmem_arena is too small, and the failure may require significant runtime to manifest. Empirically, a value of 5 works well for a 200 MiB root image on a system with 2 GiB of physical ram.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>gpart(8), loader(8), mdconfig(8), mdmfs(8), newfs(8), <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>md</code> driver first appeared in FreeBSD 4.0 as a cleaner replacement for the MFS functionality previously used in PicoBSD and in the FreeBSD installation process.</p>
<p>The <code>md</code> driver did a hostile takeover of the vn(4) driver in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>md</code> driver was written by Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;.</p>
