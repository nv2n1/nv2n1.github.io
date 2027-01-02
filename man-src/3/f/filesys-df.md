---
title: "Filesys::Df(3)"
name: "filesys-df"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filesys-df/"
description: "Filesys::Df – Perl extension for filesystem disk space information."
---

<p>Filesys::Df – Perl extension for filesystem disk space information.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Filesys::Df;
  #### Get information by passing a scalar directory/filename value
  my $ref = df("/tmp");  # Default output is 1K blocks
  if(defined($ref)) {
     print "Total 1k blocks: $ref-&gt;{blocks}\n";
     print "Total 1k blocks free: $ref-&gt;{bfree}\n";
     print "Total 1k blocks avail to me: $ref-&gt;{bavail}\n";
     print "Total 1k blocks used: $ref-&gt;{used}\n";
     print "Percent full: $ref-&gt;{per}\n";
     if(exists($ref-&gt;{files})) {
        print "Total inodes: $ref-&gt;{files}\n"; 
        print "Total inodes free: $ref-&gt;{ffree}\n"; 
        print "Inode percent full: $ref-&gt;{fper}\n";
     }
  }
  #### Get information by passing a filehandle
  open(FILE, "some_file");  # Get information for filesystem at "some_file"
  my $ref = df(\*FILE);  
  #### or
  my $ref = df(*FILE);  
  #### or
  my $fhref = \*FILE;
  my $ref = df($fhref);  
  #### Get information in other than 1k blocks
  my $ref = df("/tmp", 8192);  # output is 8K blocks
  my $ref = df("/tmp", 1);     # output is bytes</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a way to obtain filesystem disk space information. This is a Unix only distribution. If you want to gather this information for Unix and Windows, use &quot;Filesys::DfPortable&quot;. The only major benefit of using &quot;Filesys::Df&quot; over &quot;Filesys::DfPortable&quot;, is that &quot;Filesys::Df&quot; supports the use of open filehandles as arguments.</p>
<p>The module should work with all flavors of Unix that implement the statvfs() and fstatvfs() calls, or the statfs() and fstatfs() calls. This would include Linux, *BSD, HP-UX, AIX, Solaris, Mac OS X, Irix, Cygwin, etc ...</p>
<p>df() requires a argument that represents the filesystem you want to query. The argument can be either a scalar directory/file name or a open filehandle. There is also an optional block size argument so you can tailor the size of the values returned. The default block size is 1024. This will cause the function to return the values in 1k blocks. If you want bytes, set the block size to 1.</p>
<p>df() returns a reference to a hash. The keys available in the hash are as follows:</p>
<p>&quot;{blocks}&quot; = Total blocks on the filesystem.</p>
<p>&quot;{bfree}&quot; = Total blocks free on the filesystem.</p>
<p>&quot;{bavail}&quot; = Total blocks available to the user executing the Perl application. This can be different than &quot;{bfree}&quot; if you have per-user quotas on the filesystem, or if the super user has a reserved amount. &quot;{bavail}&quot; can also be a negative value because of this. For instance if there is more space being used then you have available to you.</p>
<p>&quot;{used}&quot; = Total blocks used on the filesystem.</p>
<p>&quot;{per}&quot; = Percent of disk space used. This is based on the disk space available to the user executing the application. In other words, if the filesystem has 10% of its space reserved for the superuser, then the percent used can go up to 110%.</p>
<p>You can obtain inode information through the module as well, but you must call exists() on the &quot;{files}&quot; key first, to make sure the information is available. Some filesystems may not return inode information, for example some NFS filesystems.</p>
<p>Here are the available inode keys:</p>
<p>&quot;{files}&quot; = Total inodes on the filesystem.</p>
<p>&quot;{ffree}&quot; = Total inodes free on the filesystem.</p>
<p>&quot;{favail}&quot; = Total inodes available to the user executing the application. See the rules for the &quot;{bavail}&quot; key.</p>
<p>&quot;{fused}&quot; = Total inodes used on the filesystem.</p>
<p>&quot;{fper}&quot; = Percent of inodes used on the filesystem. See rules for the &quot;{per}&quot; key.</p>
<p>There are some undocumented keys that are defined to maintain backwards compatibilty: &quot;{su_blocks}&quot;, &quot;{user_blocks}&quot;, etc ...</p>
<p>If the df() call fails for any reason, it will return undef. This will probably happen if you do anything crazy like try to get information for /proc, or if you pass an invalid filesystem name, or if there is an internal error. df() will croak() if you pass it a undefined value.</p>
<p>Requirements: Your system must contain statvfs() and fstatvfs(), or statfs() and fstatfs() You must be running Perl 5.6 or higher.</p> <h2>AUTHOR</h2>
<p>Ian Guthrie IGuthrie@aol.com</p>
<p>Copyright (c) 2006 Ian Guthrie. All rights reserved. <br/> This program is free software; you can redistribute it and/or <br/> modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-statvfs/">statvfs</a></b>(2), <b><a href="/docs/linux/man/2-fstatvfs/">fstatvfs</a></b>(2), <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2), <b><a href="/docs/linux/man/2-fstatfs/">fstatfs</a></b>(2), <b><a href="/docs/linux/man/1-df/">df</a></b>(1), Filesys::DfPortable</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
