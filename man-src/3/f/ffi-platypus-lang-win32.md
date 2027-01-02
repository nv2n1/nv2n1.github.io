---
title: "FFI::Platypus::Lang::Win32(3)"
name: "ffi-platypus-lang-win32"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-lang-win32/"
description: "FFI::Platypus::Lang::Win32 – Documentation and tools for using Platypus with the Windows API"
---

<p>FFI::Platypus::Lang::Win32 – Documentation and tools for using Platypus with the Windows API</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use utf8;
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new(
   api  =&gt; 2,
   lib  =&gt; [undef],
 );
 
 # load this plugin
 $ffi-&gt;lang('Win32');
 
 # Pass two double word integer values to the Windows API Beep function.
 $ffi-&gt;attach( Beep =&gt; ['DWORD','DWORD'] =&gt; 'BOOL');
 Beep(262, 300);
 
 # Send a Unicode string to the Windows API MessageBoxW function.
 use constant MB_OK                   =&gt; 0x00000000;
 use constant MB_DEFAULT_DESKTOP_ONLY =&gt; 0x00020000;
 $ffi-&gt;attach( [MessageBoxW =&gt; 'MessageBox'] =&gt; [ 'HWND', 'LPCWSTR', 'LPCWSTR', 'UINT'] =&gt; 'int' );
 MessageBox(undef, "I ❤️ Platypus", "Confession", MB_OK|MB_DEFAULT_DESKTOP_ONLY);
 
 # Get a Unicode string from the Windows API GetCurrentDirectoryW function.
 $ffi-&gt;attach( [GetCurrentDirectoryW =&gt; 'GetCurrentDirectory'] =&gt; ['DWORD', 'LPWSTR'] =&gt; 'DWORD');
 my $buf_size = GetCurrentDirectory(0,undef);
 my $dir = "\0\0" x $buf_size;
 GetCurrentDirectory($buf_size, \$dir) or die $^E;
 print "$dir\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the Windows datatypes used by the Windows API. This means that you can use things like &quot;DWORD&quot; as an alias for &quot;uint32&quot;. The full list of type aliases is not documented here as it may change over time or be dynamic. You can get the list for your current environment with this one-liner:</p>

<pre> perl -MFFI::Platypus::Lang::Win32 -E &quot;say for sort keys %{ FFI::Platypus::Lang::Win32-&gt;native_type_map }&quot;
</pre>
<p>This plugin will also set the correct ABI for use with Win32 API functions. (On 32 bit systems a different ABI is used for Win32 API than what is used by the C library, on 32 bit systems the same ABI is used). Most of the time this exactly what you want, but if you need to use functions that are using the standard C calling convention, but need the Win32 types, you can do that by setting the ABI back immediately after loading the language plugin:</p>

<pre> $ffi-&gt;lang('Win32');
 $ffi-&gt;abi('default_abi');
</pre>
<p>Most of the types should be pretty self-explanatory or at least provided in the Microsoft documentation on the internet, but the use of Unicode strings probably requires some more detail:</p>
<p>[version 1.35]</p>
<p>This plugin also provides &quot;LPCWSTR&quot; and &quot;LPWSTR&quot; &quot;wide&quot; string types which are implemented using FFI::Platypus::Type::WideString. For full details, please see the documentation for that module, and note that &quot;LPCWSTR&quot; is a wide string in the read-only string mode and &quot;LPWSTR&quot; is a wide string in the read-write buffer mode.</p>
<p>The &quot;LPCWSTR&quot; is handled fairly transparently by the plugin, but for when using read-write buffers (&quot;LPWSTR&quot;) with the Win32 API you typically need to allocate a buffer string of the right size. These examples will use &quot;GetCurrentDirectoryW&quot; attached as &quot;GetCurrentDirectory&quot; as in the synopsis above. These are illustrative only, you would normally want to use the Cwd module to get the current working directory.</p>
<dl> 
<dt>default buffer size 2048</dt> 
<dd>The simplest way is to fallback on the rather arbitrary default buffer size of 2048.  <pre> my $dir;
 GetCurrentDirectory(1024, \$dir);
 print &quot;I am in the directory: $dir\n&quot;;
    </pre> <p><b>Discussion</b>: This only works if you know the API that you are using will not ever use more than 2048 bytes. The author believes this to be the case for &quot;GetCurrentDirectoryW&quot; since directory paths in windows have a maximum of 260 characters. If every character was outside the Basic Multilingual Plane (BMP) they would take up exactly 4 characters each. (This is probably not ever the case since the disk volume at least will be a Latin letter). Taking account of the &quot;NULL&quot; termination you would need 260 * 4 + 2 bytes or 1048 bytes.</p> <p>We pass in a reference to our scalar so that the Win32 API can write into it.</p> <p>We are passing in half the number of bytes as the first argument because the API expects the number of &quot;WCHAR&quot; (or &quot;wchar_t&quot;), not the number of bytes or the technically the number of characters since characters can take up either 2 or 4 bytes in UTF-16.</p> </dd> 
<dt>allocate your buffer to your own size.</dt> 
<dd>If possible it is of course always best to allocate exactly the size of buffer that you need.  <pre> my $size = GetCurrentDirectory(0, undef);
 my $dir = &quot;\0\0&quot; x $size;
 GetCurrentDirectory($size, \$dir);
 print &quot;I am in the directory: $dir\n&quot;;
    </pre> <p><b>Discussion</b>: In this case the API provides a way of getting the exact size of buffer that you need. We allocate this in Perl by creating a string of &quot;NULLs&quot; of the right length. The Perl string &quot;\0&quot; is exactly on byte, so we double that before using the &quot;x&quot; operator to multiple that by the size returned by the API.</p> <p>Now, somewhat unexpectedly what is returned is not the same buffer, but a new string in new UTF-8 encoded Perl string. This is what you want most of the time.</p> </dd> 
<dt>initialize your read-write buffer</dt> 
<dd>Some APIs might be modifying an existing string rather than just writing an entirely new one. In that case you still want to allocate a buffer, but you want to initialize it with a value. You can do this by passing an array reference instead of a scalar reference. The firs element of the array is the buffer, and the second is the initialization.  <pre> my $dir;
 GetCurrentDirectory($size, [ \$dir, &quot;I ❤ Perl + Platypus&quot; ]);
    </pre> <p><b>Discussion</b>: Note that this particular API ignores the string passed in and writes over it, but this demonstrates how you would initialize a buffer string. Once again, if $dir is not initialized (is &quot;undef&quot;), then a buffer of the default size of 2048 bytes will be created internally. You can also allocate a specific number of bytes as in the previous example.</p> </dd> 
<dt>allocate memory using &quot;malloc&quot; etc.</dt> 
<dd>You can also allocate memory using &quot;malloc&quot; (see FFI::Platypus::Memory) and encode your string using Encode and copy it using &quot;wcscpy&quot;. This may be appropriate in some cases, but it is beyond the scope of this document.</dd>
</dl> <h2>METHODS</h2> <h3>abi</h3>
<pre> my $abi = FFI::Platypus::Lang::Win32-&gt;abi;
</pre>
<p>This is called internally when the type plugin is loaded by Platypus. It selects the appropriate ABI to make Win32 API function calls.</p> <h3>native_type_map</h3>
<pre> my $hashref = FFI::Platypus::Lang::Win32-&gt;native_type_map;
</pre>
<p>This is called internally when the type plugin is loaded by Platypus. It provides types aliases useful on the Windows platform, so it may also be useful for introspection.</p>
<p>This returns a hash reference containing the native aliases for the Windows API. That is the keys are native Windows API C types and the values are libffi native types.</p>
<p>This will includes types like &quot;DWORD&quot; and &quot;HWND&quot;, and others. The full list may be adjusted over time and may be computed dynamically. To get the full list for your install you can use this one-liner:</p>

<pre> perl -MFFI::Platypus::Lang::Win32 -E &quot;say for sort keys %{ FFI::Platypus::Lang::Win32-&gt;native_type_map }&quot;
</pre> <h3>load_custom_types</h3>
<pre> FFI::Platypus::Lang::Win32-&gt;load_custom_types($ffi);
</pre>
<p>This is called internally when the type plugin is loaded by Platypus. It provides custom types useful on the Windows platform. For now that means the &quot;LPWSTR&quot; and &quot;LPCWSTR&quot; types.</p> <h2>CAVEATS</h2>
<p>The Win32 API isn't a different computer language in the same sense that the other language plugins (those for Fortran or Rust for example). But implementing these types as a language plugin is the most convenient way to do it.</p>
<p>Prior to version 1.35, this plugin didn't provide an implementation for &quot;LPWSTR&quot; or &quot;LPCWSTR&quot;, so in the likely event that you need those types make sure you also require at least that version of Platypus.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The Core Platypus documentation.</dd> 
<dt>FFI::Platypus::Lang</dt> 
<dd>Includes a list of other language plugins for Platypus.</dd> 
<dt>FFI::Platypus::Type::WideString</dt> 
<dd>The wide string type plugin use for &quot;LPWSTR&quot; and &quot;LPCWSTR&quot; types.</dd> 
<dt>Win32::API</dt> 
<dd>Another FFI, but for Windows only.</dd>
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
