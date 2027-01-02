---
title: "Data::Types(3)"
name: "data-types"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-types/"
description: "Data::Types – Validate and convert data types."
---

<p>Data::Types – Validate and convert data types.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Types qw(:all);
  my $whole = 4.5;
  $whole = to_whole($whole) unless is_whole($whole);
  my $int = 1.2;
  $int = to_int($int) unless is_int($int);
  my $decimal = '1.2foo';
  $decimal = to_decimal($decimal) unless is_decimal($decimal);
  my $real = '1.2foo';
  $real = to_real($real) unless is_real($real);
  my $float = '1.2foo';
  $float = to_float($float) unless is_float($float);
  my $string = [];
  $string = to_string($string) unless is_string($string);</code></pre><h2>DESCRIPTION</h2>
<p>This module exports a number of functions that are useful for validating and converting data types. It is intended for use in applications where data types are more important than they typically are in Perl -- e.g., database applications.</p> <h2>EXPORT</h2>
<p>No functions are exported by default, though each function may be exported explicitly (see &quot;FUNCTIONS&quot; below, for a list of functions available for export). The following export tags are supported:</p>
<dl> 
<dt>:whole</dt> 
<dd>Exports <b>is_whole()</b> and <b>to_whole()</b>.</dd> 
<dt>:count</dt> 
<dd>Exports <b>is_count()</b> and <b>to_count()</b>.</dd> 
<dt>:int</dt> 
<dd>Exports <b>is_int()</b> and <b>to_int()</b>.</dd> 
<dt>:decimal</dt> 
<dd>Exports <b>is_decimal()</b> and <b>to_decimal()</b>.</dd> 
<dt>:real</dt> 
<dd>Exports <b>is_real()</b> and <b>to_real()</b>.</dd> 
<dt>:float</dt> 
<dd>Exports <b>is_float()</b> and <b>to_float()</b>.</dd> 
<dt>:string</dt> 
<dd>Exports <b>is_string()</b> and <b>to_string()</b>.</dd> 
<dt>:is</dt> 
<dd>Exports all validation functions: <b>is_whole()</b>, <b>is_int()</b>, <b>is_real()</b>, <b>is_decimal()</b>, <b>is_float()</b>, and <b>is_string()</b>.</dd> 
<dt>:to</dt> 
<dd>Exports all conversion functions: <b>to_whole()</b>, <b>to_int()</b>, <b>to_real()</b>, <b>to_decimal()</b>, <b>to_float()</b>, and <b>to_string()</b>.</dd> 
<dt>:all</dt> 
<dd>Exports all functions.</dd>
</dl> <h2>FUNCTIONS</h2> <h3>is_whole</h3>
<pre>  my $bool = is_whole($val);
</pre>
<p>Returns true if $val is a whole number (including 0), and false if it is not. The regular expression used to test the wholeness of $val is &quot;/^\d+$/&quot;.</p>

<pre>  my $bool = is_whole(1); # Returns true.
  $bool = is_whole(-1);   # Returns false.
  $bool = is_whole(0);    # Returns true.
</pre> <h3>to_whole</h3>
<pre>  my $whole = to_whole($val);
</pre>
<p>Converts $val to a whole number and returns it. Numbers will be rounded to the nearest whole. If $val is a mixture of numbers and letters, <b>to_whole()</b> will extract the first decimal number it finds and convert that number to a whole number.</p>

<pre>  my $whole = to_whole(10);     # Returns 10.
  $whole = to_whole(0);         # Returns 0.
  $whole = to_whole(.22);       # Returns 0.
  $whole = to_whole(-2);        # Returns undef.
  $whole = to_whole('foo3.56'); # Returns 4.
  $whole = to_whole('foo');     # Returns undef.
</pre> <h3>is_count</h3>
<pre>  my $bool = is_count($val);
</pre>
<p>Returns true if $val is a counting number (1, 2, 3, ...), and false if it is not. The regular expression used to test whether $val is a counting number is &quot;/^\d+$/&quot;.</p>

<pre>  my $bool = is_count(1); # Returns true.
  $bool = is_count(-1);   # Returns false.
  $bool = is_count(0);    # Returns false.
</pre> <h3>to_count</h3>
<pre>  my $count = to_count($val);
</pre>
<p>Converts $val to a counting number and returns it. Numbers will be rounded to the nearest counting number. Note that since 0 (zero) is not considered a counting number by this module, it will not be returned. If $val is a mixture of numbers and letters, <b>to_count()</b> will extract the first decimal number it finds and convert that number to a counting number.</p>

<pre>  my $count = to_count(10);     # Returns 10.
  $count = to_count(0);         # Returns undef.
  $count = to_count(.22);       # Returns undef (rounded down to 0).
  $count = to_count(-2);        # Returns undef.
  $count = to_count('foo3.56'); # Returns 4.
  $count = to_count('foo');     # Returns undef.
</pre> <h3>is_int</h3>
<pre>  my $bool = is_int($val);
</pre>
<p>Returns true if $val is an integer, and false if it is not. Numbers may be preceded by a plus or minus sign. The regular expression used to test for an integer in $val is &quot;/^[+-]?\d+$/&quot;.</p>

<pre>  my $bool = is_int(0); # Returns true.
  $bool = is_int(22);   # Returns true.
  $bool = is_int(-22);  # Returns true.
  $bool = is_int(3.2);  # Returns false.
</pre> <h3>to_int</h3>
<pre>  my $int = to_int($val);
</pre>
<p>Converts $val to an integer. If $val is a decimal number, it will be rounded to the nearest integer. If $val is a mixture of numbers and letters, <b>to_int()</b> will extract the first decimal number it finds and convert that number to an integer.</p>

<pre>  my $int = to_int(10.5);  # Returns 10.
  $int = to_int(10.51);    # Returns 11.
  $int = to_int(-0.22);    # Returns 0.
  $int = to_int(-6.51);    # Returns 7.
  $int = to_int('foo');    # Returns undef.
</pre> <h3>is_decimal</h3>
<pre>  my $bool = is_decimal($val);
</pre>
<p>Returns true if $val is a decimal number, and false if it is not. Numbers may be preceded by a plus or minus sign. The regular expression used to test $val is &quot;/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/&quot;.</p>

<pre>  my $bool = is_decimal(10)    # Returns true.
  $bool = is_decimal(10.8)     # Returns true.
  $bool = is_decimal(-33.48)   # Returns true.
  $bool = is_decimal(1.23e99)  # Returns false.
</pre> <h3>to_decimal</h3>
<pre>  my $dec = to_decimal($val);
  $dec = to_decimal($val, $precision);
</pre>
<p>Converts $val to a decimal number. The optional second argument sets the precision of the number. The default precision is 5. If $val is a mixture of numbers and letters, <b>to_decimal()</b> will extract the first decimal number it finds.</p>

<pre>  my $dec = to_decimal(0);         # Returns 0.00000.
  $dec = to_decimal(10.5);         # Returns 10.5.
  $dec = to_decimal(10.500009);    # Returns 10.50001.
  $dec = to_decimal(10.500009, 7); # Returns 10.5000090.
  $dec = to_decimal('foo10.3')     # Returns 10.30000.
  $dec = to_decimal('foo-4.9')     # Returns -4.90000.
  $dec = to_decimal('foo')         # Returns undef.
</pre> <h3>is_real</h3>
<pre>  my $bool = is_real($val);
</pre>
<p>Returns true if $val is a real number, and false if it is not.</p>
<p><b>Note:</b> This function is currently equivalent to <b>is_decimal()</b>, since this module cannot identify non-decimal real numbers (e.g., irrational numbers). This implementation may change in the future.</p> <h3>to_real</h3>
<pre>  my $real = to_real($val);
  $real = to_real($val, $precision);
</pre>
<p>Converts $val to a real number.</p>
<p><b>Note:</b> Currently, this function is the equivalent of <b>to_decimal()</b>, since this module cannot identify non-decimal real numbers (e.g., irrational numbers). This implementation may change in the future.</p> <h3>is_float</h3>
<pre>  my $bool = is_float($val);
</pre>
<p>Returns true if $val is a float, and false if it is not. The regular expression used to test $val is &quot;/^([+-]?)(?=[0-9]|\.[0-9])[0-9]*(\.[0-9]*)?([Ee]([+-]?[0-9]+))?$/&quot;.</p>

<pre>  my $bool = is_float(30);   # Returns true.
  $bool = is_float(1.23e99); # Returns true.
  $bool = is_float('foo');   # Returns false.
</pre> <h3>to_float</h3>
<pre>  my $dec = to_float($val);
  $dec = to_float($val, $precision);
</pre>
<p>Converts $val to a float. The optional second argument sets the precision of the number. The default precision is 5. If $val is a mixture of numbers and letters, <b>to_float()</b> will extract the first float it finds.</p>

<pre>  my $float = to_float(1.23);          # Returns 1.23000.
  $float = to_float(1.23e99);          # Returns 1.23000e+99.
  $float = to_float(1.23e99, 1);       # Returns 1.2e+99.
  $float = to_float('foo-1.23');       # Returns -1.23000.
  $float = to_float('ick_1.23e99foo'); # Returns 1.23000e+99.
</pre> <h3>is_string</h3>
<pre>  my $bool = is_string($val);
</pre>
<p>Returns true if $val is a string, and false if it is not. All defined non-references are considered strings.</p>

<pre>  my $bool = is_string('foo'); # Returns true.
  $bool = is_string(20001);    # Returns true.
  $bool = is_string([]);       # Returns false.
  $bool = is_string(undef);    # Returns false.
</pre> <h3>to_string</h3>
<pre>  my $string = to_string($val);
  $string = to_string($val, $length);
</pre>
<p>Converts $val into a string. If $val is a reference, the string value of the reference will be returned. Such a value may be a memory address, or some other value, if the stringification operator has been overridden for the object stored in $val. If the optional second argument $length is passed, <b>to_string()</b> will truncate the string to that length. If $length is 0 (zero), it will not limit the length of the return string. If $val is undefined, <b>to_string()</b> will return undef.</p>

<pre>  my $string = to_string('foo');   # Returns 'foo'.
  $string = to_string([]);         # Returns 'ARRAY(0x101bec14)'.
  $string = to_string(undef);      # Returns undef.
  $string = to_string('hello', 4); # Returns 'hell'.
</pre> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/manwar/data-types/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/manwar/data-types/issues/&gt; or by sending mail to bug-Data-Types@rt.cpan.org &lt;mailto:bug-Data-Types@rt.cpan.org&gt;.</p>
<p>Patches against Class::Meta are welcome. Please send bug reports to &lt;bug-data-types@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p>
<p>Currently maintained by Mohammad S Anwar &quot;&lt;mohammad.anwar @ yahoo.com&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>perlfaq4 lists the most of the regular expressions used to identify the different numeric types used in this module.</p>
<p>String::Checker also does some data type validation.</p>
<p>String::Scanf reimplements the C sscanf() function in perl, and also does data type validation and conversion.</p>
<p>Regexp::Common contains many useful common regular expressions (surprise!), including some that can be used to identify data types.</p>
<p>Arthur Bergman's types pragma, offers compile-time data types for Perl 5.8.0. The data types include int, float, and string. I highly recommend using this pragma for fast, static data types.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
