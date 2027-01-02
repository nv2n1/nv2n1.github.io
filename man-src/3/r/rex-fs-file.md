---
title: "Rex::FS::File(3)"
name: "rex-fs-file"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-fs-file/"
description: "Rex::FS::File – File Class"
---

<p>Rex::FS::File – File Class</p> <h2>DESCRIPTION</h2>
<p>This is the File Class used by <i>file_write</i> and <i>file_read</i>.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Interface::File;
 my $fh = Rex::Interface::File-&gt;create('Local');
 $fh-&gt;open( '&lt;', 'filename' );
 my $file = Rex::FS::File-&gt;new(fh =&gt; $fh);
 $file-&gt;read($len);
 $file-&gt;read_all;
 $file-&gt;write($buf);
 $file-&gt;close;</code></pre><h2>CLASS METHODS</h2> <h3>new</h3>
<p>This is the constructor. You need to set the filehandle which the object should work on or pass a filename. If you pass a filehandle, it has to be a &quot;Rex::Interface::File::*&quot; object</p>

<pre> my $fh = Rex::Interface::File-&gt;create('Local');
 $fh-&gt;open( '&lt;', 'filename' );
 my $file = Rex::FS::File-&gt;new(fh =&gt; $fh);
</pre>
<p>Create a &quot;Rex::FS::File&quot; object with a filename</p>

<pre> # open a local file in read mode
 my $file = Rex::FS::File-&gt;new(
   filename =&gt; 'filename',
   mode     =&gt; 'r', # or '&lt;'
   type     =&gt; 'Local',
 );
 # or shorter
 my $file = Rex::FS::File-&gt;new( filename =&gt; 'filename' );
 # open a local file in write mode
 my $file = Rex::FS::File-&gt;new(
   filename =&gt; 'filename',
   mode     =&gt; 'w', # or '&gt;'
 );
</pre>
<p>Allowed modes:</p>

<pre> &lt;  read
 r  read
 &gt;  write
 w  write
 &gt;&gt; append
 a  append
</pre>
<p>For allowed &quot;types&quot; see documentation of Rex::Interface::File.</p> <h3>write($buf)</h3>
<p>Write $buf into the filehandle.</p>

<pre> $file-&gt;write(&quot;Hello World&quot;);
</pre> <h3>seek($offset)</h3>
<p>Seek to the file position $offset.</p>
<p>Set the file pointer to the 5th byte.</p>

<pre> $file-&gt;seek(5);
</pre> <h3>read($len)</h3>
<p>Read $len bytes out of the filehandle.</p>

<pre> my $content = $file-&gt;read(1024);
</pre> <h3>read_all</h3>
<p>Read everything out of the filehandle.</p>

<pre> my $content = $file-&gt;read_all;
</pre> <h3>close</h3>
<p>Close the file.</p>

<pre> $file-&gt;close;
</pre>
