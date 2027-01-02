---
title: "pmemblk_create(3)"
name: "pmemblk_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemblk_create/"
description: "pmemblk_create()(DEPRECATED), pmemblk_open()(DEPRECATED), pmemblk_close()(DEPRECATED), pmemblk_check()(DEPRECATED) – create, open, close and validate block pool"
---

<p><b>pmemblk_create</b>()(DEPRECATED), <b>pmemblk_open</b>()(DEPRECATED), <b>pmemblk_close</b>()(DEPRECATED), <b>pmemblk_check</b>()(DEPRECATED) - create, open, close and validate block pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemblk.h&gt;
PMEMblkpool *pmemblk_create(const char *path, size_t bsize,
        size_t poolsize, mode_t mode);
PMEMblkpool *pmemblk_open(const char *path, size_t bsize);
void pmemblk_close(PMEMblkpool *pbp);
int pmemblk_check(const char *path, size_t bsize);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemblk_create</b>() function creates a block memory pool with the given total <i>poolsize</i>, divided into as many elements of size <i>bsize</i> as will fit in the pool. Since the transactional nature of a block memory pool requires some space overhead in the memory pool, the resulting number of available blocks is less than <i>poolsize</i>/<i>bsize</i>, and is made available to the caller via the <b>pmemblk_nblock</b>(3) function. Given the specifics of the implementation, the number of available blocks for the user cannot be less than 256. This translates to at least 512 internal blocks. <i>path</i> specifies the name of the memory pool file to be created. <i>mode</i> specifies the permissions to use when creating the file, as described by <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2). The memory pool file is fully allocated to the size <i>poolsize</i> using <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). The caller may choose to take responsibility for creating the memory pool file by creating it before calling <b>pmemblk_create</b>(), and then specifying <i>poolsize</i> as zero. In this case <b>pmemblk_create</b>() will take the pool size from the size of the existing file, and will verify that the file appears to be empty by searching for any non-zero data in the pool header at the beginning of the file. The net pool size of a pool file is equal to the file size. The minimum net pool size allowed by the library for a block pool is defined in <b>&lt;libpmemblk.h&gt;</b> as <b>PMEMBLK_MIN_POOL</b>. <i>bsize</i> can be any non-zero value; however, <b>libpmemblk</b> will silently round up the given size to <b>PMEMBLK_MIN_BLK</b>, as defined in <b>&lt;libpmemblk.h&gt;</b>.</p>
<p>Depending on the configuration of the system, the available non-volatile memory space may be divided into multiple memory devices. In such case, the maximum size of the pmemblk memory pool could be limited by the capacity of a single memory device. <b>libpmemblk</b>(7) allows building a persistent memory resident array spanning multiple memory devices by creation of persistent memory pools consisting of multiple files, where each part of such a <i>pool</i> <i>set</i> may be stored on a different memory device or pmem-aware filesystem.</p>
<p>Creation of all the parts of the pool set can be done with <b>pmemblk_create</b>(); however, the recommended method for creating pool sets is by using the <b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1) utility.</p>
<p>When creating a pool set consisting of multiple files, the <i>path</i> argument passed to <b>pmemblk_create</b>() must point to the special <i>set</i> file that defines the pool layout and the location of all the parts of the pool set. The <i>poolsize</i> argument must be 0. The meaning of the <i>mode</i> argument does not change, except that the same <i>mode</i> is used for creation of all the parts of the pool set.</p>
<p>For more information on pool set format, see <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5).</p>
<p>The <b>pmemblk_open</b>() function opens an existing block memory pool. As with <b>pmemblk_create</b>(), <i>path</i> must identify either an existing block memory pool file, or the <i>set</i> file used to create a pool set. The application must have permission to open the file and memory map the file or pool set with read/write permissions. If <i>bsize</i> is non-zero, <b>pmemblk_open</b>() will verify that the given block size matches the block size used when the pool was created. Otherwise, <b>pmemblk_open</b>() will open the pool without verifying the block size. The <i>bsize</i> can be determined using the <b>pmemblk_bsize</b>(3) function.</p>
<p>Be aware that if the pool contains bad blocks inside, opening can be aborted by the SIGBUS signal, because currently the pool is not checked against bad blocks during opening. It can be turned on by setting the CHECK_BAD_BLOCKS compat feature. For details see description of this feature in <b><a href="/docs/linux/man/1-pmempool-feature/">pmempool-feature</a></b>(1).</p>
<p>The <b>pmemblk_close</b>() function closes the memory pool indicated by <i>pbp</i> and deletes the memory pool handle. The block memory pool itself lives on in the file that contains it and may be re-opened at a later time using <b>pmemblk_open</b>() as described above.</p>
<p>The <b>pmemblk_check</b>() function performs a consistency check of the file indicated by <i>path</i>, and returns 1 if the memory pool is found to be consistent. If the pool is found not to be consistent, further use of the file with <b>libpmemblk</b> will result in undefined behavior. The debug version of <b>libpmemblk</b> will provide additional details on inconsistencies when <b>PMEMBLK_LOG_LEVEL</b> is at least 1, as described in the <b>DEBUGGING AND ERROR HANDLING</b> section in <b>libpmemblk</b>(7). <b>pmemblk_check</b>() opens the given <i>path</i> read-only so it never makes any changes to the file. This function is not supported on Device DAX.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemblk_create</b>() returns a <i>PMEMblkpool*</i> handle to the block memory pool. On error, it returns NULL and sets <i>errno</i> appropriately.</p>
<p>On success, <b>pmemblk_open</b>() returns a <i>PMEMblkpool*</i> handle that can be used with most of the functions in <b>libpmemblk</b>(7). On error, it returns NULL and sets <i>errno</i> appropriately. Possible errors include:</p>
<dl> 
<dt>•</dt> 
<dd>failure to open <i>path</i></dd> 
<dt>•</dt> 
<dd><i>path</i> specifies a <i>set</i> file and any of the pool set files cannot be opened</dd> 
<dt>•</dt> 
<dd><i>path</i> specifies a <i>set</i> file and the actual size of any file does not match the corresponding part size defined in the <i>set</i> file</dd> 
<dt>•</dt> 
<dd><i>bsize</i> is non-zero and does not match the block size given when the pool was created. <i>errno</i> is set to <b>EINVAL</b> in this case.</dd>
</dl>
<p>The <b>pmemblk_close</b>() function returns no value.</p>
<p><b>pmemblk_check</b>() returns 1 if the memory pool is found to be consistent. If the check is successfully performed but the pool is found to be inconsistent, <b>pmemblk_check</b>() returns 0. This includes the case where <i>bsize</i> is non-zero and does not match the block size given when the pool was created. If the consistency check cannot be performed, <b>pmemblk_check</b>() returns -1 and sets <i>errno</i> appropriately.</p> <h2>CAVEATS</h2>
<p>Not all file systems support <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). <b>pmemblk_create</b>() will fail if the underlying file system does not support <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1), <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2), <b>pmemblk_nblock</b>(3), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3), <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5), <b>libpmemblk</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
