---
title: "Devel::MAT::Dumpfile(3)"
name: "devel-mat-dumpfile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-dumpfile/"
description: "\"Devel::MAT::Dumpfile\" – load and analyse a heap dump file"
---

<p>&quot;Devel::MAT::Dumpfile&quot; – load and analyse a heap dump file</p> <h2>SYNOPSIS</h2>
<pre><code>   use Devel::MAT::Dumpfile;
   my $df = Devel::MAT::Dumpfile-&gt;load( "path/to/the/file.pmat" );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a class that loads a heap dump file previously written by Devel::MAT::Dumper. It provides accessor methods to obtain various well-known root starting addresses, or to find arbitrary SVs by address. Each SV is represented by an instance of Devel::MAT::SV.</p> <h2>CONSTRUCTOR</h2> <h3>load</h3>
<pre>   $df = Devel::MAT::Dumpfile-&gt;load( $path, %args );
</pre>
<p>Loads a heap dump file from the given path, and returns a new &quot;Devel::MAT::Dumpfile&quot; instance representing it.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>progress =&gt; CODE</dt> 
<dd>If given, should be a CODE reference to a function that will be called regularly during the loading process, and given a status message to update the user.</dd>
</dl> <h2>METHODS</h2> <h3>perlversion</h3>
<pre>   $version = $df-&gt;perlversion;
</pre>
<p>Returns the version of perl that the heap dump file was created by, as a string in the form 5.14.2.</p> <h3>endian</h3>
<pre>   $endian = $df-&gt;endian;
</pre>
<p>Returns the endian direction of the perl that the heap dump was created by, as either &quot;big&quot; or &quot;little&quot;.</p> <h3>uint_len</h3>
<pre>   $len = $df-&gt;uint_len;
</pre>
<p>Returns the length in bytes of a uint field of the perl that the heap dump was created by.</p> <h3>ptr_len</h3>
<pre>   $len = $df-&gt;ptr_len;
</pre>
<p>Returns the length in bytes of a pointer field of the perl that the heap dump was created by.</p> <h3>nv_len</h3>
<pre>   $len = $df-&gt;nv_len;
</pre>
<p>Returns the length in bytes of a double field of the perl that the heap dump was created by.</p> <h3>ithreads</h3>
<pre>   $ithreads = $df-&gt;ithreads;
</pre>
<p>Returns a boolean indicating whether ithread support was enabled in the perl that the heap dump was created by.</p> <h3>roots</h3>
<pre>   %roots = $df-&gt;roots;
</pre>
<p>Returns a key/value pair list giving the names and SVs at each of the roots.</p> <h3>roots_strong</h3>
<pre>   %roots = $df-&gt;roots_strong;
</pre>
<p>Returns a key/value pair list giving the names and SVs at each of the roots that count as strong references.</p> <h3>roots_weak</h3>
<pre>   %roots = $df-&gt;roots_weak;
</pre>
<p>Returns a key/value pair list giving the names and SVs at each of the roots that count as strong references.</p> <h3>ROOTS</h3>
<pre>   $sv = $df-&gt;ROOT;
</pre>
<p>For each of the root names given below, a method exists with that name which returns the SV at that root:</p>

<pre>   main_cv
   defstash
   mainstack
   beginav
   checkav
   unitcheckav
   initav
   endav
   strtabhv
   envgv
   incgv
   statgv
   statname
   tmpsv
   defgv
   argvgv
   argvoutgv
   argvout_stack
   fdpidav
   preambleav
   modglobalhv
   regex_padav
   sortstash
   firstgv
   secondgv
   debstash
   stashcache
   isarev
   registered_mros
</pre> <h3>root_descriptions</h3>
<pre>   %rootdescs = $df-&gt;root_descriptions;
</pre>
<p>Returns a key/value pair list giving the (method) name and description text of each of the possible roots.</p> <h3>root_at</h3>
<pre>   $addr = $df-&gt;root_at( $name );
</pre>
<p>Returns the SV address of the given named root.</p> <h3>root</h3>
<pre>   $sv = $df-&gt;root( $name );
</pre>
<p>Returns the given root SV.</p> <h3>heap</h3>
<pre>   @svs = $df-&gt;heap;
</pre>
<p>Returns all of the heap-allocated SVs, in no particular order</p> <h3>stack</h3>
<pre>   @svs = $df-&gt;stack;
</pre>
<p>Returns all the SVs on the stack</p> <h3>contexts</h3>
<pre>   @ctxs = $df-&gt;contexts;
</pre>
<p>Returns a list of Devel::MAT::Context objects representing the call context stack in the dumpfile.</p> <h3>sv_at</h3>
<pre>   $sv = $df-&gt;sv_at( $addr );
</pre>
<p>Returns the SV at the given address, or &quot;undef&quot; if one does not exist.</p>
<p>(Note that this is unambiguous, as a Perl-level &quot;undef&quot; is represented by the immortal &quot;Devel::MAT::SV::UNDEF&quot; SV).</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
