---
title: "hugectl(8)"
name: "hugectl"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hugectl/"
description: "hugectl – Control policy for backing text, data and malloc() with hugepages"
---

<p>hugectl – Control policy for backing text, data and malloc() with hugepages</p> <h2>SYNOPSIS</h2>
<pre><code>hugectl [options] command {arguments}</code></pre><h2>DESCRIPTION</h2>
<p><b>hugectl</b> runs processes with a specific policy for backing memory regions with hugepages. The use of hugepages benefit applications that use large amounts of address space and suffer a performance hit due to TLB misses. Policy is enforced by <b>libhugetlbfs</b> and <b>hugectl</b> configures the environment based on the options provided. Wall-clock time or oprofile can be used to determine if there is a performance benefit from using hugepages or not.</p>
<p>To effectively back text/data, the target process must be relinked to align the ELF segments on a hugepage boundary. The library also supports more options for the control of memory regions than are exposed by the <b>hugectl</b> utility. See the <b>libhugetlbfs</b> manual page for more details.</p>
<p>The following options affect what memory regions are backed by hugepages.</p>

<dl> 
<dt><b>--text[=&lt;size&gt;],--data[=&lt;size&gt;],--bss[=&lt;size&gt;]</b></dt> 
<dd>Back the text, data or BSS segments with hugepages, optionally with pages of the specified size. To be effective, the process must be relinked as described in the HOWTO to align the ELF segments. It is possible to partially back segments using the HUGETLB_FORCE_ELMAP environment variable as described in the <b>libhugetlbfs</b> manual page.  </dd> 
<dt><b>--heap[=&lt;size&gt;]</b></dt> 
<dd>Use the glibc morecore hook to back malloc() with hugepages, optionally with pages of the specified size. Note that this does not affect brk() segments and applications that use custom allocators potentially do not use hugepages for their heap even with this option specified.  </dd> 
<dt><b>--shm</b></dt> 
<dd>This option overrides shmget() to back shared memory regions with hugepages if possible. Segment size requests will be aligned to fit to the default hugepage size region.  </dd> 
<dt><b>--share-text</b></dt> 
<dd>Request that multiple application instances share text segments that are backed with huge pages. This option sets the environment variable HUGETLB_SHARE to 1.  </dd> 
<dt><b>--thp</b></dt> 
<dd>Align heap regions to huge page size for promotion by khugepaged. For more information on transparent huge pages see linux-2.6/Documentation/transhuge.txt  </dd>
</dl>
<p>The following options affect how <b>hugectl</b> behaves.</p>

<dl> 
<dt><b>--no-preload</b></dt> 
<dd>Disable any pre-loading of the <b>libhugetlbfs</b> library. This may be necessary if only the heap is being backed by hugepages and the application is already linked against the library. <b>hugectl</b> may pre-load the library by mistake and this option prevents that.  </dd> 
<dt><b>--force-preload</b></dt> 
<dd>Force pre-loading of the <b>libhugetlbfs</b> library. This option is used when the segments of the binary are aligned to the hugepage boundary of interest but the binary is not linked against libhugetlbfs. This is useful on PPC64 where binaries are aligned to 64K as required by the ABI and the kernel is using a 4K base pagesize.  </dd> 
<dt><b>--no-reserve</b></dt> 
<dd>By default, huge pages are reserved at mmap() time so future faults will succeed. This avoids unexpected application but some applications depend on memory overcommit to create large sparse mappings. For this type of application, this switch will create huge page backed mappings without a reservation if the kernel is recent enough to make this operation safe. Use this option with extreme care as in the event huge pages are not available when the mapping is faulted, the application will be killed.  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Instead of running the process, the <b>hugectl</b> utility will describe what environment variables it set for <b>libhugetlbfs</b>. This is useful if additional environment variables are to be set and a launcher shell script is being developed.  </dd> 
<dt><b>--library-use-path</b></dt> 
<dd>By default, <b>hugectl</b> will use the version of <b>libhugetlbfs</b> it was installed with, even if this is not in the LD_LIBRARY_PATH environment. Using this option forces <b>hugectl</b> to use the version of <b>libhugetlbfs</b> installed in the library system path.  </dd> 
<dt><b>--library-path &lt;path&gt;</b></dt> 
<dd>This option forces <b>hugectl</b> to use the <b>libhugetlbfs</b> libraries within the given prefix.  </dd>
</dl>
<p>The following options affect the verbosity of libhugetlbfs.</p>

<dl> 
<dt><b>--verbose &lt;level&gt;, -v</b></dt> 
<dd>The default value for the verbosity level is 1 and the range of the value can be set with --verbose from 0 to 99. The higher the value, the more verbose the library will be. 0 is quiet and 3 will output much debugging information. The verbosity level is increased by one each time -v is specified.  </dd> 
<dt><b>-q</b></dt> 
<dd>The -q option will drecease the verbosity level by 1 each time it is specified to a minimum of 0.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-oprofile/">oprofile</a>(1),</i> <i>hugeadm(7),</i> <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p> <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
