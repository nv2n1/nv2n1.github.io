---
title: "Config::Model::FuseUI(3)"
name: "config-model-fuseui"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-fuseui/"
description: "Config::Model::FuseUI – Fuse virtual file interface for Config::Model"
---

<p>Config::Model::FuseUI – Fuse virtual file interface for Config::Model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> # command line
 mkdir mydir
 cme fusefs popcon -fuse-dir mydir
 ll mydir
 fusermount -u mydir
 # programmatic
 use Config::Model ;
 use Config::Model::FuseUI ;
 my $model = Config::Model -&gt; new;
 my $root = $model -&gt; instance (root_class_name =&gt; "PopCon") -&gt; config_root ;
 my $ui = Config::Model::FuseUI-&gt;new( root =&gt; $root, mountpoint =&gt; "mydir" );
 $ui -&gt; run_loop ;  # blocking call
 # explore mydir in another terminal then umount mydir directory</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a virtual file system interface for you configuration data. Each possible parameter of your configuration file is mapped to a file.</p> <h2>Example</h2>
<pre> $ cme fusefs popcon -fuse-dir fused
 Mounting config on fused in background.
 Use command 'fusermount -u fused' to unmount
 $ ll fused
 total 4
 -rw-r--r-- 1 domi domi  1 Dec  8 19:27 DAY
 -rw-r--r-- 1 domi domi  0 Dec  8 19:27 HTTP_PROXY
 -rw-r--r-- 1 domi domi  0 Dec  8 19:27 MAILFROM
 -rw-r--r-- 1 domi domi  0 Dec  8 19:27 MAILTO
 -rw-r--r-- 1 domi domi 32 Dec  8 19:27 MY_HOSTID
 -rw-r--r-- 1 domi domi  3 Dec  8 19:27 PARTICIPATE
 -rw-r--r-- 1 domi domi  0 Dec  8 19:27 SUBMITURLS
 -rw-r--r-- 1 domi domi  3 Dec  8 19:27 USEHTTP
 $ fusermount -u fuse_dir
</pre> <h2>BUGS</h2>
<ul> <li>For some configuration, mapping each parameter to a file may lead to a high number of files.</li> <li>The content of a file is trashed when writing a wrong value. I.e. the files is empty and the old value is lost.</li>
</ul>  <h2>new</h2>
<p>parameters are:</p>
<dl> 
<dt>model</dt> 
<dd>Config::Model object</dd> 
<dt>root</dt> 
<dd>Root of the configuration tree (&quot;Config::Model::Node&quot; object )</dd> 
<dt>mountpoint</dt> 

</dl> <h2>Methods</h2> <h3>run_loop</h3>
<p>Parameters: &quot;( fork_in_loop =&gt; 1|0, debug =&gt; 1|0 )&quot;</p>
<p>Mount the file system either in the current process or fork a new process before mounting the file system. In the former case, the call is blocking. In the latter case, the call returns after forking a process that performs the mount. Debug parameter is passed to Fuse system to get traces from Fuse.</p> <h3>fuse_mount</h3>
<p>Mount the fuse file system. This method blocks until the file system is unmounted (with &quot;fusermount -u mount_point&quot; command)</p> <h2>SEE ALSO</h2>
<p>Fuse, Config::Model, cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
