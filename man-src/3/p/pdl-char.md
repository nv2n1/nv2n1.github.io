---
title: "PDL::Char(3)"
name: "pdl-char"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-char/"
description: "PDL::Char – PDL subclass which allows reading and writing of fixed-length character strings as byte PDLs"
---

<p>PDL::Char -- PDL subclass which allows reading and writing of fixed-length character strings as byte PDLs</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL;
 use PDL::Char;
 my $pchar = PDL::Char-&gt;new( [['abc', 'def', 'ghi'],['jkl', 'mno', 'pqr']] );
 
 $pchar-&gt;setstr(1,0,'foo');
 
 print $pchar; # 'string' bound to "", perl stringify function
 # Prints:
 # [
 #  ['abc' 'foo' 'ghi']
 #  ['jkl' 'mno' 'pqr']
 # ]
 print $pchar-&gt;atstr(2,0);
 # Prints:
 # ghi</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of PDL allows one to manipulate PDLs of 'byte' type as if they were made of fixed length strings, not just numbers.</p>
<p>This type of behavior is useful when you want to work with character grids. The indexing is done on a string level and not a character level for the 'setstr' and 'atstr' commands.</p>
<p>This module is in particular useful for writing NetCDF files that include character data using the PDL::NetCDF module.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<p>Function to create a byte PDL from a string, list of strings, list of list of strings, etc.</p>

<pre> # create a new PDL::Char from a perl array of strings
 $strpdl = PDL::Char-&gt;new( ['abc', 'def', 'ghij'] );  
 # Convert a PDL of type 'byte' to a PDL::Char
 $strpdl1 = PDL::Char-&gt;new (sequence (byte, 4, 5)+99);
</pre>

<pre> $pdlchar3d = PDL::Char-&gt;new([['abc','def','ghi'],['jkl', 'mno', 'pqr']]);
</pre> <h3>string</h3>
<p>Function to print a character PDL (created by 'char') in a pretty format.</p>

<pre> $char = PDL::Char-&gt;new( [['abc', 'def', 'ghi'], ['jkl', 'mno', 'pqr']] );
 print $char; # 'string' bound to &quot;&quot;, perl stringify function
 # Prints:
 # [
 #  ['abc' 'def' 'ghi']
 #  ['jkl' 'mno' 'pqr']
 # ]
 # 'string' is overloaded to the &quot;&quot; operator, so:
 # print $char;
 # should have the same effect.
</pre> <h3>setstr</h3>
<p>Function to set one string value in a character PDL. The input position is the position of the string, not a character in the string. The first dimension is assumed to be the length of the string.</p>
<p>The input string will be null-padded if the string is shorter than the first dimension of the PDL. It will be truncated if it is longer.</p>

<pre> $char = PDL::Char-&gt;new( [['abc', 'def', 'ghi'], ['jkl', 'mno', 'pqr']] );
 $char-&gt;setstr(0,1, 'foobar');
 print $char; # 'string' bound to &quot;&quot;, perl stringify function
 # Prints:
 # [
 #  ['abc' 'def' 'ghi']
 #  ['foo' 'mno' 'pqr']
 # ]
 $char-&gt;setstr(2,1, 'f');
 print $char; # 'string' bound to &quot;&quot;, perl stringify function
 # Prints:
 # [
 #  ['abc' 'def' 'ghi']
 #  ['foo' 'mno' 'f']      -&gt; note that this 'f' is stored &quot;f\0\0&quot;
 # ]
</pre> <h3>atstr</h3>
<p>Function to fetch one string value from a PDL::Char type PDL, given a position within the PDL. The input position of the string, not a character in the string. The length of the input string is the implied first dimension.</p>

<pre> $char = PDL::Char-&gt;new( [['abc', 'def', 'ghi'], ['jkl', 'mno', 'pqr']] );
 print $char-&gt;atstr(0,1);
 # Prints:
 # jkl
</pre>
