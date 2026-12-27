---
title: "encoding(3)"
name: "encoding"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encoding/"
description: "encoding – allows you to write your script in non-ASCII and non-UTF-8"
---

<p>encoding – allows you to write your script in non-ASCII and non-UTF-8</p> <h2>WARNING</h2>
<p>This module has been deprecated since perl v5.18. See &quot;DESCRIPTION&quot; and &quot;BUGS&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>  use encoding "greek";  # Perl like Greek to you?
  use encoding "euc-jp"; # Jperl!
  # or you can even do this if your shell supports your native encoding
  perl -Mencoding=latin2 -e'...' # Feeling centrally European?
  perl -Mencoding=euc-kr -e'...' # Or Korean?
  # more control
  # A simple euc-cn =&gt; utf-8 converter
  use encoding "euc-cn", STDOUT =&gt; "utf8";  while(&lt;&gt;){print};
  # "no encoding;" supported
  no encoding;
  # an alternate way, Filter
  use encoding "euc-jp", Filter=&gt;1;
  # now you can use kanji identifiers -- in euc-jp!
  # encode based on the current locale - specialized purposes only;
  # fraught with danger!!
  use encoding ':locale';</code></pre><h2>DESCRIPTION</h2>
<p>This pragma is used to enable a Perl script to be written in encodings that aren't strictly ASCII nor UTF-8. It translates all or portions of the Perl program script from a given encoding into UTF-8, and changes the PerlIO layers of &quot;STDIN&quot; and &quot;STDOUT&quot; to the encoding specified.</p>
<p>This pragma dates from the days when UTF-8-enabled editors were uncommon. But that was long ago, and the need for it is greatly diminished. That, coupled with the fact that it doesn't work with threads, along with other problems, (see &quot;BUGS&quot;) have led to its being deprecated. It is planned to remove this pragma in a future Perl version. New code should be written in UTF-8, and the &quot;use utf8&quot; pragma used instead (see perluniintro and utf8 for details). Old code should be converted to UTF-8, via something like the recipe in the &quot;SYNOPSIS&quot; (though this simple approach may require manual adjustments afterwards).</p>
<p>If UTF-8 is not an option, it is recommended that one use a simple source filter, such as that provided by Filter::Encoding on CPAN or this pragma's own &quot;Filter&quot; option (see below).</p>
<p>The only legitimate use of this pragma is almost certainly just one per file, near the top, with file scope, as the file is likely going to only be written in one encoding. Further restrictions apply in Perls before v5.22 (see &quot;Prior to Perl v5.22&quot;).</p>
<p>There are two basic modes of operation (plus turning if off):</p>
<dl> 
<dt>&quot;use encoding ['<i>ENCNAME</i>'] ;&quot;</dt> 
<dd>Please note: This mode of operation is no longer supported as of Perl v5.26. <p>This is the normal operation. It translates various literals encountered in the Perl source file from the encoding <i>ENCNAME</i> into UTF-8, and similarly converts character code points. This is used when the script is a combination of ASCII (for the variable names and punctuation, <i>etc</i>), but the literal data is in the specified encoding.</p> <p><i>ENCNAME</i> is optional. If omitted, the encoding specified in the environment variable &quot;PERL_ENCODING&quot; is used. If this isn't set, or the resolved-to encoding is not known to &quot;Encode&quot;, the error &quot;Unknown encoding '<i>ENCNAME</i>'&quot; will be thrown.</p> <p>Starting in Perl v5.8.6 (&quot;Encode&quot; version 2.0.1), <i>ENCNAME</i> may be the name &quot;:locale&quot;. This is for very specialized applications, and is documented in &quot;The &quot;:locale&quot; sub-pragma&quot; below.</p> <p>The literals that are converted are &quot;q//, qq//, qr//, qw///, qx//&quot;, and starting in v5.8.1, &quot;tr///&quot;. Operations that do conversions include &quot;chr&quot;, &quot;ord&quot;, &quot;utf8::upgrade&quot; (but not &quot;utf8::downgrade&quot;), and &quot;chomp&quot;.</p> <p>Also starting in v5.8.1, the &quot;DATA&quot; pseudo-filehandle is translated from the encoding into UTF-8.</p> <p>For example, you can write code in EUC-JP as follows:</p>  <pre>  my $Rakuda = &quot;\xF1\xD1\xF1\xCC&quot;; # Camel in Kanji
               #&lt;-char-&gt;&lt;-char-&gt;   # 4 octets
  s/\bCamel\b/$Rakuda/;
    </pre> <p>And with &quot;use encoding &quot;euc-jp&quot;&quot; in effect, it is the same thing as that code in UTF-8:</p>  <pre>  my $Rakuda = &quot;\x{99F1}\x{99DD}&quot;; # two Unicode Characters
  s/\bCamel\b/$Rakuda/;
    </pre> <p>See &quot;EXAMPLE&quot; below for a more complete example.</p> <p>Unless &quot;${^UNICODE}&quot; (available starting in v5.8.2) exists and is non-zero, the PerlIO layers of &quot;STDIN&quot; and &quot;STDOUT&quot; are set to &quot;:encoding(<i>ENCNAME</i>)&quot;. Therefore,</p>  <pre>  use encoding &quot;euc-jp&quot;;
  my $message = &quot;Camel is the symbol of perl.\n&quot;;
  my $Rakuda = &quot;\xF1\xD1\xF1\xCC&quot;; # Camel in Kanji
  $message =~ s/\bCamel\b/$Rakuda/;
  print $message;
    </pre> <p>will print</p>  <pre> &quot;\xF1\xD1\xF1\xCC is the symbol of perl.\n&quot;
    </pre> <p>not</p>  <pre> &quot;\x{99F1}\x{99DD} is the symbol of perl.\n&quot;
    </pre> <p>You can override this by giving extra arguments; see below.</p> <p>Note that &quot;STDERR&quot; WILL NOT be changed, regardless.</p> <p>Also note that non-STD file handles remain unaffected. Use &quot;use open&quot; or &quot;binmode&quot; to change the layers of those.</p> </dd> 
<dt>&quot;use encoding <i>ENCNAME</i>, Filter=&gt;1;&quot;</dt> 
<dd>This operates as above, but the &quot;Filter&quot; argument with a non-zero value causes the entire script, and not just literals, to be translated from the encoding into UTF-8. This allows identifiers in the source to be in that encoding as well. (Problems may occur if the encoding is not a superset of ASCII; imagine all your semi-colons being translated into something different.) One can use this form to make  <pre> ${&quot;\x{4eba}&quot;}++
    </pre> <p>work. (This is equivalent to &quot;$<i>human</i>++&quot;, where <i>human</i> is a single Han ideograph).</p> <p>This effectively means that your source code behaves as if it were written in UTF-8 with &quot;'use utf8&quot;' in effect. So even if your editor only supports Shift_JIS, for example, you can still try examples in Chapter 15 of &quot;Programming Perl, 3rd Ed.&quot;.</p> <p>This option is significantly slower than the other one.</p> </dd> 
<dt>&quot;no encoding;&quot;</dt> 
<dd>Unsets the script encoding. The layers of &quot;STDIN&quot;, &quot;STDOUT&quot; are reset to &quot;&quot;:raw&quot;&quot; (the default unprocessed raw stream of bytes).</dd>
</dl> <h2>OPTIONS</h2> <h3>Setting &quot;STDIN&quot; and/or &quot;STDOUT&quot; individually</h3>
<p>The encodings of &quot;STDIN&quot; and &quot;STDOUT&quot; are individually settable by parameters to the pragma:</p>

<pre> use encoding 'euc-tw', STDIN =&gt; 'greek'  ...;
</pre>
<p>In this case, you cannot omit the first <i>ENCNAME</i>. &quot;STDIN =&gt; undef&quot; turns the I/O transcoding completely off for that filehandle.</p>
<p>When &quot;${^UNICODE}&quot; (available starting in v5.8.2) exists and is non-zero, these options will be completely ignored. See &quot;&quot;${^UNICODE}&quot;&quot; in perlvar and &quot;&quot;-C&quot;&quot; in perlrun for details.</p> <h3>The &quot;:locale&quot; sub-pragma</h3>
<p>Starting in v5.8.6, the encoding name may be &quot;:locale&quot;. This means that the encoding is taken from the current locale, and not hard-coded by the pragma. Since a script really can only be encoded in exactly one encoding, this option is dangerous. It makes sense only if the script itself is written in ASCII, and all the possible locales that will be in use when the script is executed are supersets of ASCII. That means that the script itself doesn't get changed, but the I/O handles have the specified encoding added, and the operations like &quot;chr&quot; and &quot;ord&quot; use that encoding.</p>
<p>The logic of finding which locale &quot;:locale&quot; uses is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>If the platform supports the langinfo(CODESET) interface, the codeset returned is used as the default encoding for the open pragma.</dd> 
<dt>2.</dt> 
<dd>If 1. didn't work but we are under the locale pragma, the environment variables &quot;LC_ALL&quot; and &quot;LANG&quot; (in that order) are matched for encodings (the part after &quot;&quot;.&quot;&quot;, if any), and if any found, that is used as the default encoding for the open pragma.</dd> 
<dt>3.</dt> 
<dd>If 1. and 2. didn't work, the environment variables &quot;LC_ALL&quot; and &quot;LANG&quot; (in that order) are matched for anything looking like UTF-8, and if any found, &quot;:utf8&quot; is used as the default encoding for the open pragma.</dd>
</dl>
<p>If your locale environment variables (&quot;LC_ALL&quot;, &quot;LC_CTYPE&quot;, &quot;LANG&quot;) contain the strings 'UTF-8' or 'UTF8' (case-insensitive matching), the default encoding of your &quot;STDIN&quot;, &quot;STDOUT&quot;, and &quot;STDERR&quot;, and of <b>any subsequent file open</b>, is UTF-8.</p> <h2>CAVEATS</h2> <h3>SIDE EFFECTS</h3>
<ul> <li>If the &quot;encoding&quot; pragma is in scope then the lengths returned are calculated from the length of $/ in Unicode characters, which is not always the same as the length of $/ in the native encoding.</li> <li>Without this pragma, if strings operating under byte semantics and strings with Unicode character data are concatenated, the new string will be created by decoding the byte strings as <i>ISO 8859-1 (Latin-1)</i>. <p>The <b>encoding</b> pragma changes this to use the specified encoding instead. For example:</p>  <pre>    use encoding 'utf8';
    my $string = chr(20000); # a Unicode string
    utf8::encode($string);   # now it's a UTF-8 encoded byte string
    # concatenate with another Unicode string
    print length($string . chr(20000));
    </pre> <p>Will print 2, because $string is upgraded as UTF-8. Without &quot;use encoding 'utf8';&quot;, it will print 4 instead, since $string is three octets when interpreted as Latin-1.</p> </li>
</ul> <h3>DO NOT MIX MULTIPLE ENCODINGS</h3>
<p>Notice that only literals (string or regular expression) having only legacy code points are affected: if you mix data like this</p>

<pre>    \x{100}\xDF
    \xDF\x{100}
</pre>
<p>the data is assumed to be in (Latin 1 and) Unicode, not in your native encoding. In other words, this will match in &quot;greek&quot;:</p>

<pre>    &quot;\xDF&quot; =~ /\x{3af}/
</pre>
<p>but this will not</p>

<pre>    &quot;\xDF\x{100}&quot; =~ /\x{3af}\x{100}/
</pre>
<p>since the &quot;\xDF&quot; (ISO 8859-7 GREEK SMALL LETTER IOTA WITH TONOS) on the left will <b>not</b> be upgraded to &quot;\x{3af}&quot; (Unicode GREEK SMALL LETTER IOTA WITH TONOS) because of the &quot;\x{100}&quot; on the left. You should not be mixing your legacy data and Unicode in the same string.</p>
<p>This pragma also affects encoding of the 0x80..0xFF code point range: normally characters in that range are left as eight-bit bytes (unless they are combined with characters with code points 0x100 or larger, in which case all characters need to become UTF-8 encoded), but if the &quot;encoding&quot; pragma is present, even the 0x80..0xFF range always gets UTF-8 encoded.</p>
<p>After all, the best thing about this pragma is that you don't have to resort to \x{....} just to spell your name in a native encoding. So feel free to put your strings in your encoding in quotes and regexes.</p> <h3>Prior to Perl v5.22</h3>
<p>The pragma was a per script, not a per block lexical. Only the last &quot;use encoding&quot; or &quot;no encoding&quot; mattered, and it affected <b>the whole script</b>. However, the &quot;no encoding&quot; pragma was supported and &quot;use encoding&quot; could appear as many times as you want in a given script (though only the last was effective).</p>
<p>Since the scope wasn't lexical, other modules' use of &quot;chr&quot;, &quot;ord&quot;, <i>etc.</i> were affected. This leads to spooky, incorrect action at a distance that is hard to debug.</p>
<p>This means you would have to be very careful of the load order:</p>

<pre>  # called module
  package Module_IN_BAR;
  use encoding &quot;bar&quot;;
  # stuff in &quot;bar&quot; encoding here
  1;
  # caller script
  use encoding &quot;foo&quot;
  use Module_IN_BAR;
  # surprise! use encoding &quot;bar&quot; is in effect.
</pre>
<p>The best way to avoid this oddity is to use this pragma RIGHT AFTER other modules are loaded. i.e.</p>

<pre>  use Module_IN_BAR;
  use encoding &quot;foo&quot;;
</pre> <h3>Prior to Encode version 1.87</h3>
<ul> <li>&quot;STDIN&quot; and &quot;STDOUT&quot; were not set under the filter option. And &quot;STDIN=&gt;<i>ENCODING</i>&quot; and &quot;STDOUT=&gt;<i>ENCODING</i>&quot; didn't work like non-filter version.</li> <li>&quot;use utf8&quot; wasn't implicitly declared so you have to &quot;use utf8&quot; to do  <pre> ${&quot;\x{4eba}&quot;}++
    </pre> </li>
</ul> <h3>Prior to Perl v5.8.1</h3>
<dl> 
<dt>&quot;NON-EUC&quot; doublebyte encodings</dt> 
<dd>Because perl needs to parse the script before applying this pragma, such encodings as Shift_JIS and Big-5 that may contain '\' (BACKSLASH; &quot;\x5c&quot;) in the second byte fail because the second byte may accidentally escape the quoting character that follows.</dd> 
<dt>&quot;tr///&quot;</dt> 
<dd>The <b>encoding</b> pragma works by decoding string literals in &quot;q//,qq//,qr//,qw///, qx//&quot; and so forth. In perl v5.8.0, this does not apply to &quot;tr///&quot;. Therefore,  <pre>  use encoding 'euc-jp';
  #....
  $kana =~ tr/\xA4\xA1-\xA4\xF3/\xA5\xA1-\xA5\xF3/;
  #           -------- -------- -------- --------
    </pre> <p>Does not work as</p>  <pre>  $kana =~ tr/\x{3041}-\x{3093}/\x{30a1}-\x{30f3}/;
    </pre> </dd>
</dl> <dl> 
<dt>Legend of characters above</dt> 
<dd> <pre>  utf8     euc-jp   charnames::viacode()
  -----------------------------------------
  \x{3041} \xA4\xA1 HIRAGANA LETTER SMALL A
  \x{3093} \xA4\xF3 HIRAGANA LETTER N
  \x{30a1} \xA5\xA1 KATAKANA LETTER SMALL A
  \x{30f3} \xA5\xF3 KATAKANA LETTER N
    </pre> </dd>
</dl> <p>This counterintuitive behavior has been fixed in perl v5.8.1.</p>
<p>In perl v5.8.0, you can work around this as follows;</p>

<pre>  use encoding 'euc-jp';
  #  ....
  eval qq{ \$kana =~ tr/\xA4\xA1-\xA4\xF3/\xA5\xA1-\xA5\xF3/ };
</pre>
<p>Note the &quot;tr//&quot; expression is surrounded by &quot;qq{}&quot;. The idea behind this is the same as the classic idiom that makes &quot;tr///&quot; 'interpolate':</p>

<pre>   tr/$from/$to/;            # wrong!
   eval qq{ tr/$from/$to/ }; # workaround.
</pre> <h2>EXAMPLE - Greekperl</h2>
<pre>    use encoding &quot;iso 8859-7&quot;;
    # \xDF in ISO 8859-7 (Greek) is \x{3af} in Unicode.
    $a = &quot;\xDF&quot;;
    $b = &quot;\x{100}&quot;;
    printf &quot;%#x\n&quot;, ord($a); # will print 0x3af, not 0xdf
    $c = $a . $b;
    # $c will be &quot;\x{3af}\x{100}&quot;, not &quot;\x{df}\x{100}&quot;.
    # chr() is affected, and ...
    print &quot;mega\n&quot;  if ord(chr(0xdf)) == 0x3af;
    # ... ord() is affected by the encoding pragma ...
    print &quot;tera\n&quot; if ord(pack(&quot;C&quot;, 0xdf)) == 0x3af;
    # ... as are eq and cmp ...
    print &quot;peta\n&quot; if &quot;\x{3af}&quot; eq  pack(&quot;C&quot;, 0xdf);
    print &quot;exa\n&quot;  if &quot;\x{3af}&quot; cmp pack(&quot;C&quot;, 0xdf) == 0;
    # ... but pack/unpack C are not affected, in case you still
    # want to go back to your native encoding
    print &quot;zetta\n&quot; if unpack(&quot;C&quot;, (pack(&quot;C&quot;, 0xdf))) == 0xdf;
</pre> <h2>BUGS</h2>
<dl> 
<dt>Thread safety</dt> 
<dd>&quot;use encoding ...&quot; is not thread-safe (i.e., do not use in threaded applications).</dd> 
<dt>Can't be used by more than one module in a single program.</dt> 
<dd>Only one encoding is allowed. If you combine modules in a program that have different encodings, only one will be actually used.</dd> 
<dt>Other modules using &quot;STDIN&quot; and &quot;STDOUT&quot; get the encoded stream</dt> 
<dd>They may be expecting something completely different.</dd> 
<dt>literals in regex that are longer than 127 bytes</dt> 
<dd>For native multibyte encodings (either fixed or variable length), the current implementation of the regular expressions may introduce recoding errors for regular expression literals longer than 127 bytes.</dd> 
<dt>EBCDIC</dt> 
<dd>The encoding pragma is not supported on EBCDIC platforms.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>This pragma doesn't work well with &quot;format&quot; because PerlIO does not get along very well with it. When &quot;format&quot; contains non-ASCII characters it prints funny or gets &quot;wide character warnings&quot;. To understand it, try the code below.  <pre>  # Save this one in utf8
  # replace *non-ascii* with a non-ascii string
  my $camel;
  format STDOUT =
  *non-ascii*@&gt;&gt;&gt;&gt;&gt;&gt;&gt;
  $camel
  .
  $camel = &quot;*non-ascii*&quot;;
  binmode(STDOUT=&gt;':encoding(utf8)'); # bang!
  write;              # funny
  print $camel, &quot;\n&quot;; # fine
    </pre> <p>Without binmode this happens to work but without binmode, <b>print()</b> fails instead of <b>write()</b>.</p> <p>At any rate, the very use of &quot;format&quot; is questionable when it comes to unicode characters since you have to consider such things as character width (i.e. double-width for ideographs) and directions (i.e. BIDI for Arabic and Hebrew).</p> </dd> 
<dt>See also &quot;CAVEATS&quot;</dt> 

</dl> <h2>HISTORY</h2>
<p>This pragma first appeared in Perl v5.8.0. It has been enhanced in later releases as specified above.</p> <h2>SEE ALSO</h2>
<p>perlunicode, Encode, open, Filter::Util::Call,</p>
<p>Ch. 15 of &quot;Programming Perl (3rd Edition)&quot; by Larry Wall, Tom Christiansen, Jon Orwant; O'Reilly &amp; Associates; ISBN 0-596-00027-8</p>
