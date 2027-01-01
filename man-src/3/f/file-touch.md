---
title: "File::Touch(3)"
name: "file-touch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-touch/"
description: "File::Touch – update file access and modification times, optionally creating files if needed"
---

<p>File::Touch – update file access and modification times, optionally creating files if needed</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Touch 0.12;
 @file_list = ('one.txt','../two.doc');
 $count = touch(@file_list);
 use File::Touch;
 $reference_file = '/etc/passwd';
 $touch_obj = File::Touch-&gt;new(
                  reference =&gt; $reference_file,
                  no_create =&gt; 1
              );
 @file_list = ('one.txt','../two.doc');
 $count     = $touch_obj-&gt;touch(@file_list);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides both a functional and OO interface for changing the file access and modification times on files. It can optionally create the file for you, if it doesn't exist.</p>
<p><b>Note</b>: you should specify a minimum version of 0.12, as per the SYNOPSIS, as that fixed an issue that affected systems that have sub-second granularity on those file times.</p>
<p>Here's a list of arguments that can be used with the object-oriented contruction:</p>
<dl> 
<dt>atime_only =&gt; [0|1]</dt> 
<dd>If nonzero, change only the access time of files. Default is zero.</dd> 
<dt>mtime_only =&gt; [0|1]</dt> 
<dd>If nonzero, change only the modification time of files. Default is zero.</dd> 
<dt>no_create =&gt; [0|1]</dt> 
<dd>If nonzero, do not create new files. Default is zero.</dd> 
<dt>reference =&gt; $reference_file</dt> 
<dd>If defined, use timestamps from this file instead of current time. The timestamps are read from the reference file when the object is created, not when &quot;&lt;-&quot;touch&gt;&gt; is invoked. Default is undefined.</dd> 
<dt>time =&gt; $time</dt> 
<dd>If defined, then this value will be used for both access time and modification time, whichever of those are set. This time is overridden by the &quot;atime&quot; and &quot;mtime&quot; arguments, if you use them.</dd> 
<dt>atime =&gt; $time</dt> 
<dd>If defined, use this time (in epoch seconds) instead of current time for access time.</dd> 
<dt>mtime =&gt; $time</dt> 
<dd>If defined, use this time (in epoch seconds) instead of current time for modification time.</dd>
</dl> <h2>Examples</h2> <h3>Update access and modification times, creating nonexistent files</h3>
<pre> use File::Touch;
 my @files = ('one','two','three');
 my $count = touch(@files);
 print &quot;$count files updated\n&quot;;
</pre> <h3>Set access time forward, leave modification time unchanged</h3>
<pre> use File::Touch;
 my @files = ('one','two','three');
 my $day = 24*60*60;
 my $time = time() + 30 * $day;
 my $ref = File::Touch-&gt;new( atime_only =&gt; 1, time =&gt; $time );
 my $count = $ref-&gt;touch(@files);
 print &quot;$count files updated\n&quot;;
</pre> <h3>Set modification time back, update access time, do not create nonexistent files</h3>
<pre> use File::Touch;
 my @files = ('one','two','three');
 my $day = 24*60*60;
 my $time = time() - 30 * $day;
 my $ref = File::Touch-&gt;new( mtime =&gt; $time, no_create =&gt; 1 );
 my $count = $ref-&gt;touch(@files);
 print &quot;$count files updated\n&quot;;
</pre> <h3>Make a change to a file, keeping its timestamps unchanged</h3>
<pre> use File::Touch;
 my $date_restorer = File::Touch-&gt;new(reference =&gt; $file);
 # Update the contents of $file here.
 $date_restorer-&gt;touch($file);
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/File-Touch&gt;</p> <h2>AUTHOR</h2>
<p>Nigel Wetters Gourlay (nwetters@cpan.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001,2007,2009 Nigel Wetters Gourlay. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
