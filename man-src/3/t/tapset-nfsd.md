---
title: "tapset::nfsd(3)"
name: "tapset-nfsd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-nfsd/"
description: "tapset::nfsd – systemtap nfsd tapset"
---

<p>tapset::nfsd – systemtap nfsd tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>nfsd.dispatch</b></dt> 
<dd>NFS server receives an operation from client</dd>
<dd>See <i>probe::nfsd.dispatch</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.lookup</b></dt> 
<dd>NFS server opening or searching for a file for client</dd>
<dd>See <i>probe::nfsd.proc.lookup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.read</b></dt> 
<dd>NFS server reading file for client</dd>
<dd>See <i>probe::nfsd.proc.read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.write</b></dt> 
<dd>NFS server writing data to file for client</dd>
<dd>See <i>probe::nfsd.proc.write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.commit</b></dt> 
<dd>NFS server performing a commit operation for client</dd>
<dd>See <i>probe::nfsd.proc.commit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.create</b></dt> 
<dd>NFS server creating a file for client</dd>
<dd>See <i>probe::nfsd.proc.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.remove</b></dt> 
<dd>NFS server removing a file for client</dd>
<dd>See <i>probe::nfsd.proc.remove</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.proc.rename</b></dt> 
<dd>NFS Server renaming a file for client</dd>
<dd>See <i>probe::nfsd.proc.rename</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.open</b></dt> 
<dd>NFS server opening a file for client</dd>
<dd>See <i>probe::nfsd.open</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.close</b></dt> 
<dd>NFS server closing a file for client</dd>
<dd>See <i>probe::nfsd.close</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.read</b></dt> 
<dd>NFS server reading data from a file for client</dd>
<dd>See <i>probe::nfsd.read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.write</b></dt> 
<dd>NFS server writing data to a file for client</dd>
<dd>See <i>probe::nfsd.write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.commit</b></dt> 
<dd>NFS server committing all pending writes to stable storage</dd>
<dd>See <i>probe::nfsd.commit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.lookup</b></dt> 
<dd>NFS server opening or searching file for a file for client</dd>
<dd>See <i>probe::nfsd.lookup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.create</b></dt> 
<dd>NFS server creating a file(regular,dir,device,fifo) for client</dd>
<dd>See <i>probe::nfsd.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.createv3</b></dt> 
<dd>NFS server creating a regular file or set file attributes for client</dd>
<dd>See <i>probe::nfsd.createv3</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfsd.unlink</b></dt> 
<dd>NFS server removing a file or a directory for client</dd>
<dd>See <i>probe::nfsd.unlink</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::nfsd.dispatch</i>(3stap), <i>probe::nfsd.proc.lookup</i>(3stap), <i>probe::nfsd.proc.read</i>(3stap), <i>probe::nfsd.proc.write</i>(3stap), <i>probe::nfsd.proc.commit</i>(3stap), <i>probe::nfsd.proc.create</i>(3stap), <i>probe::nfsd.proc.remove</i>(3stap), <i>probe::nfsd.proc.rename</i>(3stap), <i>probe::nfsd.open</i>(3stap), <i>probe::nfsd.close</i>(3stap), <i>probe::nfsd.read</i>(3stap), <i>probe::nfsd.write</i>(3stap), <i>probe::nfsd.commit</i>(3stap), <i>probe::nfsd.lookup</i>(3stap), <i>probe::nfsd.create</i>(3stap), <i>probe::nfsd.createv3</i>(3stap), <i>probe::nfsd.unlink</i>(3stap), <i>probe::nfsd.rename</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
