---
title: "FFI::Platypus::Type::WideString(3)"
name: "ffi-platypus-type-widestring"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-type-widestring/"
description: "FFI::Platypus::Type::WideString – Platypus custom type for Unicode \"wide\" strings"
---

<p>FFI::Platypus::Type::WideString – Platypus custom type for Unicode &quot;wide&quot; strings</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring', access =&gt; 'read' );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring_w', access =&gt; 'write' );
 
 # call function that takes a constant wide string
 $ffi-&gt;attach( wcscmp =&gt; ['wstring', 'wstring'] =&gt; 'int' );
 my $diff = wcscmp("I ❤ perl + Platypus", "I ❤ perl + Platypus"); # returns 0
 
 # call a function that takes a wide string for writing
 $ffi-&gt;attach( wcscpy =&gt; ['wstring_w', 'wstring'] );
 my $buf;
 wcscpy(\$buf, "I ❤ perl + Platypus");
 print $buf, "\n";  # prints "I ❤ perl + Platypus"
 
 # call a function that takes a wide string for modification
 $ffi-&gt;attach( wcscat =&gt; ['wstring_w', 'wstring'] );
 my $buf;
 wcscat( [ \$buf, "I ❤ perl" ], " + Platypus");
 print $buf, "\n";  # prints "I ❤ perl + Platypus"</code></pre><p>On Windows use with "LPCWSTR":</p><pre><code> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 
 # define some custom Win32 Types
 # to get these automatically see FFI::Platypus::Lang::Win32
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'LPCWSTR', access =&gt; 'read' );
 $ffi-&gt;type('opaque' =&gt; 'HWND');
 $ffi-&gt;type('uint'   =&gt; 'UINT');
 
 use constant MB_OK                   =&gt; 0x00000000;
 use constant MB_DEFAULT_DESKTOP_ONLY =&gt; 0x00020000;
 
 $ffi-&gt;attach( [MessageBoxW =&gt; 'MessageBox'] =&gt; [ 'HWND', 'LPCWSTR', 'LPCWSTR', 'UINT'] =&gt; 'int' );
 
 MessageBox(undef, "I ❤️ Platypus", "Confession", MB_OK|MB_DEFAULT_DESKTOP_ONLY);</code></pre><h2>DESCRIPTION</h2>
<p>This custom type plugin for FFI::Platypus provides support for the native &quot;wide&quot; string type on your platform, if it is available.</p>
<p>Wide strings are made of up wide characters (&quot;wchar_t&quot;, also known as &quot;WCHAR&quot; on Windows) and have enough bits to represent character sets that require larger than the traditional one byte &quot;char&quot;.</p>
<p>These strings are most commonly used on Windows where they are referred to as &quot;LPWSTR&quot; and &quot;LPCWSTR&quot; (The former for read/write buffers and the latter for const read-only strings), where they are encoded as &quot;UTF-16LE&quot;.</p>
<p>They are also supported by libc on many modern Unix systems where they are usually &quot;UTF-32&quot; of the native byte-order of the system. APIs on Unix systems more commonly use UTF-8 which provides some compatibility with ASCII, but you may occasionally find APIs that talk in wide strings. (libarchive, for example, can work in both).</p>
<p>This plugin will detect the native wide string format for you and transparently convert Perl strings, which are typically encoded internally as UTF-8. If for some reason it cannot detect the correct encoding, or if your platform is currently supported, an exception will be thrown (please open a ticket if this is the case). It can be used either for read/write buffers, for const read-only strings, and for return values. It supports these options:</p>
<p>Options:</p>
<dl> 
<dt>access</dt> 
<dd>Either &quot;read&quot; or &quot;write&quot; depending on if you are using a read/write buffer or a const read-only string.</dd> 
<dt>size</dt> 
<dd>For read/write buffer, the size of the buffer to create, if not provided by the caller.</dd>
</dl> <h3>read-only</h3>
<p>Read-only strings are the easiest of all, are converted to the native wide string format in a buffer and are freed after that function call completes.</p>

<pre> $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring' );
 $ffi-&gt;function( wprintf =&gt; [ 'wstring' ] =&gt; [ 'wstring' ] =&gt; 'int' )
      -&gt;call(&quot;I %s perl + Platypus&quot;, &quot;❤&quot;);
</pre>
<p>This is the mode that you want to use when you are calling a function that takes a &quot;const wchar_t*&quot; or a &quot;LPCWSTR&quot;.</p> <h3>return value</h3>
<p>For return values the &quot;access&quot; and &quot;size&quot; options are ignored. The string is simply copied into a Perl native string.</p>

<pre> $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring' );
 # see note below in CAVEATS about wcsdup
 my $str = $ffi-&gt;function( wcsdup =&gt; [ 'wstring' ] =&gt; 'wstring' )
               -&gt;call(&quot;I ❤ perl + Platypus&quot;);
</pre>
<p>This is the mode that you want to use when you are calling a function that returns a &quot;const wchar_t*&quot;, &quot;wchar_t&quot;, &quot;LPWSTR&quot; or &quot;LPCWSTR&quot;.</p> <h3>read/write</h3>
<p>Read/write strings can be passed in one of two ways. Which you choose depends on if you want to initialize the read/write buffer or not.</p>
<dl> 
<dt>default buffer size</dt> 
<dd>The simplest way is to fallback on the default buffer size, which can be specified using the &quot;size&quot; option when creating the custom type.  <pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring',   access =&gt; 'read' );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring_w', access =&gt; 'write', size =&gt; 512 );
 
 $ffi-&gt;attach( wcscpy =&gt; ['wstring_w', 'wstring'] );
 my $buf;
 wcscpy(\$buf, &quot;I ❤ perl + Platypus&quot;);
 print $buf, &quot;\n&quot;;  # prints &quot;I ❤ perl + Platypus&quot;
    </pre> <p><b>Discussion</b>: This is the most sensical approach when the exact size of the buffer is known for all usages of the string type. It can also be sensical if the buffer size is larger than any possible output, though care should be taken since this may be hard to determine reliably.</p> <p>The default size if none is specified when creating the custom type is 2048, which is probably large enough for many uses, but also probably wastes memory for many of them.</p> </dd> 
<dt>allocate your buffer of a specific size</dt> 
<dd>The safest and most memory efficient method is of course to allocate exactly the amount of memory that you need.  <pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring',   access =&gt; 'read'  );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring_w', access =&gt; 'write' );
 
 $ffi-&gt;attach( wcscpy =&gt; ['wstring_w', 'wstring'] );
 my $width = $ffi-&gt;sizeof('wchar_t');
 my $buf = &quot;\0&quot; x ( (length (&quot;I ❤ perl + Platypus&quot;) + 1)*$width);
 wcscpy(\$buf, &quot;I ❤ perl + Platypus&quot;);
 print $buf, &quot;\n&quot;;  # prints &quot;I ❤ perl + Platypus&quot;
    </pre> <p><b>Discussion</b>: By assigning $buf to a string of null characters the length of the source string, plus one (for the null at the end) and then multiplying that by the size of &quot;wchar_t&quot;, you get the exact number of bytes needed for the destination buffer.</p> <p>Note that although we pass in a reference to a buffer, what comes back is converted to a Perl string, which will be internally UTF-8, not stored at the original buffer location. This is slightly awkward, but what you need most of the time.</p> </dd> 
<dt>initialize the read/write buffer</dt> 
<dd>Some functions don't expect empty null padded buffers though, in this case you will want to initialize the buffer.  <pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring',   access =&gt; 'read'  );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring_w', access =&gt; 'write' );
 
 $ffi-&gt;attach( wcscat =&gt; ['wstring_w', 'wstring'] );
 my $buf;
 wcscat( [ \$buf, &quot;I ❤ perl&quot; ], &quot; + Platypus&quot;);
 print $buf, &quot;\n&quot;;  # prints &quot;I ❤ perl + Platypus&quot;
    </pre> <p><b>Discussion</b>: To initialize we pass in an array reference instead of a scalar reference. The first element is a scalar reference to the buffer (which can be pre-allocated or not; if it is not allocated then it will be allocated to the default size for the type). The second argument is what the buffer should be initialized to before the underlying C function is called. The Perl string is encoded into wide string format before being used to initialize the buffer.</p> <p>As before a reference to the translated string is returned, and the buffer that was used to pass in is freed.</p> </dd> 
<dt>allocate memory using &quot;malloc&quot; or &quot;wcsdup&quot; etc.</dt> 
<dd>You can also allocate memory using &quot;malloc&quot; or &quot;wcsdup&quot; to return an opaque type and manipulate it using the libc &quot;wcs*&quot; functions. It will still probably be useful to use this plugin to cast the opaque back to a Perl string. The CAVEATS section below includes several examples.</dd>
</dl>
<p>This is the mode that you want to use when you are calling a function that takes a &lt;wchar_t*&gt; or a &quot;LPWSTR&quot;.</p> <h2>CAVEATS</h2>
<p>As with the Platypus built in &quot;string&quot; type, return values are copied into a Perl scalar. This is usually what you want anyway, but some APIs expect the caller to take responsibility for freeing the pointer to the wide string that it returns. For example, &quot;wcsdup&quot; works in this way. The workaround is to return an opaque pointer, cast it from a wide string and free the pointer.</p>

<pre> use FFI::Platypus::Memory qw( free );
 $ffi-&gt;load_custom_type('::WideString' =&gt; 'wstring' );
 my $ptr = $ffi-&gt;function( wcsdup =&gt; [ 'wstring' ] =&gt; 'opaque' )
               -&gt;call(&quot;I ❤ perl + Platypus&quot;);
 my $str = $ffi-&gt;cast('opaque', 'wstring', $ptr);
 free $ptr;
</pre>
<p>Because of the order in which objects are freed you cannot return a wide string if it is also a wide string argument to a function. For example &quot;wcscpy&quot; may crash if you specify the return value as a wide string:</p>

<pre> # wchar_t *wcscpy(wchar_t *dest, const wchar_t *src);
 $ffi-&gt;attach( wcscpy =&gt; [ 'wstring_w', 'wstring' ] =&gt; 'wstring' ); # no
 my $str;
 wcscpy( \$str, &quot;I ❤ perl + Platypus&quot;);  # may crash on memory error
</pre>
<p>This is because the order in which things are done here are 1. $str is allocated 2. $str is re-encoded as utf and the old buffer is freed 3. the return value is computed based on the $str buffer that was freed.</p>
<p>If you look at &quot;wcscpy&quot; though you don't actually need the return value. To make this code work, you can just ignore the return value:</p>

<pre> $ffi-&gt;attach( wcscpy =&gt; [ 'wstring_w', 'wstring' ] =&gt; 'void' ); # yes
 my $str;
 wcscpy( \$str, &quot;I ❤ perl + Platypus&quot;); # good!
</pre>
<p>On the other hand you do care about the return value from &quot;wcschr&quot;, which returns a pointer to the first occurrence of a character in an argument string:</p>

<pre> # wchar_t *wcschr(const wchar_t *wcs, wchar_t wc);
 $ffi-&gt;attach( wcschr =&gt; [ 'wstring', 'wchar_t' ] =&gt; 'wstring' ); # no
 # this may crash on memory error or return the wrong value
 my $str = wcschr(&quot;I ❤ perl + Platypus&quot;, ord(&quot;❤&quot;));
</pre>
<p>Instead you need to work with pointers and casts to use this function:</p>

<pre> use FFI::Platypus 2.00;
 use FFI::Platypus::Memory qw( free );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2, lib =&gt; [undef] );
 
 $ffi-&gt;attach( wcsdup =&gt; ['wstring'] =&gt; 'opaque' );
 $ffi-&gt;attach( strchr =&gt; [ opaque', 'wchar_t' ] =&gt; 'wstring' );
 
 # create a wcs string in memory using wcsdup
 my $haystack = wcsdup(&quot;I ❤ perl + Platypus&quot;);
 # find the heart and return as a wide string
 my $needle = strchr($haystack, ord(&quot;❤&quot;));
 # safe to free the pointer to the larger string now
 free $haystack;
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>Core Platypus documentation.</dd> 
<dt>FFI::Platypus::Type</dt> 
<dd>Includes documentation on handling &quot;normal&quot; 8 bit C strings among others.</dd> 
<dt>FFI::Platypus::Lang::Win32</dt> 
<dd>Documentation for using Platypus with &quot;LPWSTR&quot; and &quot;LPCWSTR&quot; types on Microsoft Windows. These types are just aliases for the standard C wide strings.</dd>
</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
