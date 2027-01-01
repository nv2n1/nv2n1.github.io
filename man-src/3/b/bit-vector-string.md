---
title: "Bit::Vector::String(3)"
name: "bit-vector-string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bit-vector-string/"
description: "Bit::Vector::String – Generic string import/export for Bit::Vector"
---

<p>Bit::Vector::String – Generic string import/export for Bit::Vector</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bit::Vector::String;
  to_Oct
      $string = $vector-&gt;to_Oct();
  from_Oct
      $vector-&gt;from_Oct($string);
  new_Oct
      $vector = Bit::Vector-&gt;new_Oct($bits,$string);
  String_Export
      $string = $vector-&gt;String_Export($type);
  String_Import
      $type = $vector-&gt;String_Import($string);
  new_String
      $vector = Bit::Vector-&gt;new_String($bits,$string);
      ($vector,$type) = Bit::Vector-&gt;new_String($bits,$string);</code></pre><h2>DESCRIPTION</h2>
<ul> <li>&quot;$string = $vector-&gt;to_Oct();&quot; <p>Returns an octal string representing the given bit vector.</p> <p>Note that this method is not particularly efficient, since it is almost completely realized in Perl, and moreover internally operates on a Perl list of individual octal digits which it concatenates into the final string using &quot;&quot;join('', ...)&quot;&quot;.</p> <p>A benchmark reveals that this method is about 40 times slower than the method &quot;to_Bin()&quot; (which is realized in C):</p>  <pre> Benchmark: timing 10000 iterations of to_Bin, to_Hex, to_Oct...
     to_Bin:  1 wallclock secs ( 1.09 usr +  0.00 sys =  1.09 CPU)
     to_Hex:  1 wallclock secs ( 0.53 usr +  0.00 sys =  0.53 CPU)
     to_Oct: 40 wallclock secs (40.16 usr +  0.05 sys = 40.21 CPU)
    </pre> <p>Note that since an octal digit is always worth three bits, the length of the resulting string is always a multiple of three bits, regardless of the true length (in bits) of the given bit vector.</p> <p>Also note that the <b>LEAST</b> significant octal digit is located at the <b>RIGHT</b> end of the resulting string, and the <b>MOST</b> significant digit at the <b>LEFT</b> end.</p> <p>Finally, note that this method does <b>NOT</b> prepend any uniquely identifying format prefix (such as &quot;0o&quot;) to the resulting string (which means that the result of this method only contains valid octal digits, i.e., [0-7]).</p> <p>However, this can of course most easily be done as needed, as follows:</p>  <pre>  $string = '0o' . $vector-&gt;to_Oct();
    </pre> </li> <li>&quot;$vector-&gt;from_Oct($string);&quot; <p>Allows one to read in the contents of a bit vector from an octal string, such as returned by the method &quot;to_Oct()&quot; (see above).</p> <p>Note that this method is not particularly efficient, since it is almost completely realized in Perl, and moreover chops the input string into individual characters using &quot;&quot;split(//, $string)&quot;&quot;.</p> <p>Remember also that the least significant bits are always to the right of an octal string, and the most significant bits to the left. Therefore, the string is actually reversed internally before storing it in the given bit vector using the method &quot;Chunk_List_Store()&quot;, which expects the least significant chunks of data at the beginning of a list.</p> <p>A benchmark reveals that this method is about 40 times slower than the method &quot;from_Bin()&quot; (which is realized in C):</p>  <pre> Benchmark: timing 10000 iterations of from_Bin, from_Hex, from_Oct...
   from_Bin:  1 wallclock secs ( 1.13 usr +  0.00 sys =  1.13 CPU)
   from_Hex:  1 wallclock secs ( 0.80 usr +  0.00 sys =  0.80 CPU)
   from_Oct: 46 wallclock secs (44.95 usr +  0.00 sys = 44.95 CPU)
    </pre> <p>If the given string contains any character which is not an octal digit (i.e., [0-7]), a fatal syntax error ensues (&quot;unknown string type&quot;).</p> <p>Note especially that this method does <b>NOT</b> accept any uniquely identifying format prefix (such as &quot;0o&quot;) in the given string; the presence of such a prefix will also lead to the fatal &quot;unknown string type&quot; error.</p> <p>If the given string contains less octal digits than are needed to completely fill the given bit vector, the remaining (most significant) bits all remain cleared (i.e., set to zero).</p> <p>This also means that, even if the given string does not contain enough digits to completely fill the given bit vector, the previous contents of the bit vector are erased completely.</p> <p>If the given string is longer than it needs to fill the given bit vector, the superfluous characters are simply ignored.</p> <p>This behaviour is intentional so that you may read in the string representing one bit vector into another bit vector of different size, i.e., as much of it as will fit.</p> </li> <li>&quot;$vector = Bit::Vector-&gt;new_Oct($bits,$string);&quot; <p>This method is an alternative constructor which allows you to create a new bit vector object (with &quot;$bits&quot; bits) and to initialize it all in one go.</p> <p>The method internally first calls the bit vector constructor method &quot;new()&quot; and then stores the given string in the newly created bit vector using the same approach as the method &quot;from_Oct()&quot; (described above).</p> <p>Note that this approach is not particularly efficient, since it is almost completely realized in Perl, and moreover chops the input string into individual characters using &quot;&quot;split(//, $string)&quot;&quot;.</p> <p>An exception will be raised if the necessary memory cannot be allocated (see the description of the method &quot;new()&quot; in <b>Bit::Vector</b>(3) for possible causes) or if the given string cannot be converted successfully (see the description of the method &quot;from_Oct()&quot; above for details).</p> <p>Note especially that this method does <b>NOT</b> accept any uniquely identifying format prefix (such as &quot;0o&quot;) in the given string and that such a prefix will lead to a fatal &quot;unknown string type&quot; error.</p> <p>In case of an error, the memory occupied by the new bit vector is released again before the exception is actually thrown.</p> <p>If the number of bits &quot;$bits&quot; given has the value &quot;&quot;undef&quot;&quot;, the method will automatically allocate a bit vector with a size (i.e., number of bits) of three times the length of the given string (since every octal digit is worth three bits).</p> <p>Note that this behaviour is different from that of the methods &quot;new_Hex()&quot;, &quot;new_Bin()&quot;, &quot;new_Dec()&quot; and &quot;new_Enum()&quot; (which are realized in C, internally); these methods will silently assume a value of 0 bits if &quot;&quot;undef&quot;&quot; is given (and may warn about the &quot;Use of uninitialized value&quot; if warnings are enabled).</p> </li> <li>&quot;$string = $vector-&gt;String_Export($type);&quot; <p>Returns a string representing the given bit vector in the format specified by &quot;$type&quot;:</p>  <pre>  1 | b | bin      =&gt;  binary        (using &quot;to_Bin()&quot;)
  2 | o | oct      =&gt;  octal         (using &quot;to_Oct()&quot;)
  3 | d | dec      =&gt;  decimal       (using &quot;to_Dec()&quot;)
  4 | h | hex | x  =&gt;  hexadecimal   (using &quot;to_Hex()&quot;)
  5 | e | enum     =&gt;  enumeration   (using &quot;to_Enum()&quot;)
  6 | p | pack     =&gt;  packed binary (using &quot;Block_Read()&quot;)
    </pre> <p>The case (lower/upper/mixed case) of &quot;$type&quot; is ignored.</p> <p>If &quot;$type&quot; is omitted or &quot;&quot;undef&quot;&quot; or false (&quot;0&quot; or the empty string), a hexadecimal string is returned as the default format.</p> <p>If &quot;$type&quot; does not have any of the values described above, a fatal &quot;unknown string type&quot; will occur.</p> <p>Beware that in order to guarantee that the strings can be correctly parsed and read in by the methods &quot;String_Import()&quot; and &quot;new_String()&quot; (described below), the method &quot;String_Export()&quot; provides uniquely identifying prefixes (and, in one case, a suffix) as follows:</p>  <pre>  1 | b | bin      =&gt;  '0b' . $vector-&gt;to_Bin();
  2 | o | oct      =&gt;  '0o' . $vector-&gt;to_Oct();
  3 | d | dec      =&gt;         $vector-&gt;to_Dec(); # prefix is [+-]
  4 | h | hex | x  =&gt;  '0x' . $vector-&gt;to_Hex();
  5 | e | enum     =&gt;  '{'  . $vector-&gt;to_Enum() . '}';
  6 | p | pack     =&gt;  ':'  . $vector-&gt;Size() .
                       ':'  . $vector-&gt;Block_Read();
    </pre> <p>This is necessary because certain strings can be valid representations in more than one format.</p> <p>All strings in binary format, i.e., which only contain &quot;0&quot; and &quot;1&quot;, are also valid number representations (of a different value, of course) in octal, decimal and hexadecimal.</p> <p>Likewise, a string in octal format is also valid in decimal and hexadecimal, and a string in decimal format is also valid in hexadecimal.</p> <p>Moreover, if the enumeration of set bits (as returned by &quot;to_Enum()&quot;) only contains one element, this element could be mistaken for a representation of the entire bit vector (instead of just one bit) in decimal.</p> <p>Beware also that the string returned by format &quot;6&quot; (&quot;packed binary&quot;) will in general <b>NOT BE PRINTABLE</b>, because it will usually consist of many unprintable characters!</p> </li> <li>&quot;$type = $vector-&gt;String_Import($string);&quot; <p>Allows one to read in the contents of a bit vector from a string which has previously been produced by &quot;String_Export()&quot;, &quot;to_Bin()&quot;, &quot;to_Oct()&quot;, &quot;to_Dec()&quot;, &quot;to_Hex()&quot;, &quot;to_Enum()&quot;, &quot;Block_Read()&quot; or manually or by another program.</p> <p>Beware however that the string must have the correct format; otherwise a fatal &quot;unknown string type&quot; error will occur.</p> <p>The correct format is the one returned by &quot;String_Export()&quot; (see immediately above).</p> <p>The method will also try to automatically recognize formats without identifying prefix such as returned by the methods &quot;to_Bin()&quot;, &quot;to_Oct()&quot;, &quot;to_Dec()&quot;, &quot;to_Hex()&quot; and &quot;to_Enum()&quot;.</p> <p>However, as explained above for the method &quot;String_Export()&quot;, due to the fact that a string may be a valid representation in more than one format, this may lead to unwanted results.</p> <p>The method will try to match the format of the given string in the following order:</p> <p>If the string consists only of [01], it will be considered to be in binary format (although it could be in octal, decimal or hexadecimal format or even be an enumeration with only one element as well).</p> <p>If the string consists only of [0-7], it will be considered to be in octal format (although it could be in decimal or hexadecimal format or even be an enumeration with only one element as well).</p> <p>If the string consists only of [0-9], it will be considered to be in decimal format (although it could be in hexadecimal format or even be an enumeration with only one element as well).</p> <p>If the string consists only of [0-9A-Fa-f], it will be considered to be in hexadecimal format.</p> <p>If the string only contains numbers in decimal format, separated by commas (&quot;,&quot;) or dashes (&quot;-&quot;), it is considered to be an enumeration (a single decimal number also qualifies).</p> <p>And if the string starts with &quot;:[0-9]:&quot;, the remainder of the string is read in with &quot;Block_Store()&quot;.</p> <p>To avoid misinterpretations, it is therefore recommendable to always either use the method &quot;String_Export()&quot; or to provide some uniquely identifying prefix (and suffix, in one case) yourself:</p>  <pre>  binary         =&gt;  '0b' . $string;
  octal          =&gt;  '0o' . $string;
  decimal        =&gt;  '+'  . $string; # in case &quot;$string&quot;
                 =&gt;  '-'  . $string; # has no sign yet
  hexadecimal    =&gt;  '0x' . $string;
                 =&gt;  '0h' . $string;
  enumeration    =&gt;  '{'  . $string . '}';
                 =&gt;  '['  . $string . ']';
                 =&gt;  '&lt;'  . $string . '&gt;';
                 =&gt;  '('  . $string . ')';
  packed binary  =&gt;  ':'  . $vector-&gt;Size() .
                     ':'  . $vector-&gt;Block_Read();
    </pre> <p>Note that case (lower/upper/mixed case) is not important and will be ignored by this method.</p> <p>Internally, the method uses the methods &quot;from_Bin()&quot;, &quot;from_Oct()&quot;, &quot;from_Dec()&quot;, &quot;from_Hex()&quot;, &quot;from_Enum()&quot; and &quot;Block_Store()&quot; for actually importing the contents of the string into the given bit vector. See their descriptions here in this document and in <b>Bit::Vector</b>(3) for any further conditions that must be met and corresponding possible fatal error messages.</p> <p>The method returns the number of the format that has been recognized:</p>  <pre>                1    =&gt;    binary
                2    =&gt;    octal
                3    =&gt;    decimal
                4    =&gt;    hexadecimal
                5    =&gt;    enumeration
                6    =&gt;    packed binary
    </pre> </li> <li>&quot;$vector = Bit::Vector-&gt;new_String($bits,$string);&quot; <p>&quot;($vector,$type) = Bit::Vector-&gt;new_String($bits,$string);&quot;</p> <p>This method is an alternative constructor which allows you to create a new bit vector object (with &quot;$bits&quot; bits) and to initialize it all in one go.</p> <p>The method internally first calls the bit vector constructor method &quot;new()&quot; and then stores the given string in the newly created bit vector using the same approach as the method &quot;String_Import()&quot; (described immediately above).</p> <p>An exception will be raised if the necessary memory cannot be allocated (see the description of the method &quot;new()&quot; in <b>Bit::Vector</b>(3) for possible causes) or if the given string cannot be converted successfully (see the description of the method &quot;String_Import()&quot; above for details).</p> <p>In case of an error, the memory occupied by the new bit vector is released again before the exception is actually thrown.</p> <p>If the number of bits &quot;$bits&quot; given has the value &quot;&quot;undef&quot;&quot;, the method will automatically determine this value for you and allocate a bit vector of the calculated size.</p> <p>Note that this behaviour is different from that of the methods &quot;new_Hex()&quot;, &quot;new_Bin()&quot;, &quot;new_Dec()&quot; and &quot;new_Enum()&quot; (which are realized in C, internally); these methods will silently assume a value of 0 bits if &quot;&quot;undef&quot;&quot; is given (and may warn about the &quot;Use of uninitialized value&quot; if warnings are enabled).</p> <p>The necessary number of bits is calculated as follows:</p>  <pre>  binary         =&gt;       length($string);
  octal          =&gt;   3 * length($string);
  decimal        =&gt;  int( length($string) * log(10) / log(2) + 1 );
  hexadecimal    =&gt;   4 * length($string);
  enumeration    =&gt;  maximum of values found in $string + 1
  packed binary  =&gt;  $string =~ /^:(\d+):/;
    </pre> <p>If called in scalar context, the method returns the newly created bit vector object.</p> <p>If called in list context, the method additionally returns the number of the format which has been recognized, as explained above for the method &quot;String_Import()&quot;.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p><b>Bit::Vector</b>(3), <b>Bit::Vector::Overload</b>(3).</p> <h2>VERSION</h2>
<p>This man page documents &quot;Bit::Vector::String&quot; version 7.4.</p> <h2>AUTHOR</h2>
<pre>  Steffen Beyer
  mailto:STBEY@cpan.org
  http://www.engelschall.com/u/sb/download/
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2013 by Steffen Beyer. All rights reserved.</p> <h2>LICENSE</h2>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e., under the terms of the &quot;Artistic License&quot; or the &quot;GNU General Public License&quot;.</p>
<p>The C library at the core of this Perl module can additionally be redistributed and/or modified under the terms of the &quot;GNU Library General Public License&quot;.</p>
<p>Please refer to the files &quot;Artistic.txt&quot;, &quot;GNU_GPL.txt&quot; and &quot;GNU_LGPL.txt&quot; in this distribution for details!</p> <h2>DISCLAIMER</h2>
<p>This package is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>See the &quot;GNU General Public License&quot; for more details.</p>
