---
title: "IO::Dir(3)"
name: "io-dir"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-dir/"
description: "IO::Dir – supply object methods for directory handles"
---

<p>IO::Dir – supply object methods for directory handles</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Dir;
    my $d = IO::Dir-&gt;new(".");
    if (defined $d) {
        while (defined($_ = $d-&gt;read)) { something($_); }
        $d-&gt;rewind;
        while (defined($_ = $d-&gt;read)) { something_else($_); }
        undef $d;
    }
    tie my %dir, 'IO::Dir', ".";
    foreach (keys %dir) {
        print $_, " " , $dir{$_}-&gt;size,"\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;IO::Dir&quot; package provides two interfaces to perl's directory reading routines.</p>
<p>The first interface is an object approach. &quot;IO::Dir&quot; provides an object constructor and methods, which are just wrappers around perl's built in directory reading routines.</p>
<dl> 
<dt>new ( [ DIRNAME ] )</dt> 
<dd>&quot;new&quot; is the constructor for &quot;IO::Dir&quot; objects. It accepts one optional argument which, if given, &quot;new&quot; will pass to &quot;open&quot;</dd>
</dl>
<p>The following methods are wrappers for the directory related functions built into perl (the trailing 'dir' has been removed from the names). See perlfunc for details of these functions.</p>
<dl> 
<dt>open ( DIRNAME )</dt> 
 
<dt>read ()</dt> 
 
<dt>seek ( POS )</dt> 
 
<dt>tell ()</dt> 
 
<dt>rewind ()</dt> 
 
<dt>close ()</dt> 

</dl>
<p>&quot;IO::Dir&quot; also provides an interface to reading directories via a tied hash. The tied hash extends the interface beyond just the directory reading routines by the use of &quot;lstat&quot;, from the &quot;File::stat&quot; package, &quot;unlink&quot;, &quot;rmdir&quot; and &quot;utime&quot;.</p>
<dl> 
<dt>tie %hash, 'IO::Dir', DIRNAME [, OPTIONS ]</dt> 

</dl>
<p>The keys of the hash will be the names of the entries in the directory. Reading a value from the hash will be the result of calling &quot;File::stat::lstat&quot;. Deleting an element from the hash will delete the corresponding file or subdirectory, provided that &quot;DIR_UNLINK&quot; is included in the &quot;OPTIONS&quot;.</p>
<p>Assigning to an entry in the hash will cause the time stamps of the file to be modified. If the file does not exist then it will be created. Assigning a single integer to a hash element will cause both the access and modification times to be changed to that value. Alternatively a reference to an array of two values can be passed. The first array element will be used to set the access time and the second element will be used to set the modification time.</p> <h2>SEE ALSO</h2>
<p>File::stat</p> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2003 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
