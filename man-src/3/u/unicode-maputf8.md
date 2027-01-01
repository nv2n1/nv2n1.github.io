---
title: "Unicode::MapUTF8(3)"
name: "unicode-maputf8"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-maputf8/"
description: "Unicode::MapUTF8 – Conversions to and from arbitrary character sets and UTF8"
---

<p>Unicode::MapUTF8 – Conversions to and from arbitrary character sets and UTF8</p> <h2>SYNOPSIS</h2>
<pre><code> use Unicode::MapUTF8 qw(to_utf8 from_utf8 utf8_supported_charset);
 # Convert a string in 'ISO-8859-1' to 'UTF8'
 my $output = to_utf8({ -string =&gt; 'An example', -charset =&gt; 'ISO-8859-1' });
 # Convert a string in 'UTF8' encoding to encoding 'ISO-8859-1'
 my $other  = from_utf8({ -string =&gt; 'Other text', -charset =&gt; 'ISO-8859-1' });
 # List available character set encodings
 my @character_sets = utf8_supported_charset;
 # Add a character set alias
 utf8_charset_alias({ 'ms-japanese' =&gt; 'sjis' });
 # Convert between two arbitrary (but largely compatible) charset encodings
 # (SJIS to EUC-JP)
 my $utf8_string   = to_utf8({ -string =&gt;$sjis_string, -charset =&gt; 'sjis'});
 my $euc_jp_string = from_utf8({ -string =&gt; $utf8_string, -charset =&gt; 'euc-jp' })
 # Verify that a specific character set is supported
 if (utf8_supported_charset('ISO-8859-1') {
     # Yes
 }</code></pre><h2>DESCRIPTION</h2>
<p>Provides an adapter layer between core routines for converting to and from UTF8 and other encodings. In essence, a way to give multiple existing Unicode modules a single common interface so you don't have to know the underlaying implementations to do simple UTF8 to-from other character set encoding conversions. As such, it wraps the Unicode::String, Unicode::Map8, Unicode::Map and Jcode modules in a standardized and simple API.</p>
<p>This also provides general character set conversion operation based on UTF8 - it is possible to convert between any two compatible and supported character sets via a simple two step chaining of conversions.</p>
<p>As with most things Perlish - if you give it a few big chunks of text to chew on instead of lots of small ones it will handle many more characters per second.</p>
<p>By design, it can be easily extended to encompass any new charset encoding conversion modules that arrive on the scene.</p>
<p>This module is intended to provide good Unicode support to versions of Perl prior to 5.8. If you are using Perl 5.8.0 or later, you probably want to be using the Encode module instead. This module <b>does</b> work with Perl 5.8, but Encode is the preferred method in that environment.</p> <h2>CHANGES</h2>
<p>1.14 2020.09.27 Fixing POD breakage in EUC-JP version of POD</p>
<p>1.13 2020.09.27 Fixing MANIFEST.SKIP error</p>
<p>1.12 2020.09.27 Build tool updates. Maintainer updates. POD error fixes. <br/> Relicensed under MIT license.</p>
<p>1.11 2005.10.10 Documentation changes. Addition of Build.PL support. <br/> Added various build tests, LICENSE, Artistic_License.txt, <br/> GPL_License.txt. Split documentation into seperate <br/> .pod file. Added Japanese translation of POD.</p>
<p>1.10 2005.05.22 - Fixed bug in conversion of ISO-2022-JP to UTF-8. <br/> Problem and fix found by Masahiro HONMA <br/> &lt;masahiro.honma@tsutaya.co.jp&gt;.</p>

<pre>                  Similar bugs in conversions of shift_jis and euc-jp
                  to UTF-8 corrected as well.
</pre>
<p>1.09 2001.08.22 - Fixed multiple typo occurances of 'uft' <br/> where 'utf' was meant in code. Problem affected <br/> utf16 and utf7 encodings. Problem found <br/> by devon smith &lt;devon@taller.PSCL.cwru.edu&gt;</p>
<p>1.08 2000.11.06 Added 'utf8_charset_alias' function to allow for runtime <br/> setting of character set aliases. Added several alternate <br/> names for 'sjis' (shiftjis, shift-jis, shift_jis, s-jis, <br/> and s_jis).</p>

<pre>                Corrected 'croak' messages for 'from_utf8' functions to
                appropriate function name.
                Corrected fatal problem in jcode-unicode internals. Problem 
                and fix found by Brian Wisti &lt;wbrian2@uswest.net&gt;.
</pre>
<p>1.07 2000.11.01 Added 'croak' to use Carp declaration to fix error <br/> messages. Problem and fix found by &lt;wbrian2@uswest.net&gt;.</p>
<p>1.06 2000.10.30 Fix to handle change in stringification of overloaded <br/> objects between Perl 5.005 and 5.6. <br/> Problem noticed by Brian Wisti &lt;wbrian2@uswest.net&gt;.</p>
<p>1.05 2000.10.23 Error in conversions from UTF8 to multibyte encodings corrected</p>
<p>1.04 2000.10.23 Additional diagnostic error messages added for <br/> internal errors</p>
<p>1.03 2000.10.22 Bug fix for load time Unicode::Map encoding <br/> detection</p>
<p>1.02 2000.10.22 Bug fix to 'from_utf8' method and load time <br/> detection of Unicode::Map8 supported character <br/> set encodings</p>
<p>1.01 2000.10.02 Initial public release</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>utf8_charset_alias({ $alias =&gt; $charset });</dt> 
<dd>Used for runtime assignment of character set aliases. <p>Called with no parameters, returns a hash of defined aliases and the character sets they map to.</p> <p>Example:</p>  <pre>  my $aliases     = utf8_charset_alias;
  my @alias_names = keys %$aliases;
    </pre> <p>If called with ONE parameter, returns the name of the 'real' charset if the alias is defined. Returns undef if it is not found in the aliases.</p> <p>Example:</p>  <pre>    if (! utf8_charset_alias('VISCII')) {
        # No alias for this
    }
    </pre> <p>If called with a list of 'alias' =&gt; 'charset' pairs, defines those aliases for use.</p> <p>Example:</p>  <pre>    utf8_charset_alias({ 'japanese' =&gt; 'sjis', 'japan' =&gt; 'sjis' });
    </pre> <p>Note: It will croak if a passed pair does not map to a character set defined in the predefined set of character encoding. It is NOT allowed to alias something to another alias.</p> <p>Multiple character set aliases can be set with a single call.</p> <p>To clear an alias, pass a character set mapping of undef.</p> <p>Example:</p>  <pre>    utf8_charset_alias({ 'japanese' =&gt; undef });
    </pre> <p>While an alias is set, the 'utf8_supported_charset' function will return the alias as if it were a predefined charset.</p> <p>Overriding a base defined character encoding with an alias will generate a warning message to STDERR.</p> </dd> 
<dt>utf8_supported_charset($charset_name);</dt> 
<dd>Returns true if the named charset is supported (including user defined aliases). <p>Returns false if it is not.</p> <p>Example:</p>  <pre>    if (! utf8_supported_charset('VISCII')) {
        # No support yet
    }
    </pre> <p>If called in a list context with no parameters, it will return a list of all supported character set names (including user defined aliases).</p> <p>Example:</p>  <pre>    my @charsets = utf8_supported_charset;
    </pre> </dd> 
<dt>to_utf8({ -string =&gt; $string, -charset =&gt; $source_charset });</dt> 
<dd>Returns the string converted to UTF8 from the specified source charset.</dd> 
<dt>from_utf8({ -string =&gt; $string, -charset =&gt; $target_charset});</dt> 
<dd>Returns the string converted from UTF8 to the specified target charset.</dd>
</dl> <h2>VERSION</h2>
<p>1.14 2020.09.27</p> <h2>TODO</h2>
<p>Regression tests for Jcode, 2-byte encodings and encoding aliases</p> <h2>SEE ALSO</h2>
<p>Unicode::String Unicode::Map8 Unicode::Map Jcode Encode</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020, Jerilyn Franz. All rights reserved.</p> <h2>AUTHOR</h2>
<p>Jerilyn Franz &lt;cpan@jerilyn.info&gt;</p> <h2>LICENSE</h2>
<p>MIT License</p>
<p>Copyright (c) 2020 Jerilyn Franz</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
