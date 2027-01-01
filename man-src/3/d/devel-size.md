---
title: "Devel::Size(3)"
name: "devel-size"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-size/"
description: "Devel::Size – Perl extension for finding the memory usage of Perl variables"
---

<p>Devel::Size – Perl extension for finding the memory usage of Perl variables</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::Size qw(size total_size);
  my $size = size("A string");
  my @foo = (1, 2, 3, 4, 5);
  my $other_size = size(\@foo);
  my $foo = {a =&gt; [1, 2, 3],
      b =&gt; {a =&gt; [1, 3, 4]}
         };
  my $total_size = total_size($foo);</code></pre><h2>DESCRIPTION</h2>
<p>This module figures out the real size of Perl variables in bytes, as accurately as possible.</p>
<p>Call functions with a reference to the variable you want the size of. If the variable is a plain scalar it returns the size of this scalar. If the variable is a hash or an array, use a reference when calling.</p> <h2>FUNCTIONS</h2> <h3>size($ref)</h3>
<p>The &quot;size&quot; function returns the amount of memory the variable returns. If the variable is a hash or an array, it only reports the amount used by the structure, <i>not</i> the contents.</p> <h3>total_size($ref)</h3>
<p>The &quot;total_size&quot; function will traverse the variable and look at the sizes of contents. Any references contained in the variable will also be followed, so this function can be used to get the total size of a multidimensional data structure. At the moment there is no way to get the size of an array or a hash and its elements without using this function.</p> <h2>EXPORT</h2>
<p>None but default, but optionally &quot;size&quot; and &quot;total_size&quot;.</p> <h2>UNDERSTANDING MEMORY ALLOCATION</h2>
<p>Please note that the following discussion of memory allocation in perl is based on the perl 5.8.0 sources. While this is generally applicable to all versions of perl, some of the gory details are omitted. It also makes some presumptions on how your system memory allocator works so, while it will be generally correct, it may not exactly reflect your system. (Generally the only issue is the size of the constant values we'll talk about, not their existence)</p> <h3>The C library</h3>
<p>It's important first to understand how your OS and libraries handle memory. When the perl interpreter needs some memory, it asks the C runtime library for it, using the malloc() call. &quot;malloc&quot; has one parameter, the size of the memory allocation you want, and returns a pointer to that memory. &quot;malloc&quot; also makes sure that the pointer it returns to you is properly aligned. When you're done with the memory you hand it back to the library with the free() call. &quot;free&quot; has one parameter, the pointer that &quot;malloc&quot; returned. There are a couple of interesting ramifications to this.</p>
<p>Because malloc has to return an aligned pointer, it will round up the memory allocation to make sure that the memory it returns is aligned right. What that alignment is depends on your CPU, OS, and compiler settings, but things are generally aligned to either a 4 or 8 byte boundary. That means that if you ask for 1 byte, &quot;malloc&quot; will silently round up to either 4 or 8 bytes, though it doesn't tell the program making the request, so the extra memory can't be used.</p>
<p>Since &quot;free&quot; isn't given the size of the memory chunk you're freeing, it has to track it another way. Most libraries do this by tacking on a length field just before the memory it hands to your program. (It's put before the beginning rather than after the end because it's less likely to get mangled by program bugs) This size field is the size of your platform integer, Generally either 4 or 8 bytes.</p>
<p>So, if you asked for 1 byte, malloc would build something like this:</p>

<pre>     +------------------+
     | 4 byte length    |
     +------------------+ &lt;----- the pointer malloc returns
     | your 1 byte      |
     +------------------+
     | 3 bytes padding  |
     +------------------+
</pre>
<p>As you can see, you asked for 1 byte but &quot;malloc&quot; used 8. If your integers were 8 bytes rather than 4, &quot;malloc&quot; would have used 16 bytes to satisfy your 1 byte request.</p>
<p>The C memory allocation system also keeps a list of free memory chunks, so it can recycle freed memory. For performance reasons, some C memory allocation systems put a limit to the number of free segments that are on the free list, or only search through a small number of memory chunks waiting to be recycled before just allocating more memory from the system.</p>
<p>The memory allocation system tries to keep as few chunks on the free list as possible. It does this by trying to notice if there are two adjacent chunks of memory on the free list and, if there are, coalescing them into a single larger chunk. This works pretty well, but there are ways to have a lot of memory on the free list yet still not have anything that can be allocated. If a program allocates one million eight-byte chunks, for example, then frees every other chunk, there will be four million bytes of memory on the free list, but none of that memory can be handed out to satisfy a request for 10 bytes. This is what's referred to as a fragmented free list, and can be one reason why your program could have a lot of free memory yet still not be able to allocate more, or have a huge process size and still have almost no memory actually allocated to the program running.</p> <h3>Perl</h3>
<p>Perl's memory allocation scheme is a bit convoluted, and more complex than can really be addressed here, but there is one common spot where Perl's memory allocation is unintuitive, and that's for hash keys.</p>
<p>When you have a hash, each entry has a structure that points to the key and the value for that entry. The value is just a pointer to the scalar in the entry, and doesn't take up any special amount of memory. The key structure holds the hash value for the key, the key length, and the key string. (The entry and key structures are separate so perl can potentially share keys across multiple hashes)</p>
<p>The entry structure has three pointers in it, and takes up either 12 or 24 bytes, depending on whether you're on a 32 bit or 64 bit system. Since these structures are of fixed size, perl can keep a big pool of them internally (generally called an arena) so it doesn't have to allocate memory for each one.</p>
<p>The key structure, though, is of variable length because the key string is of variable length, so perl has to ask the system for a memory allocation for each key. The base size of this structure is 8 or 16 bytes (once again, depending on whether you're on a 32 bit or 64 bit system) plus the string length plus two bytes.</p>
<p>Since this memory has to be allocated from the system there's the malloc size-field overhead (4 or 8 bytes) plus the alignment bytes (0 to 7, depending on your system and the key length) that get added on to the chunk perl requests. If the key is only 1 character, and you're on a 32 bit system, the allocation will be 16 bytes. If the key is 7 characters then the allocation is 24 bytes on a 32 bit system. If you're on a 64 bit system the numbers get even larger.</p> <h2>DANGERS</h2>
<p>Since version 0.72, Devel::Size uses a new pointer tracking mechanism that consumes far less memory than was previously the case. It does this by using a bit vector where 1 bit represents each 4- or 8-byte aligned pointer (32- or 64-bit platform dependent) that could exist. Further, it segments that bit vector and only allocates each chunk when an address is seen within that chunk. Since version 0.73, chunks are allocated in blocks of 2**16 bits (ie 8K), accessed via a 256-way tree. The tree is 2 levels deep on a 32 bit system, 6 levels deep on a 64 bit system. This avoids having make any assumptions about address layout on 64 bit systems or trade offs about sizes to allocate. It assumes that the addresses of allocated pointers are reasonably contiguous, so that relevant parts of the tree stay in the CPU cache.</p>
<p>Besides saving a lot of memory, this change means that Devel::Size runs significantly faster than previous versions.</p> <h2>Messages: texts originating from this module.</h2> <h3>Errors</h3>
<dl> 
<dt>&quot;Devel::Size: Unknown variable type&quot;</dt> 
<dd>The thing (or something contained within it) that you gave to <b>total_size()</b> was unrecognisable as a Perl entity.</dd>
</dl> <h3>warnings</h3>
<p>These messages warn you that for some types, the sizes calculated may not include everything that could be associated with those types. The differences are usually insignificant for most uses of this module.</p>
<p>These may be disabled by setting</p>

<pre>    $Devel::Size::warn = 0
</pre>
<dl> 
<dt>&quot;Devel::Size: Calculated sizes for CVs are incomplete&quot;</dt> 
 
<dt>&quot;Devel::Size: Calculated sizes for FMs are incomplete&quot;</dt> 
 
<dt>&quot;Devel::Size: Calculated sizes for compiled regexes are incompatible, and probably always will be&quot;</dt> 

</dl> <h3>New warnings since 0.72</h3>
<p>Devel::Size has always been vulnerable to trapping when traversing Perl's internal data structures, if it encounters uninitialised (dangling) pointers.</p>
<p>MSVC provides exception handling able to deal with this possibility, and when built with MSVC Devel::Size will now attempt to ignore (or log) them and continue. These messages are mainly of interest to Devel::Size and core developers, and so are disabled by default.</p>
<p>They may be enabled by setting</p>

<pre>    $Devel::Size::dangle = 0
</pre>
<dl> 
<dt>&quot;Devel::Size: Can't determine class of operator OPx_XXXX, assuming BASEOP\n&quot;</dt> 
 
<dt>&quot;Devel::Size: Encountered bad magic at: 0xXXXXXXXX&quot;</dt> 
 
<dt>&quot;Devel::Size: Encountered dangling pointer in opcode at: 0xXXXXXXXX&quot;</dt> 
 
<dt>&quot;Devel::Size: Encountered invalid pointer: 0xXXXXXXXX&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Doesn't currently walk all the bits for code refs, formats, and IO. Those throw a warning, but a minimum size for them is returned.</p>
<p>Devel::Size only counts the memory that perl actually allocates. It doesn't count 'dark' memory--memory that is lost due to fragmented free lists, allocation alignments, or C library overhead.</p> <h2>AUTHOR</h2>
<p>Dan Sugalski dan@sidhe.org</p>
<p>Small portion taken from the B module as shipped with perl 5.6.2.</p>
<p>Previously maintained by Tels &lt;http://bloodgate.com&gt;</p>
<p>New pointer tracking &amp; exception handling for 0.72 by BrowserUK</p>
<p>Currently maintained by Nicholas Clark</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 Dan Sugalski, Copyright (C) 2007-2008 Tels</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl v5.8.8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Devel::Size::Report.</p>
