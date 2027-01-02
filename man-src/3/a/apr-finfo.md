---
title: "APR::Finfo(3)"
name: "apr-finfo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-finfo/"
description: "APR::Finfo – Perl API for APR fileinfo structure"
---

<p>APR::Finfo – Perl API for APR fileinfo structure</p> <h2>Synopsis</h2>
<pre><code>  use APR::Finfo ();
  use APR::Const -compile =&gt; qw(FINFO_NORM);
  my $finfo = APR::Finfo::stat("/tmp/test", APR::Const::FINFO_NORM, $pool);
  
  $device = $finfo-&gt;device;     # (stat $file)[0]
  $inode  = $finfo-&gt;inode;      # (stat $file)[1]
  # stat returns an octal number while protection is hex
  $prot   = $finfo-&gt;protection; # (stat $file)[2]
  $nlink  = $finfo-&gt;nlink;      # (stat $file)[3]
  $gid    = $finfo-&gt;group;      # (stat $file)[4]
  $uid    = $finfo-&gt;user;       # (stat $file)[5]
  $size   = $finfo-&gt;size;       # (stat $file)[7]
  $atime  = $finfo-&gt;atime;      # (stat $file)[8]
  $mtime  = $finfo-&gt;mtime;      # (stat $file)[9]
  $ctime  = $finfo-&gt;ctime;      # (stat $file)[10]
  
  $csize = $finfo-&gt;csize; # consumed size: not portable!
  
  $filetype = $finfo-&gt;filetype; # file/dir/socket/etc
  
  $fname = $finfo-&gt;fname;
  $name  = $finfo-&gt;name;  # in filesystem case:
  
  # valid fields that can be queried
  $valid = $finfo-&gt;valid;</code></pre><h2>Description</h2>
<p>APR fileinfo structure provides somewhat similar information to Perl's stat() call, but you will want to use this module's API to query an already &quot;stat()'ed&quot; filehandle to avoid an extra system call or to query attributes specific to APR file handles.</p>
<p>During the HTTP request handlers coming after &quot;PerlMapToStorageHandler&quot;, &quot;$r-&gt;finfo&quot; already contains the cached values from the apr's stat() call. So you don't want to perform it again, but instead get the &quot;ARP::Finfo&quot; object via:</p>

<pre>  my $finfo = $r-&gt;finfo;
</pre> <h2>API</h2>
<p>&quot;APR::Finfo&quot; provides the following functions and/or methods:</p> <h3>&quot;atime&quot;</h3>
<p>Get the time the file was last accessed:</p>

<pre>  $atime = $finfo-&gt;atime;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $atime ( integer )</dt> 
<dd>Last access time in seconds since the epoch</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[8]
</pre>
<p>Note that this method may not be reliable on all platforms, most notably Win32 -- FAT32 filesystems appear to work properly, but NTFS filesystems do not.</p> <h3>&quot;csize&quot;</h3>
<p>Get the storage size consumed by the file</p>

<pre>  $csize = $finfo-&gt;csize;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $csize ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Chances are that you don't want to use this method, since its functionality is not supported on most platforms (in which case it always returns 0).</p> <h3>&quot;ctime&quot;</h3>
<p>Get the time the file was last changed</p>

<pre>  $ctime = $finfo-&gt;ctime;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $ctime ( integer )</dt> 
<dd>Inode change time in seconds since the epoch</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[10]
</pre>
<p>The ctime field is non-portable. In particular, you cannot expect it to be a &quot;creation time&quot;, see &quot;Files and Filesystems&quot; in the <i>perlport</i> manpage for details.</p> <h3>&quot;device&quot;</h3>
<p>Get the id of the device the file is on.</p>

<pre>  $device = $finfo-&gt;device;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $device ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[0]
</pre>
<p>Note that this method is non-portable. It doesn't work on all platforms, most notably Win32.</p> <h3>&quot;filetype&quot;</h3>
<p>Get the type of file.</p>

<pre>  $filetype = $finfo-&gt;filetype;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $filetype ( &quot;:filetype constant&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  use APR::Pool;
  use APR::Finfo;
  use APR::Const -compile =&gt; qw(FILETYPE_DIR FILETYPE_REG FINFO_NORM);
  my $pool  = APR::Pool-&gt;new();
  my $finfo = APR::Finfo::stat(&quot;/tmp&quot;, APR::Const::FINFO_NORM, $pool);
  my $finfo = $finfo-&gt;filetype;
  if ($finfo == APR::Const::FILETYPE_REG) {
      print &quot;regular file&quot;;
  }
  elsif ($finfo == APR::Const::FILETYPE_REG) {
      print &quot;directory&quot;;
  }
  else {
      print &quot;other file&quot;;
  }
</pre>
<p>Since <i>/tmp</i> is a directory, this will print:</p>

<pre>  directory
</pre> <h3>&quot;fname&quot;</h3>
<p>Get the pathname of the file (possibly unrooted)</p>

<pre>  $fname = $finfo-&gt;fname;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $filetype ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;group&quot;</h3>
<p>Get the group id that owns the file:</p>

<pre>  $gid = $finfo-&gt;group;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $gid ( number )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[5]
</pre>
<p>Note that this method may not be meaningful on all platforms, most notably Win32. Incorrect results have also been reported on some versions of OSX.</p> <h3>&quot;inode&quot;</h3>
<p>Get the inode of the file.</p>

<pre>  $inode = $finfo-&gt;inode;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $inode ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[1]
</pre>
<p>Note that this method may not be meaningful on all platforms, most notably Win32.</p> <h3>&quot;mtime&quot;</h3>
<p>The time the file was last modified</p>

<pre>  $mtime = $finfo-&gt;mtime;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $mtime ( integer )</dt> 
<dd>Last modify time in seconds since the epoch</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[9]
</pre> <h3>&quot;name&quot;</h3>
<p>Get the file's name (no path) in filesystem case:</p>

<pre>  $name = $finfo-&gt;name;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $device ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;nlink&quot;</h3>
<p>Get the number of hard links to the file.</p>

<pre>  $nlink = $finfo-&gt;nlink;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $nlink ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[3]
</pre> <h3>&quot;protection&quot;</h3>
<p>Get the access permissions of the file. Mimics Unix access rights.</p>

<pre>  $prot = $finfo-&gt;protection;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $prot ( &quot;:fprot constant&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[2]
</pre>
<p>Note: Perl's stat returns an octal number while mod_perl's &quot;protection&quot; returns a hex number.</p>
<p>See perldoc -f stat and APR's file_io for more information on each.</p> <h3>&quot;size&quot;</h3>
<p>Get the size of the file</p>

<pre>  $size = $finfo-&gt;size;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $size ( integer )</dt> 
<dd>Total size of file, in bytes</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[7]
</pre> <h3>&quot;stat&quot;</h3>
<p>Get the specified file's stats.</p>

<pre>  $finfo = APR::Finfo::stat($fname, $wanted_fields, $p);
</pre>
<dl> 
<dt>arg1: $fname ( string )</dt> 
<dd>The path to the file to stat().</dd> 
<dt>arg2: $wanted_fields ( &quot;:finfo constant&quot; )</dt> 
<dd>The desired fields, as a bitmask flag of &quot;APR::FINFO_*&quot; constants. <p>Notice that you can also use the constants that already combine several elements in one. For example &quot;APR::Const::FINFO_PROT&quot; asks for all protection bits, &quot;APR::Const::FINFO_MIN&quot; asks for the following fields: type, mtime, ctime, atime, size and &quot;APR::Const::FINFO_NORM&quot; asks for all atomic unix apr_stat() fields (similar to perl's stat()).</p> </dd> 
<dt>arg3: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>the pool to use to allocate the file stat structure.</dd> 
<dt>ret: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, here is how to get most of the &quot;stat&quot; fields:</p>

<pre>  use APR::Pool ();
  use APR::Finfo ();
  use APR::Const -compile =&gt; qw(FINFO_NORM);
  my $pool = APR::Pool-&gt;new();
  my $finfo = APR::Finfo::stat(&quot;/tmp/test&quot;, APR::Const::FINFO_NORM, $pool);
</pre> <h3>&quot;user&quot;</h3>
<p>Get the user id that owns the file:</p>

<pre>  $uid = $finfo-&gt;user;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>return: $uid ( number )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method returns the same value as Perl's:</p>

<pre>  (stat $filename)[4]
</pre>
<p>Note that this method may not be meaningful on all platforms, most notably Win32.</p> <h3>&quot;valid&quot;</h3>
<p>The bitmask describing valid fields of this apr_finfo_t structure including all available 'wanted' fields and potentially more</p>

<pre>  $valid = $finfo-&gt;valid;
</pre>
<dl> 
<dt>obj: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>arg1: $valid ( bitmask )</dt> 
<dd>This bitmask flag should be bit-OR'ed against &quot;:finfo constant&quot; constants.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
