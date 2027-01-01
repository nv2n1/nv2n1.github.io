---
title: "PDL::DiskCache(3)"
name: "pdl-diskcache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-diskcache/"
description: "PDL::DiskCache – Non-memory-resident array object"
---

<p>PDL::DiskCache -- Non-memory-resident array object</p> <h2>SYNOPSIS</h2>
<p>NON-OO:</p><pre><code>   use PDL::DiskCache;
   tie @a,'PDL::DiskCache', \@files, \%options;
   imag $a[3];</code></pre><p>OO:</p><pre><code>   use PDL::DiskCache;
   $x = diskcache(\@files,\%options);
   imag $x-&gt;[3];</code></pre><p>or</p><pre><code>   use PDL::DiskCache;
   $x = PDL::DiskCache-&gt;new(\@files,\%options);
   imag $x-&gt;[4];</code></pre><dl> 
<dt>\@files</dt> 
<dd>an array ref containing a list of file names</dd> 
<dt>\%options</dt> 
<dd>a hash ref containing options for the PDL::DiskCache object (see &quot;TIEARRAY&quot; below for details)</dd>
</dl><h2>DESCRIPTION</h2>
<p>A PDL::DiskCache object is a perl &quot;tied array&quot; that is useful for operations where you have to look at a large collection of PDLs one or a few at a time (such as tracking features through an image sequence). You can write prototype code that uses a perl list of a few PDLs, then scale up to to millions of PDLs simply by handing the prototype code a DiskCache tied array instead of a native perl array. The individual PDLs are stored on disk and a few of them are swapped into memory on a FIFO basis. You can set whether the data are read-only or writeable.</p>
<p>By default, PDL::DiskCache uses FITS files to represent the PDLs, but you can use any sort of file at all -- the read/write routines are the only place where it examines the underlying data, and you can specify the routines to use at construction time (or, of course, subclass PDL::DiskCache).</p>
<p>Items are swapped out on a FIFO basis, so if you have 10 slots and an expression with 10 items in it then you're OK (but you probably want more slots than that); but if you use more items in an expression than there are slots, thrashing will occur!</p>
<p>The hash ref interface is kept for historical reasons; you can access the <b>sync()</b> and <b>purge()</b> method calls directly from the returned array ref.</p> <h2>Shortcomings &amp; caveats</h2>
<p>There's no file locking, so you could really hose yourself by having two of these things going at once on the same files.</p>
<p>Since this is a tied array, things like Dumper traverse it transparently. That is sort-of good but also sort-of dangerous. You wouldn't want to <b>PDL::Dumper::sdump()</b> a large PDL::DiskCache, for example -- that would defeat the purpose of using a PDL::DiskCache in the first place.</p> <h2>Author, license, no warranty</h2>
<p>Copyright 2001, Craig DeForest</p>
<p>This code may be distributed under the same terms as Perl itself (license available at &lt;http://www.perl.org&gt;). Copying, reverse engineering, distribution, and modification are explicitly allowed so long as this notice is preserved intact and modified versions are clearly marked as such.</p>
<p>If you modify the code and it's useful, please send a copy of the modified version to cdeforest@solar.stanford.edu.</p>
<p>This package comes with NO WARRANTY.</p> <h2>FUNCTIONS</h2> <h3>diskcache</h3>
<p>Object constructor.</p>

<pre>  $x = diskcache(\@f,\%options);
</pre>
<p>Options</p>
<dl> 
<dt>•</dt> 
<dd>See the TIEARRAY options, below.</dd>
</dl> <h3>TIEARRAY</h3>
<p>Tied-array constructor; invoked by perl during object construction.</p>

<pre>  TIEARRAY(class,\@f,\%options)
</pre>
<p>Options</p>
<dl> 
<dt>ro (default 0)</dt> 
<dd>If set, treat the files as read-only (modifications to the tied array will only persist until the changed elements are swapped out)</dd> 
<dt>rw (default 1)</dt> 
<dd>If set, allow reading and writing to the files. Because there's currently no way to determine reliably whether a PDL has been modified, rw files are always written to disk when they're swapped out -- this causes a slight performance hit.</dd> 
<dt>mem (default 20)</dt> 
<dd>Number of files to be cached in memory at once.</dd> 
<dt>read (default \&amp;rfits)</dt> 
<dd>A function ref pointing to code that will read list objects from disk. The function must have the same syntax as rfits: $object = rfits(filename).</dd> 
<dt>write (default \&amp;wfits)</dt> 
<dd>A function ref pointing to code that will write list objects to disk. The function must have the same syntax as wfits: func(object,filename).</dd> 
<dt>bless (default 0)</dt> 
<dd>If set to a nonzero value, then the array ref gets blessed into the DiskCache class for for easier access to the &quot;purge&quot; and &quot;sync&quot; methods. This means that you can say &quot;$x-&gt;sync&quot; instead of the more complex &quot;(%{tied @$x})-&gt;sync&quot;, but &quot;ref $x&quot; will return &quot;PDL::DiskCache&quot; instead of &quot;ARRAY&quot;, which could break some code.</dd> 
<dt>verbose (default 0)</dt> 
<dd>Get chatty.</dd>
</dl> <h3>purge</h3>
<p>Remove an item from the oldest slot in the cache, writing to disk as necessary. You also send in how many slots to purge (default 1; sending in -1 purges everything.)</p>
<p>For most uses, a nice MODIFIED flag in the data structure could save some hassle here. But PDLs can get modified out from under us with slicing and .= -- so for now we always assume everything is tainted and must be written to disk.</p> <h3>sync</h3>
<p>In a rw cache, flush items out to disk but retain them in the cache.</p>
<p>Accepts a single scalar argument, which is the index number of a single item that should be written to disk. Passing (-1), or no argument, writes all items to disk, similar to purge(-1).</p>
<p>For ro caches, this is a not-too-slow (but safe) no-op.</p> <h3>DESTROY</h3>
<p>This is the perl hook for object destruction. It just makes a call to &quot;sync&quot;, to flush the cache out to disk. Destructor calls from perl don't happen at a guaranteed time, so be sure to call &quot;sync&quot; if you need to ensure that the files get flushed out, e.g. to use 'em somewhere else.</p>
