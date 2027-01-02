---
title: "Cache::File::Heap(3)"
name: "cache-file-heap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-file-heap/"
description: "Cache::File::Heap – A file based heap for use by Cache::File"
---

<p>Cache::File::Heap – A file based heap for use by Cache::File</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::File::Heap;
  $heap = Cache::File::Heap-&gt;new('/path/to/some/heap/file');
  $heap-&gt;add($key, $val);
  ($key, $val) = $heap-&gt;minimum;
  ($key, $val) = $heap-&gt;extract_minimum;
  $heap-&gt;delete($key, $val);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper around a Berkeley DB using a btree structure to implement a heap. It is specifically for use by Cache::File for storing expiry times (although with a bit of work it could be made more general).</p>
<p>See LIMITATIONS below.</p> <h2>CONSTRUCTOR</h2>
<pre>  my $heap = Cache::File::Heap-&gt;new( [$dbfile] );
</pre>
<p>The heap constructor takes an optional argument which is the name of the database file to open. If specified, it will attempt to open the database during construction. A new Cache::File::Heap blessed reference will be returned, or undef if the open failed.</p> <h2>METHODS</h2>
<dl> 
<dt>$h-&gt;open($dbfile)</dt> 
<dd>Opens the specified database file.</dd> 
<dt>$h-&gt;<b>close()</b></dt> 
<dd>Closes a previously opened heap database. Note that the database will be automatically closed when the heap reference is destroyed.</dd> 
<dt>$h-&gt;add($key, $val)</dt> 
<dd>Adds a key and value pair to the heap. Currently the key should be a number, whilst the value may be any scalar. Invokes 'die' on failure (use eval to catch it).</dd> 
<dt>$h-&gt;delete($key, $val)</dt> 
<dd>Removes a key and value pair from the heap. Returns 1 if the pair was found and removed, or 0 otherwise.</dd> 
<dt>($key, $val) = $h-&gt;<b>minimum()</b></dt> 
<dd>In list context, returns the smallest key and value pair from the heap. In scalar context only the key is returned. Note smallest is defined via a numerical comparison (hence keys should always be numbers).</dd> 
<dt>($key, $vals) = $h-&gt;<b>minimum_dup()</b></dt> 
<dd>In list context, returns the smallest key and an array reference containing all the values for that key from the heap. In scalar context only the key is returned.</dd> 
<dt>($key, $val) = $h-&gt;<b>extract_minimum()</b></dt> 
<dd>As for $h-&gt;<b>minimum()</b>, but the key and value pair is removed from the heap.</dd> 
<dt>($key, $vals) = $h-&gt;<b>extract_minimum_dup()</b></dt> 
<dd>As for $h-&gt;<b>minimum_dup()</b>, but all the values are removed from the heap.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::File</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Heap.pm,v 1.6 2006/01/31 15:23:58 caleishm Exp $</p>
