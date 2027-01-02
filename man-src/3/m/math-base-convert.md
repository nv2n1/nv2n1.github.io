---
title: "Math::Base::Convert(3)"
name: "math-base-convert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-base-convert/"
description: "Math::Base::Convert – very fast base to base conversion"
---

<p>Math::Base::Convert – very fast base to base conversion</p> <h2>SYNOPSIS</h2>
<h3>As a function</h3><pre><code>  use Math::Base::Convert qw( :all )
  use Math::Base::Convert qw( 
        cnv
        cnvabs
        cnvpre
        basemap
                        # comments
        bin             base 2 0,1
        dna             base 4 lower case dna
        DNA             base 4 upper case DNA
        oct             base 8 octal
        dec             base 10 decimal
        hex             base 16 lower case hex
        HEX             base 16 upper case HEX
        b62             base 62
        b64             base 64 month:C:12 day:V:31
        m64             base 64 0-63 from MIME::Base64
        iru             base 64 P10 protocol - IRCu daemon
        url             base 64 url with no %2B %2F expansion of + - /
        rex             base 64 regular expression variant
        id0             base 64 IDentifier style 0
        id1             base 64 IDentifier style 1
        xnt             base 64 XML Name Tokens (Nmtoken)
        xid             base 64 XML identifiers (Name)
        b85             base 85 RFC 1924 for IPv6 addresses
        ascii           base 95 7 bit printible 0x20 - 0x7F
  );
  my $converted = cnv($number,optionalFROM,optionalTO);
  my $basemap = basmap(base);</code></pre><h3>As a method:</h3><pre><code>  use Math::Base::Convert;
  use Math::Base::Convert qw(:base);
  my $bc = new Math::Base::Convert(optionalFROM,optionalTO);
  my $converted = $bc-&gt;cnv($number);
  my $basemap = $bc-&gt;basemap(base);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fast functions and methods to convert between arbitrary number bases from 2 (binary) thru 65535.</p>
<p>This module is pure Perl, has no external dependencies, and is backward compatible with old versions of Perl 5.</p> <h2>PREFERRED USE</h2>
<p>Setting up the conversion parameters, context and error checking consume a significant portion of the execution time of a <b>single</b> base conversion. These operations are performed each time <b>cnv</b> is called as a function.</p>
<p>Using method calls eliminates a large portion of this overhead and will improve performance for repetitive conversions. See the benchmarks sub-directory in this distribution.</p> <h2>BUILT IN NUMBER SETS</h2>
<p>Number set variants courtesy of the authors of Math::Base:Cnv and Math::BaseConvert.</p>
<p>The functions below return a reference to an array</p>

<pre>  $arrayref     = function;
  bin =&gt; ['0', '1']                               # binary
  dna =&gt; ['a','t','c','g']                        # lc dna
  DNA =&gt; ['A','T','C','G'],     {default}         # uc DNA
  oct =&gt; ['0'..'7']                               # octal
  dec =&gt; ['0'..'9']                               # decimal
  hex =&gt; ['0'..'9', 'a'..'f']                     # lc hex
  HEX =&gt; ['0'..'9', 'A'..'F']   {default}         # uc HEX
  b62 =&gt; ['0'..'9', 'a'..'z', 'A'..'Z']           # base 62
  b64 =&gt; ['0'..'9', 'A'..'Z', 'a'..'z', '.', '_'] # m:C:12 d:V:31
  m64 =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '+', '/'] # MIMI::Base64
  iru =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '[', ']'] # P10 - IRCu
  url =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '*', '-'] # url no %2B %2F
  rex =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '!', '-'] # regex variant
  id0 =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '_', '-'] # ID 0
  id1 =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '.', '_'] # ID 1
  xnt =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '.', '-'] # XML (Nmtoken)
  xid =&gt; ['A'..'Z', 'a'..'z', '0'..'9', '_', ':'] # XML (Name)
  b85 =&gt; ['0'..'9', 'A'..'Z', 'a'..'z', '!', '#', # RFC 1924
          '$', '%', '&amp;', '(', ')', '*', '+', '-', 
          ';', '&lt;', '=', '&gt;', '?', '@', '^', '_', 
          '', '{', '|', '}', '~']
  An arbitrary base 95 composed of printable 7 bit ascii
  from 0x20 (space) through 0x7F (tilde ~)
  ascii =&gt; [
        ' ','!','&quot;','#','$','%','&amp;',&quot;'&quot;,'(',')',
        '*','+',',','-','.','/',
        '0','1','2','3','4','5','6','7','8','9',
        ':',';','&lt;','=','&gt;','?','@',
        'A','B','C','D','E','F','G','H','I','J','K','L','M',
        'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
        '[','\',']','^','_','`',
        'a','b','c','d','e','f','g','h','i','j','k','l','m',
        'n','o','p','q','r','s','t','u','v','w','x','y','z',
        '{','|','}','~']
  NOTE: Clean text with =~ s/\s+/ /; before applying to ascii
</pre> <h2>USAGE</h2>
<ul> <li>$converted = cnv($number,[from],[to]) <p>SCALAR context: array context covered later in this document.</p> <p>To preserve similarity to other similar base conversion modules, <b>cnv</b> returns the converted number string with SIGN if both the input and output base strings are in known signed set of bases in this module.</p> <p>In the case of binary, octal, hex, all leading base designator strings such as '0b','0', '0x' are automatically stripped from the input. Base designator strings are NOT applied to the output.</p> <p>The context of base FROM and TO is optional and flexible.</p> <p>Unconditional conversion from decimal to HEX [upper case]</p>  <pre>        $converted = cnv($number);
    </pre> <p>Example conversion from octal to default HEX [upper case] with different context for the 'octal' designator.</p>  <pre>  base as a number
        $converted = cnv($number,8);
  base as a function    (imported)
        $converted = cnv($number,oct);
  base as text
        $converted = convbase($number,'oct');
    </pre> <p>Conversion to/from arbitrary bases i.e.</p>  <pre>  $converted = cnv($number); # dec -&gt; hex (default)
  $converted = cnv($number,oct);        # oct to HEX
  $converted = cnv($number,10,HEX);     # dec to uc HEX
  $converted = cnv($number,10,hex);     # dec to lc hex
  $converted = cnv($number,dec,hex);#    same
        pointer notation
  $converted = cnv($number, oct =&gt; dec);
  $converted = cnv($number,10 =&gt; 23); # dec to base23
  $converted = cnv($number,23 =&gt; 5);  # b23 to base5
  etc...
    </pre> </li> <li>$bc = new Math::Base::Convert([from],[to]); <p>This method has the same usage and syntax for FROM and TO as <b>cnv</b> above.</p> <p>Setup for unconditional conversion from HEX to decimal</p>  <pre>        $bc = new Math::Base::Convert();
    </pre> <p>Example conversion from octal to decimal</p>  <pre>  base number
        $bc = new Math::Base::Convert(8);
  base function (imported)
        $bc = new Math::Base::Convert(oct);
  base text
        $bc = new Math::Base::Convert('oct')
    </pre> <p>The number conversion for any of the above:</p> <p>NOTE: iterative conversions using a method pointer are ALWAYS faster than calling <b>cnv</b> as a function.</p>  <pre>        $converted = $bc-&gt;cnv($number);
    </pre> </li> <li>$converted = cnvpre($number,[from],[to]) <p>Same as <b>cnv</b> except that base descriptor PREfixes are applied to <b>binary</b>, <b>octal</b>, and <b>hexadecimal</b> output strings.</p> </li> <li>$converted = cnvabs($number,[from],[to]) <p>Same as <b>cnv</b> except that the ABSolute value of the number string is returned without SIGN is returned. i.e. just the raw string.</p> </li> <li>($sign,$prefix,$string) = cnv($number,[$from,[$to]])</li> <li>($sign,$prefix,$string) = cnv($number,[$from,[$to]])</li> <li>($sign,$prefix,$string) = cnv($number,[$from,[$to]]) <p>ARRAY context:</p> <p>All three functions return the same items in array context.</p>  <pre>  sign          the sign of the input number string
  prefix        the prefix which would be applied to output
  string        the raw output string
    </pre> </li> <li>$basemap = basemap(base);</li> <li>$basemap = $bc-&gt;basemap(base); <p>This function / method returns a pointer to a hash that maps the keys of a base to its numeric value for base conversion. It accepts <b>base</b> in any of the forms described for <b>cnv</b>.</p> <p>The return basemap includes upper and lower case variants of the the number base in cases such as <b>hex</b> where upper and lower case a..f, A..F map to the same numeric value for base conversion.</p>  <pre>  i.e. $hex_ptr = {
        0  =&gt; 0,
        1  =&gt; 1,
        2  =&gt; 2,
        3  =&gt; 3,
        4  =&gt; 4,
        5  =&gt; 5,
        6  =&gt; 6,
        7  =&gt; 7,
        8  =&gt; 8,
        9  =&gt; 9,
        A  =&gt; 10,
        B  =&gt; 11,
        C  =&gt; 12,
        D  =&gt; 13,
        E  =&gt; 14,
        F  =&gt; 15,
        a  =&gt; 10,
        b  =&gt; 11,
        c  =&gt; 12,
        d  =&gt; 13,
        e  =&gt; 14,
        f  =&gt; 15
  };
    </pre> </li>
</ul> <h2>BENCHMARKS</h2>
<p>Math::Base::Convert includes 2 development and one real world benchmark sequences included in the test suite. Benchmark results for a 500mhz system can be found in the 'benchmarks' source directory.</p>

<pre>  make test BENCHMARK=1
</pre>
<p>Provides comparison data for bi-directional conversion of an ascending series of number strings in all base powers. The test sequence contains number strings that go from a a single 32 bit register to several. Tested bases are: (note: b32, b128, b256 not useful and are for testing only)</p>

<pre>    base 2    4    8    16   32   64   85   128   256
        bin, dna, oct, hex, b32, b64, b85, b128, b256
</pre>
<p>Conversions are performed FROM all bases TO decimal and are repeated in the opposing direction FROM decimal TO all bases.</p>
<p>Benchmark 1 results indicate the Math::Base::Convert typically runs significantly faster ( 10x to 100x) than Math::BigInt based implementations used in similar modules.</p>

<pre>  make test BENCHMARK=2
</pre>
<p>Provides comparison data for the frontend and backend converters in Math::Base::Convert's CalcPP and Shortcuts packages, and Math::Bigint conversions if it is present on the system under test.</p>

<pre>  make test BENCHMARK=3
</pre>
<p>Checks the relative timing of short and long number string conversions. FROM a base number to n*32 bit register and TO a base number from an n*32 bit register set.</p>
<p>i.e. strings that convert to and from 1, 2, 3... etc.. 32 bit registers</p> <h2>DEPENDENCIES</h2>
<pre>        none
        Math::BigInt is conditionally used in
        the test suite but is not a requirement
</pre> <h2>EXPORT_OK</h2>
<p>Conditional EXPORT functions</p>

<pre>        cnv
        cnvabs
        cnvpre
        basemap
        bin
        oct
        dec
        heX
        HEX
        b62
        b64
        m64
        iru
        url
        rex
        id0
        id1
        xnt
        xid
        b85
        ascii
</pre> <h2>EXPORT_TAGS</h2>
<p>Conditional EXPORT function groups</p>

<pre>        :all    =&gt; all of above
        :base   =&gt; all except 'cnv,cnvabs,cnvpre'
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was inspired by Math::BaseConvert maintained by Shane Warden &lt;chromatic@cpan.org&gt; and forked from Math::BaseCnv, both authored by Pip Stuart &lt;Pip@CPAN.Org&gt;</p> <h2>AUTHOR</h2>
<p>Michael Robinton, &lt;miker@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2015, Michael Robinton</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
