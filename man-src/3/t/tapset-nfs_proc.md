---
title: "tapset::nfs_proc(3)"
name: "tapset-nfs_proc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-nfs_proc/"
description: "tapset::nfs_proc – systemtap nfs_proc tapset"
---

<p>tapset::nfs_proc – systemtap nfs_proc tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>nfs.proc.lookup</b></dt> 
<dd>NFS client opens/searches a file on server</dd>
<dd>See <i>probe::nfs.proc.lookup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.read</b></dt> 
<dd>NFS client synchronously reads file from server</dd>
<dd>See <i>probe::nfs.proc.read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.write</b></dt> 
<dd>NFS client synchronously writes file to server</dd>
<dd>See <i>probe::nfs.proc.write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.commit</b></dt> 
<dd>NFS client committing data on server</dd>
<dd>See <i>probe::nfs.proc.commit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.read_setup</b></dt> 
<dd>NFS client setting up a read RPC task</dd>
<dd>See <i>probe::nfs.proc.read_setup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.read_done</b></dt> 
<dd>NFS client response to a read RPC task</dd>
<dd>See <i>probe::nfs.proc.read_done</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.write_setup</b></dt> 
<dd>NFS client setting up a write RPC task</dd>
<dd>See <i>probe::nfs.proc.write_setup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.write_done</b></dt> 
<dd>NFS client response to a write RPC task</dd>
<dd>See <i>probe::nfs.proc.write_done</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.commit_setup</b></dt> 
<dd>NFS client setting up a commit RPC task</dd>
<dd>See <i>probe::nfs.proc.commit_setup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.commit_done</b></dt> 
<dd>NFS client response to a commit RPC task</dd>
<dd>See <i>probe::nfs.proc.commit_done</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.rename_setup</b></dt> 
<dd>NFS client setting up a rename RPC task</dd>
<dd>See <i>probe::nfs.proc.rename_setup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.rename_done</b></dt> 
<dd>NFS client response to a rename RPC task</dd>
<dd>See <i>probe::nfs.proc.rename_done</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.open</b></dt> 
<dd>NFS client allocates file read/write context information</dd>
<dd>See <i>probe::nfs.proc.open</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.release</b></dt> 
<dd>NFS client releases file read/write context information</dd>
<dd>See <i>probe::nfs.proc.release</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.handle_exception</b></dt> 
<dd>NFS client handling an NFSv4 exception</dd>
<dd>See <i>probe::nfs.proc.handle_exception</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.create</b></dt> 
<dd>NFS client creating file on server</dd>
<dd>See <i>probe::nfs.proc.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.remove</b></dt> 
<dd>NFS client removes a file on server</dd>
<dd>See <i>probe::nfs.proc.remove</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nfs.proc.rename</b></dt> 
<dd>NFS client renames a file on server</dd>
<dd>See <i>probe::nfs.proc.rename</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::nfs.proc.lookup</i>(3stap), <i>probe::nfs.proc.read</i>(3stap), <i>probe::nfs.proc.write</i>(3stap), <i>probe::nfs.proc.commit</i>(3stap), <i>probe::nfs.proc.read_setup</i>(3stap), <i>probe::nfs.proc.read_done</i>(3stap), <i>probe::nfs.proc.write_setup</i>(3stap), <i>probe::nfs.proc.write_done</i>(3stap), <i>probe::nfs.proc.commit_setup</i>(3stap), <i>probe::nfs.proc.commit_done</i>(3stap), <i>probe::nfs.proc.rename_setup</i>(3stap), <i>probe::nfs.proc.rename_done</i>(3stap), <i>probe::nfs.proc.open</i>(3stap), <i>probe::nfs.proc.release</i>(3stap), <i>probe::nfs.proc.handle_exception</i>(3stap), <i>probe::nfs.proc.create</i>(3stap), <i>probe::nfs.proc.remove</i>(3stap), <i>probe::nfs.proc.rename</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
