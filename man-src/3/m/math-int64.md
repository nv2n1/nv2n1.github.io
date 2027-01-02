---
title: "Math::Int64(3)"
name: "math-int64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-int64/"
description: "Math::Int64 – Manipulate 64 bits integers in Perl"
---

<p>Math::Int64 – Manipulate 64 bits integers in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Int64 qw(int64 uint64);
  my $i = int64(1);
  my $j = $i &lt;&lt; 40;
  print($i + $j * 1000000);
  my $k = uint64("12345678901234567890");</code></pre><h2>DESCRIPTION</h2>
<p>This module adds support for 64 bit integers, signed and unsigned, to Perl.</p> <h3>Exportable functions</h3>
<dl> 
<dt><b>int64()</b></dt> 
 
<dt>int64($value)</dt> 
<dd>Creates a new int64 value and initializes it to $value, where $value can be a Perl number or a string containing a number. <p>For instance:</p>  <pre>  $i = int64(34);
  $j = int64(&quot;-123454321234543212345&quot;);
  $k = int64(1234567698478483938988988); # wrong!!!
                                         #  the unquoted number would
                                         #  be converted first to a
                                         #  real number causing it to
                                         #  loose some precision.
    </pre> <p>Once the int64 number is created it can be manipulated as any other Perl value supporting all the standard operations (addition, negation, multiplication, postincrement, etc.).</p> </dd> 
<dt>net_to_int64($str)</dt> 
<dd>Converts an 8 bytes string containing an int64 in network order to the internal representation used by this module.</dd> 
<dt>int64_to_net($int64)</dt> 
<dd>Returns an 8 bytes string with the representation of the int64 value in network order (big endian).</dd> 
<dt>native_to_int64($str)</dt> 
 
<dt>int64_to_native($int64)</dt> 
<dd>Similar to net_to_int64 and int64_to_net, but using the native CPU order.</dd> 
<dt>le_to_int64($str)</dt> 
 
<dt>int64_to_le($int64)</dt> 
<dd>Similar to net_to_int64 and int64_to_net, but using the little endian order.</dd> 
<dt>int64_to_number($int64)</dt> 
<dd>returns the optimum representation of the int64 value using Perl internal types (IV, UV or NV). Precision may be lost. <p>For instance:</p>  <pre>  for my $l (10, 20, 30, 40, 50, 60) {
    my $i = int64(1) &lt;&lt; $l;
    my $n = int64_to_number($i);
    print &quot;int64:$i =&gt; perl:$n\n&quot;;
  }
    </pre> </dd> 
<dt>string_to_int64($str, $base)</dt> 
<dd>Converts the string to a int64 value. The conversion is done according to the given base, which must be a number between 2 and 36 inclusive or the special value 0. $base defaults to 0. <p>The string may begin with an arbitrary amount of white space followed by a single optional &quot;+&quot; or &quot;-&quot; sign. If base is zero or 16, the string may then include a &quot;0x&quot; prefix, and the number will be read in base 16; otherwise, a zero base is taken as 10 (decimal) unless the next character is '0', in which case it is taken as 8 (octal).</p> <p>Underscore characters (&quot;_&quot;) between the digits are ignored.</p> <p>No overflow checks are performed by this function unless the &quot;die_on_overflow&quot; pragma is used (see &quot;Die on overflow&quot; below).</p> <p>See also <b><a href="/docs/linux/man/3-strtoll/">strtoll</a></b>(3).</p> </dd> 
<dt>hex_to_int64($i64)</dt> 
<dd>Shortcut for string_to_int64($str, 16)</dd> 
<dt>int64_to_string($i64, $base)</dt> 
<dd>Converts the int64 value to its string representation in the given base (defaults to 10).</dd> 
<dt>int64_to_hex($i64)</dt> 
<dd>Shortcut for &quot;int64_to_string($i64, 16)&quot;.</dd> 
<dt>int64_to_BER($i64)</dt> 
<dd>Converts the int64 value to its BER representation (see &quot;pack&quot; in perlfunc for a description of the BER format). <p>In the case of signed numbers, they are transformed into unsigned numbers before encoding them in the BER format with the following rule:</p>  <pre>  $neg = ($i64 &lt; 0 ? 1 : 0);
  $u64 = (($neg ? ~$i64 : $i64) &lt;&lt; 1) | $neg;
    </pre> <p>That way, positive and negative integers are interleaved as 0, -1, 1, 2, -2, .... The format is similar to that used by Google protocol buffers to encode signed variants but with the most significant groups first (protocol buffers uses the least significant groups first variant).</p> <p>If you don't want that preprocessing for signed numbers, just use the &quot;uint64_to_BER&quot; function instead.</p> </dd> 
<dt>BER_to_int64($str)</dt> 
<dd>Decodes the int64 number in BER format from the given string. <p>There must not be any extra bytes on the string after the encoded number.</p> </dd> 
<dt>BER_length($str)</dt> 
<dd>Given a string with a BER encoded number at the beginning, this function returns the number of bytes it uses. <p>The right way to shift a BER encoded number from the beginning of some string is as follows:</p>  <pre>   $i64 = BER_to_int64(substr($str, 0, BER_length($str), ''));
    </pre> </dd> 
<dt>int64_rand</dt> 
<dd>Generates a 64 bit random number using ISAAC-64 algorithm.</dd> 
<dt>int64_srand($seed)</dt> 
 
<dt><b>int64_srand()</b></dt> 
<dd>Sets the seed for the random number generator. <p>$seed, if given, should be a 2KB long string.</p> </dd> 
<dt>uint64</dt> 
 
<dt>uint64_to_number</dt> 
 
<dt>net_to_uint64</dt> 
 
<dt>uint64_to_net</dt> 
 
<dt>native_to_uint64</dt> 
 
<dt>uint64_to_native</dt> 
 
<dt>le_to_uint64</dt> 
 
<dt>uint64_to_le</dt> 
 
<dt>string_to_uint64</dt> 
 
<dt>hex_to_uint64</dt> 
 
<dt>uint64_to_string</dt> 
 
<dt>uint64_to_hex</dt> 
<dd>These functions are similar to their int64 counterparts, but manipulate 64 bit unsigned integers.</dd> 
<dt>uint64_to_BER($u64)</dt> 
<dd>Encodes the given unsigned integer in BER format (see &quot;pack&quot; in perlfunc).</dd> 
<dt>BER_to_uint64($str)</dt> 
<dd>Decodes from the given string an unsigned number in BER format.</dd> 
<dt>uint64_rand</dt> 
<dd>Generates a 64 bit random unsigned number using ISAAC-64 algorithm.</dd>
</dl> <h3>Die on overflow</h3>
<p>The lexical pragma &quot;Math::Int64::die_on_overflow&quot; configures the module to throw an error when some operation results in integer overflow.</p>
<p>For instance:</p>

<pre>  use Math::Int64 qw(uint64);
  use Math::Int64::die_on_overflow;
  my $zero = uint64(0);
  say ($zero - 1);                 # dies as -1 falls outside
                                   # the uint64_t range
  no Math::Int64::die_on_overflow; # deactivates lexical pragma
  say ($zero - 1);                 # no error is detected here!
</pre>
<p>The pragma can also be activated as follows:</p>

<pre>  use Math::Int64 ':die_on_overflow';
</pre>
<p>Once this pragma is used, several Math::Int64 operations may become slower. Deactivating the pragma will not make them fast again.</p>
<p>On Perl 5.8.x, as lexical pragmas support is not available, the pragma &quot;die_on_overflow&quot; pragma is global and can not be deactivated.</p> <h3>Fallback to native 64bit support if available</h3>
<p>If the lexical pragma &quot;Math::Int64::native_if_available&quot; is used in your program and the version of perl in use has native support for 64bit integers, the functions imported from the module that create 64bit integers (i.e. &quot;uint64&quot;, &quot;int64&quot;, &quot;string_to_int64&quot;, &quot;native_to_int64&quot;, etc.) will return regular perl scalars.</p>
<p>For instance:</p>

<pre>  use Math::Int64 qw(int64);
  $a = int64(34); # always returns an object of the class Math::Int64
  use Math::Int64::native_if_available;
  $a = int64(34); # returns a regular scalar on perls compiled with
                  # 64bit support
</pre>
<p>This feature is not enabled by default because the semantics for perl scalars and for 64 bit integers as implemented in this module are not identical.</p>
<p>Perl is prone to coerce integers into floats while this module keeps then always as 64bit integers. Specifically, the division operation and overflows are the most problematic cases. Also, when using native integers, the signed/unsigned division blurs.</p>
<p>Besides that, in most situations it is safe to use the native fallback.</p>
<p>As happens with the &quot;die_on_overflow&quot; pragma, on Perl 5.8.x it is global.</p>
<p>The pragma can also be activated as follows:</p>

<pre>  use Math::Int64 ':native_if_available';
</pre> <h3>Transparent conversion of objects to int64/uint64</h3>
<p>When in some operation involving int64/uint64 numbers, a blessed object is passed as an operand, the module would try to coerce the object into an int64/uint64 number calling the methods &quot;as_int64&quot;/&quot;as_uint64&quot; respectively.</p>
<p>If the corresponding method is not implemented, the object will be stringified and then parsed as a base 10 number.</p> <h3>Storable integration</h3>
<p>Objects of classes Math::Int64 and Math::UInt64 implement the STORABLE_freeze and STORABLE_thaw methods for a transparent integration with Storable.</p> <h3>C API</h3>
<p>This module provides a native C API that can be used to create and read Math::Int64 int64 and uint64 SVs from your own XS modules.</p>
<p>In order to use it you need to follow these steps:</p>
<ul> <li>Import the files &quot;perl_math_int64.c&quot;, &quot;perl_math_int64.h&quot; and optionally &quot;typemaps&quot; from Math::Int64 &quot;c_api_client&quot; directory into your project directory.</li> <li>Include the file &quot;perl_math_int64.h&quot; in the C or XS source files where you want to convert 64bit integers to/from Perl SVs. <p>Note that this header file requires the types int64_t and uint64_t to be defined beforehand.</p> </li> <li>Add the file &quot;perl_math_int64.c&quot; to your compilation targets (see the sample Makefile.PL below).</li> <li>Add a call to the macro &quot;PERL_MATH_INT64_LOAD_OR_CROAK&quot; into the &quot;BOOT&quot; section of your XS file.</li>
</ul>
<p>For instance:</p>

<pre> --- Foo64.xs ---------
  #include &quot;EXTERN.h&quot;
  #include &quot;perl.h&quot;
  #include &quot;XSUB.h&quot;
  #include &quot;ppport.h&quot;
  /* #define MATH_INT64_NATIVE_IF_AVAILABLE */
  #include &quot;math_int64.h&quot;
  MODULE = Foo64                PACKAGE = Foo64
  BOOT:
      PERL_MATH_INT64_LOAD_OR_CROAK;
  int64_t
  some_int64()
  CODE:
      RETVAL = -42;
  OUTPUT:
      RETVAL
  --- Makefile.PL -----
  use ExtUtils::MakeMaker;
  WriteMakefile( NAME         =&gt; 'Foo64',
                 VERSION_FROM =&gt; 'lib/Foo64.pm',
                 OBJECT       =&gt; '$(O_FILES)' );
</pre>
<p>If the macro &quot;MATH_INT64_NATIVE_IF_AVAILABLE&quot; is defined before including &quot;perl_math_int64.h&quot; and the perl interpreter is compiled with native 64bit integer support, IVs will be used to represent 64bit integers instead of the object representation provided by Math::Int64.</p>
<p>These are the C macros available from Math::Int64 C API:</p>
<dl> 
<dt>SV *newSVi64(int64_t i64)</dt> 
<dd>Returns an SV representing the given int64_t value.</dd> 
<dt>SV *newSVu64(uint64_t 64)</dt> 
<dd>Returns an SV representing the given uint64_t value.</dd> 
<dt>int64_t SvI64(SV *sv)</dt> 
<dd>Extracts the int64_t value from the given SV.</dd> 
<dt>uint64_t SvU64(SV *sv)</dt> 
<dd>Extracts the uint64_t value from the given SV.</dd> 
<dt>int SvI64OK(SV *sv)</dt> 
<dd>Returns true is the given SV contains a valid int64_t value.</dd> 
<dt>int SvU64OK(SV *sv)</dt> 
<dd>Returns true is the given SV contains a valid uint64_t value.</dd> 
<dt>uint64_t randU64(void)</dt> 
<dd>Returns a random 64 bits unsigned integer.</dd> 
<dt>SV sv_seti64(SV *sv, uint64_t i64)</dt> 
<dd>Sets the value of the perl scalar to the given int64_t value.</dd> 
<dt>SV sv_setu64(SV *sv, uint64_t i64)</dt> 
<dd>Sets the value of the perl scalar to the given uint64_t value.</dd>
</dl>
<p>If you require any other function available through the C API don't hesitate to ask for it!</p> <h2>BUGS AND SUPPORT</h2>
<p>The Storable integration feature is experimental.</p>
<p>The C API feature is experimental.</p>
<p>This module requires int64 support from the C compiler.</p>
<p>In order to report bugs you can send me and email to the address that appears below or use the CPAN RT bug tracking system available at &lt;http://rt.cpan.org&gt;.</p>
<p>The source for the development version of the module is hosted at GitHub: &lt;https://github.com/salva/p5-Math-Int64&gt;.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p> <h2>SEE ALSO</h2>
<p>The C API usage sample module Math::Int64::C_API::Sample.</p>
<p>Other modules providing support for larger integers or numbers are Math::BigInt, Math::BigRat and Math::Big, Math::BigInt::BitVect, Math::BigInt::Pari and Math::BigInt::GMP.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2007, 2009, 2011-2015, 2024 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>Copyright © 2014-2015 by Dave Rolsky (autarch@urth.org)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
