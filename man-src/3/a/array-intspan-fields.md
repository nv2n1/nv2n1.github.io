---
title: "Array::IntSpan::Fields(3)"
name: "array-intspan-fields"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-intspan-fields/"
description: "Array::IntSpan::Fields – IntSpan array using integer fields as indices"
---

<p>Array::IntSpan::Fields – IntSpan array using integer fields as indices</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::IntSpan::Fields;
  my $foo = Array::IntSpan::Fields
   -&gt;new( '1.2.4',
          ['0.0.1','0.1.0','ab'],
          ['1.0.0','1.0.3','cd']);
  print "Address 0.0.15 has ".$foo-&gt;lookup("0.0.15").".\n";
  $foo-&gt;set_range('1.0.4','1.1.0','ef') ;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Array::IntSpan::Fields&quot; brings the advantages of &quot;Array::IntSpan&quot; to indices made of integer fields like an IP address and an ANSI SS7 point code.</p>
<p>The number of integer and their maximum value is defined when calling the constructor (or the &quot;set_format&quot; method). The example in the synopsis defines an indice with 3 fields where their maximum values are 1,3,15 (or 0x1,0x3,0xf).</p>
<p>This module converts the fields into integer before storing them into the Array::IntSpan module.</p> <h2>CONSTRUCTOR</h2> <h3>new (...)</h3>
<p>The first parameter defines the size of the integer of the fields, in number of bits. For an IP address, the field definition would be &quot;8,8,8,8&quot;.</p> <h2>METHODS</h2>
<p>All methods of Array::IntSpan are available.</p> <h3>set_format( field_description )</h3>
<p>Set another field description. Beware: no conversion or checking is done. When changing the format, old indices may become illegal.</p> <h3>int_to_field ( integer )</h3>
<p>Returns the field representation of the integer.</p> <h3>field_to_int ( field )</h3>
<p>Returns the integer value of the field. May craok if the fields values are too great with respect to the filed description.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont@cpan.org</p>
<p>Copyright (c) 2003 Dominique Dumont. All rights reserved.</p>
<p>This module is distributed under the Artistic 2.0 License. See https://www.perlfoundation.org/artistic-license-20.html</p>
