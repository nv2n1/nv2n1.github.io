---
title: "Sys::Filesystem::Aix(3)"
name: "sys-filesystem-aix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-aix/"
description: "Sys::Filesystem::Aix – Return AIX filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Aix – Return AIX filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Aix
  ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<dl> 
<dt>account</dt> 
<dd>Used by the dodisk command to determine the filesystems to be processed by the accounting system.</dd> 
<dt>boot</dt> 
<dd>Used by the mkfs command to initialize the boot block of a new filesystem.</dd> 
<dt>check</dt> 
<dd>Used by the fsck command to determine the default filesystems to be checked.</dd> 
<dt>dev</dt> 
<dd>Identifies, for local mounts, either the block special file where the filesystem resides or the file or directory to be mounted.</dd> 
<dt>free</dt> 
<dd>This value can be either true or false. (Obsolete and ignored).</dd> 
<dt>mount</dt> 
<dd>Used by the mount command to determine whether this file system should be mounted by default.</dd> 
<dt>nodename</dt> 
<dd>Used by the mount command to determine which node contains the remote filesystem.</dd> 
<dt>size</dt> 
<dd>Used by the mkfs command for reference and to build the file system.</dd> 
<dt>type</dt> 
<dd>Used to group related mounts.</dd> 
<dt>vfs</dt> 
<dd>Specifies the type of mount. For example, vfs=nfs specifies the virtual filesystem being mounted is an NFS filesystem.</dd> 
<dt>vol</dt> 
<dd>Used by the mkfs command when initializing the label on a new filesystem. The value is a volume or pack label using a maximum of 6 characters.</dd> 
<dt>log</dt> 
<dd>The LVName must be the full path name of the filesystem logging logical volume name to which log data is written as this file system is modified. This is only valid for journaled filesystems.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sys::Filesystem</p> <h3>Example /etc/filesystems</h3>
<pre>        * @(#)filesystems @(#)29        1.22  src/bos/etc/filesystems/filesystems, cmdfs, bos530 9/8/00 13:57:45
        * IBM_PROLOG_BEGIN_TAG 
        * This is an automatically generated prolog. 
        *  
        * &lt;snip&gt;
        *  
        * This version of /etc/filesystems assumes that only the root file system
        * is created and ready.  As new file systems are added, change the check,
        * mount, free, log, vol and vfs entries for the appropriate stanza.
        /:
                dev       = /dev/hd4
                vol       = &quot;root&quot;
                mount     = automatic
                check     = false
                free      = true
                vfs       = jfs2
                log       = /dev/hd8
                type      = bootfs
        /proc:
                dev       = /proc
                vol       = &quot;/proc&quot;
                mount     = true
                check     = false
                free      = false
                vfs       = procfs
        /scratch:
                dev       = /dev/fslv02
                vfs       = jfs2
                log       = INLINE
                mount     = true
                account   = false
</pre> <h3>Example /usr/sbin/mount output</h3>
<pre>          node       mounted        mounted over    vfs       date        options      
        -------- ---------------  ---------------  ------ ------------ --------------- 
                         /dev/hd4         /                jfs2   Mar 24 12:14 rw,log=/dev/hd8 
                         /proc            /proc            procfs Mar 24 12:15 rw              
                         /dev/fslv02      /scratch         jfs2   Mar 24 12:15 rw,log=INLINE
</pre> <h3><b>filesystems</b>(4)</h3>
<p>Manpage includes all known options, describes the format and comment char's.</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2008-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
