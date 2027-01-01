---
title: "tapset::nfs(3)"
name: "tapset-nfs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-nfs/"
description: "tapset::nfs – systemtap nfs tapset"
---

<p>tapset::nfs – systemtap nfs tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>nfs.fop.llseek</b></dt> 
<dd>NFS client llseek operation</dd>
<dd>See <i>probe::nfs.fop.llseek</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.read</b></dt> 
<dd>NFS client read operation</dd>
<dd>See <i>probe::nfs.fop.read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.write</b></dt> 
<dd>NFS client write operation</dd>
<dd>See <i>probe::nfs.fop.write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.aio_read</b></dt> 
<dd>NFS client aio_read file operation</dd>
<dd>See <i>probe::nfs.fop.aio_read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.read_iter</b></dt> 
<dd>NFS client read_iter file operation</dd>
<dd>See <i>probe::nfs.fop.read_iter</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.aio_write</b></dt> 
<dd>NFS client aio_write file operation</dd>
<dd>See <i>probe::nfs.fop.aio_write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.write_iter</b></dt> 
<dd>NFS client write_iter file operation</dd>
<dd>See <i>probe::nfs.fop.write_iter</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.mmap</b></dt> 
<dd>NFS client mmap operation</dd>
<dd>See <i>probe::nfs.fop.mmap</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.open</b></dt> 
<dd>NFS client file open operation</dd>
<dd>See <i>probe::nfs.fop.open</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.flush</b></dt> 
<dd>NFS client flush file operation</dd>
<dd>See <i>probe::nfs.fop.flush</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.release</b></dt> 
<dd>NFS client release page operation</dd>
<dd>See <i>probe::nfs.fop.release</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.fsync</b></dt> 
<dd>NFS client fsync operation</dd>
<dd>See <i>probe::nfs.fop.fsync</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.lock</b></dt> 
<dd>NFS client file lock operation</dd>
<dd>See <i>probe::nfs.fop.lock</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.sendfile</b></dt> 
<dd>NFS client send file operation</dd>
<dd>See <i>probe::nfs.fop.sendfile</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.fop.check_flags</b></dt> 
<dd>NFS client checking flag operation</dd>
<dd>See <i>probe::nfs.fop.check_flags</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.readpage</b></dt> 
<dd>NFS client synchronously reading a page</dd>
<dd>See <i>probe::nfs.aop.readpage</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.readpages</b></dt> 
<dd>NFS client reading multiple pages</dd>
<dd>See <i>probe::nfs.aop.readpages</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.readahead</b></dt> 
<dd>NFS client reading multiple pages</dd>
<dd>See <i>probe::nfs.aop.readahead</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.set_page_dirty</b></dt> 
<dd>NFS client marking page as dirty</dd>
<dd>See <i>probe::nfs.aop.set_page_dirty</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.writepage</b></dt> 
<dd>NFS client writing a mapped page to the NFS server</dd>
<dd>See <i>probe::nfs.aop.writepage</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.writepages</b></dt> 
<dd>NFS client writing several dirty pages to the NFS server</dd>
<dd>See <i>probe::nfs.aop.writepages</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.write_begin</b></dt> 
<dd>NFS client begin to write data</dd>
<dd>See <i>probe::nfs.aop.write_begin</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.write_end</b></dt> 
<dd>NFS client complete writing data</dd>
<dd>See <i>probe::nfs.aop.write_end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.aop.release_page</b></dt> 
<dd>NFS client releasing page</dd>
<dd>See <i>probe::nfs.aop.release_page</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::nfs.fop.llseek</i>(3stap), <i>probe::nfs.fop.read</i>(3stap), <i>probe::nfs.fop.write</i>(3stap), <i>probe::nfs.fop.aio_read</i>(3stap), <i>probe::nfs.fop.read_iter</i>(3stap), <i>probe::nfs.fop.aio_write</i>(3stap), <i>probe::nfs.fop.write_iter</i>(3stap), <i>probe::nfs.fop.mmap</i>(3stap), <i>probe::nfs.fop.open</i>(3stap), <i>probe::nfs.fop.flush</i>(3stap), <i>probe::nfs.fop.release</i>(3stap), <i>probe::nfs.fop.fsync</i>(3stap), <i>probe::nfs.fop.lock</i>(3stap), <i>probe::nfs.fop.sendfile</i>(3stap), <i>probe::nfs.fop.check_flags</i>(3stap), <i>probe::nfs.aop.readpage</i>(3stap), <i>probe::nfs.aop.readpages</i>(3stap), <i>probe::nfs.aop.readahead</i>(3stap), <i>probe::nfs.aop.set_page_dirty</i>(3stap), <i>probe::nfs.aop.writepage</i>(3stap), <i>probe::nfs.aop.writepages</i>(3stap), <i>probe::nfs.aop.write_begin</i>(3stap), <i>probe::nfs.aop.write_end</i>(3stap), <i>probe::nfs.aop.release_page</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
