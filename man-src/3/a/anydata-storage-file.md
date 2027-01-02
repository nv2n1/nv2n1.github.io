---
title: "AnyData::Storage::File(3)"
name: "anydata-storage-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-storage-file/"
description: "AnyData::Storage::File"
---

<pre> AnyData::Storage::File -- manipulate files with rich warnings
</pre> <h2>DESCRIPTION</h2>
<pre> Opens, reads from, writes to, creates and destroys files with numerous
 options for error handling, flocking, binmode, etc.
 The simplest form is the equivalent of
       my $f    = AnyData::Storage::File-&gt;new(dirs=&gt;\@dirs,flock=&gt;1);
       my $str1 = $f-&gt;adSlurp($file);
       
       for( @dirs ) {
           open(IN,$file) or die $!;
       }
       sub slurp {
           local *IN;
           local $/ = undef;
       }
 But, depending on how you set the default behaviour
</pre> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $f = AnyData::Storage::File-&gt;new;
 $f-&gt;set('binmode',1|0);
 $f-&gt;set('PrintError',1|0);
 $f-&gt;set('RaiseError',1|0);
 $f-&gt;set('Trace',1|0);
 $f-&gt;set('f_dir',$dir|$dir_array)</code></pre><p>&lt; input, fail if doesn't exist &gt; output, truncate if exists, create if doesn't &gt;&gt; append, create if doesn't exist +&lt; read/write, fail if doesn't exist</p><p>r = &lt; r+ =</p><h2><b>new()</b></h2>
<pre> my $f = AnyData::Storage::File-&gt;new;
 or
 my $f = AnyData::Storage::File-&gt;new( %flags );
 %flags is a hash which can contain any or all of:
     f_dir      =&gt; $directory,   # defaults to './' (
     binmode    =&gt; $binmode,     # defaults to 0 (doesn't binmode files)
     printError =&gt; $warnings,    # defaults to 1 (print warning on errors)
</pre> <h2>open_local_file( $fname, $mode );</h2>
<pre> Mode is one of
 a = append     open for reading &amp; writing, create if doesn't exist
 r = read       open for reading, fail if doesn't exist
 u = open       open for reading &amp; writing, fail if doesn't exist
 c = create     open for reading &amp; writing, fail if it already exists
 o = overwrite  open for reading &amp; writing, overwrite if it already exists
 Additionally, all modes fail if the file can't be opened.  On systems
 that support flock, 'r' fails if a shared lock can not be obtained; the
 other modes fail if an exclusive lock can't be obtained.
</pre>
