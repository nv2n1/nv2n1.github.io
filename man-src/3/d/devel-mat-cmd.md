---
title: "Devel::MAT::Cmd(3)"
name: "devel-mat-cmd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-cmd/"
description: "\"Devel::MAT::Cmd\" – abstractions for providing commands for \"Devel::MAT\""
---

<p>&quot;Devel::MAT::Cmd&quot; – abstractions for providing commands for &quot;Devel::MAT&quot;</p> <h2>METHODS</h2> <h3>printf</h3>
<pre>  Devel::MAT::Cmd-&gt;printf( $fmt, @args )
</pre>
<p>Behaves like perl's core printf() function. Additionally, any argument for a %s conversion may also be the result of one of the following &quot;format_*&quot; methods, which may return a String::Tagged instance.</p> <h3>print_table</h3>
<pre>  Devel::MAT::Cmd-&gt;print_table( $rows, %opts )
</pre>
<p>Given a 2D array-of-arrays containing strings (which may be plain or formatted ones returned by the various &quot;format_*&quot; methods), prints them formatted in a table shape, aligning the columns.</p>
<p>An element of $rows may be an empty arrayref. This will cause a row of divisions to be drawn using hyphens (&quot;-&quot;) the full width of each column.</p>
<p>The following named %ops may be supplied:</p>
<dl> 
<dt>headings =&gt; ARRAY[STRING]</dt> 
<dd>A list of strings per column to place at the top of the table. These may be formatted differently to distinguish them.</dd> 
<dt>sep =&gt; ARRAY[STRING] or STRING</dt> 
<dd>A list of strings per column (or one single string to apply equally to them all) specifying the separator string to print after each columns. Will default to a single space if not supplied. Note that this string is interpolated into a &quot;sprintf&quot; format string, so any &quot;%&quot; marks it may contain should be doubled.</dd> 
<dt>align =&gt; ARRAY[STRING] or STRING</dt> 
<dd>A list of strings per column (or one single string to apply equally to them all) specifying the alignment of data in the column. Aligns to the right if the value is &quot;right&quot;.</dd> 
<dt>indent =&gt; INT</dt> 
<dd>A number of spaces to prefix before every row of output. Defaults to zero if not supplied.</dd>
</dl> <h3>format_note</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_note( $str, $idx )
</pre>
<p>Apply some sort of styling to the a given string.</p>
<p>Starting from zero, successively higher integer values for $idx may influence the style further. Output with the same index value will appear the same. The implementation should support at least 3 different styles, but may wrap after this.</p>
<p>For stylistic consistency, tools should try to stick to the following conventions for note indexes:</p>

<pre>  0 - regular notes
  1 - secondary notes, lexical variable names
  2 - unusual or erroneous conditions, symbol table names
</pre> <h3>format_sv</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_sv( $sv )
</pre>
<p>Returns a string encoding the address and description of the given SV, possibly stylised in some way, subject to user customisation, or possibly made interactive if the UI allows it to be so.</p> <h3>format_value</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_value( $val, %opts )
</pre>
<p>Returns a string formatting a given plain scalar value (which should either be a string or a number) to indicate it's a value from the user program. If given a string value, this will be escaped and quoted appropriately.</p>
<p>The following named %opts may be supplied:</p>
<dl> 
<dt>key =&gt; BOOL</dt> 
<dd>If true, the value represents a hash key value. Wraps the result in braces &quot;{...}&quot; and removes redundant quote marks if the string is valid as a bareword identifier.</dd> 
<dt>index =&gt; BOOL</dt> 
<dd>If true, the value represents an array index. Wraps the result in square brackets &quot;[...]&quot; and expects the value to be an integer.</dd> 
<dt>addr =&gt; BOOL</dt> 
<dd>If true, the value represents some (non-SV) address. Prepends a &quot;0x&quot; and formats the value as a hexadecimal string.</dd> 
<dt>pv =&gt; BOOL</dt> 
<dd>If true, the value represents a string from the user code. Wraps the result in quote marks &quot;...&quot; and limits the length to a maximum of 64 characters (or as specified by the &quot;maxlen&quot; argument). No truncation if &quot;maxlen&quot; is zero.</dd>
</dl> <h3>format_symbol</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_symbol( $name, $sv )
</pre>
<p>Returns a string formatting the given symbol name to indicate that it is a symbol name. Optionally, the SV object itself can be passed too, which may save the UI having to look it up from the dumpfile in case it wishes to make the printed value interactive in some way.</p> <h3>format_bytes</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_bytes( $bytes )
</pre>
<p>Returns a string showing the given byte count in suitably scaled units. This will use base-1024 sizes in &quot;KiB&quot;, &quot;MiB&quot;, &quot;GiB&quot; or &quot;TiB&quot; if necessary.</p> <h3>format_sv_with_value</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_sv_with_value( $sv )
</pre>
<p>Similar to &quot;format_sv&quot;, but printing additional information on some kinds of SVs to avoid the user needing to use the &quot;show&quot; to identify it.</p>
<p>For &quot;SCALAR&quot; SVs it will show the value directly by using &quot;format_value&quot;, for &quot;REF&quot; SVs it will show the referrant SV, and for &quot;STASH&quot; SVs it will show the symbol name.</p> <h3>format_heading</h3>
<pre>  $str = Devel::MAT::Cmd-&gt;format_heading( $text, $level )
</pre>
<p>Returns a string applying some formatting to the given text to make it stand out as a section or table heading. $level may be used to distinguish different styles; at least 3 should be provided.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
