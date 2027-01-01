---
title: "Jcode(3)"
name: "jcode"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jcode/"
description: "Jcode – Japanese Charset Handler"
---

<p>Jcode – Japanese Charset Handler</p> <h2>SYNOPSIS</h2>
<pre><code> use Jcode;
 # 
 # traditional
 Jcode::convert(\$str, $ocode, $icode, "z");
 # or OOP!
 print Jcode-&gt;new($str)-&gt;h2z-&gt;tr($from, $to)-&gt;utf8;</code></pre><h2>DESCRIPTION</h2>
<p><b>&lt;Japanese document is now available as Jcode::Nihongo. </b>&gt;</p>
<p>Jcode.pm supports both object and traditional approach. With object approach, you can go like;</p>

<pre>  $iso_2022_jp = Jcode-&gt;new($str)-&gt;h2z-&gt;jis;
</pre>
<p>Which is more elegant than:</p>

<pre>  $iso_2022_jp = $str;
  &amp;jcode::convert(\$iso_2022_jp, 'jis', &amp;jcode::getcode(\$str), &quot;z&quot;);
</pre>
<p>For those unfamiliar with objects, Jcode.pm still supports getcode() and &quot;convert().&quot;</p>
<p>If the perl version is 5.8.1, Jcode acts as a wrapper to Encode, the standard charset handler module for Perl 5.8 or later.</p> <h2>Methods</h2>
<p>Methods mentioned here all return Jcode object unless otherwise mentioned.</p> <h3>Constructors</h3>
<dl> 
<dt>$j = Jcode-&gt;new($str [, $icode])</dt> 
<dd>Creates Jcode object $j from $str. Input code is automatically checked unless you explicitly set $icode. For available charset, see getcode below. <p>For perl 5.8.1 or better, $icode can be <i>any encoding name</i> that Encode understands.</p>  <pre>  $j = Jcode-&gt;new($european, 'iso-latin1');
    </pre> <p>When the object is stringified, it returns the EUC-converted string so you can &lt;print $j&gt; instead of &lt;print $j-&gt;euc&gt;.</p> </dd>
</dl> <dl> 
<dt>Passing Reference</dt> 
<dd>Instead of scalar value, You can use reference as <p>Jcode-&gt;new(\$str);</p> <p>This saves time a little bit. In exchange of the value of $str being converted. (In a way, $str is now &quot;tied&quot; to jcode object).</p> </dd>
</dl> 
<dl> 
<dt>$j-&gt;set($str [, $icode])</dt> 
<dd>Sets $j's internal string to $str. Handy when you use Jcode object repeatedly (saves time and memory to create object).  <pre> # converts mailbox to SJIS format
 my $jconv = new Jcode;
 $/ = 00;
 while(&amp;lt;&amp;gt;){
     print $jconv-&gt;set(\$_)-&gt;mime_decode-&gt;sjis;
 }
    </pre> </dd> 
<dt>$j-&gt;append($str [, $icode]);</dt> 
<dd>Appends $str to $j's internal string.</dd> 
<dt>$j = jcode($str [, $icode]);</dt> 
<dd>shortcut for Jcode-&gt;<b>new()</b> so you can go like;</dd>
</dl> <h3>Encoded Strings</h3>
<p>In general, you can retrieve <i>encoded</i> string as $j-&gt;<i>encoded</i>.</p>
<dl> 
<dt>$sjis = jcode($str)-&gt;sjis</dt> 
 
<dt>$euc = $j-&gt;euc</dt> 
 
<dt>$jis = $j-&gt;jis</dt> 
 
<dt>$sjis = $j-&gt;sjis</dt> 
 
<dt>$ucs2 = $j-&gt;ucs2</dt> 
 
<dt>$utf8 = $j-&gt;utf8</dt> 
<dd>What you code is what you get :)</dd> 
<dt>$iso_2022_jp = $j-&gt;iso_2022_jp</dt> 
<dd>Same as &quot;$j-&gt;h2z-&gt;jis&quot;. Hankaku Kanas are forcibly converted to Zenkaku. <p>For perl 5.8.1 and better, you can also use any encoding names and aliases that Encode supports. For example:</p>  <pre>  $european = $j-&gt;iso_latin1; # replace '-' with '_' for names.
    </pre> <p><b>FYI</b>: Encode::Encoder uses similar trick.</p> </dd>
</dl> <dl> 
<dt>$j-&gt;fallback($fallback)</dt> 
<dd>For perl is 5.8.1 or better, Jcode stores the internal string in UTF-8. Any character that does not map to <i>-&gt;encoding</i> are replaced with a '?', which is Encode standard.  <pre>  my $unistr = &quot;\x{262f}&quot;; # YIN YANG
  my $j = jcode($unistr);  # $j-&gt;euc is '?'
    </pre> <p>You can change this behavior by specifying fallback like Encode. Values are the same as Encode. &quot;Jcode::FB_PERLQQ&quot;, &quot;Jcode::FB_XMLCREF&quot;, &quot;Jcode::FB_HTMLCREF&quot; are aliased to those of Encode for convenice.</p>  <pre>  print $j-&gt;fallback(Jcode::FB_PERLQQ)-&gt;euc;   # '\x{262f}'
  print $j-&gt;fallback(Jcode::FB_XMLCREF)-&gt;euc;  # '&amp;#x262f;'
  print $j-&gt;fallback(Jcode::FB_HTMLCREF)-&gt;euc; # '&amp;#9775;'
    </pre> <p>The global variable $Jcode::FALLBACK stores the default fallback so you can override that by assigning the value.</p>  <pre>  $Jcode::FALLBACK = Jcode::FB_PERLQQ; # set default fallback scheme
    </pre> </dd>
</dl> 
<dl> 
<dt>[@lines =] $jcode-&gt;jfold([$width, $newline_str, $kref])</dt> 
<dd>folds lines in jcode string every $width (default: 72) where $width is the number of &quot;halfwidth&quot; character. Fullwidth Characters are counted as two. <p>with a newline string spefied by $newline_str (default: &quot;\n&quot;).</p> <p>Rudimentary kinsoku suppport is now available for Perl 5.8.1 and better.</p> </dd> 
<dt>$length = $jcode-&gt;<b>jlength()</b>;</dt> 
<dd>returns character length properly, rather than byte length.</dd>
</dl> <h3>Methods that use MIME::Base64</h3>
<p>To use methods below, you need MIME::Base64. To install, simply</p>

<pre>   perl -MCPAN -e 'CPAN::Shell-&gt;install(&quot;MIME::Base64&quot;)'
</pre>
<p>If your perl is 5.6 or better, there is no need since MIME::Base64 is bundled.</p>
<dl> 
<dt>$mime_header = $j-&gt;mime_encode([$lf, $bpl])</dt> 
<dd>Converts $str to MIME-Header documented in RFC1522. When $lf is specified, it uses $lf to fold line (default: \n). When $bpl is specified, it uses $bpl for the number of bytes (default: 76; this number must be smaller than 76). <p>For Perl 5.8.1 or better, you can also encode MIME Header as:</p>  <pre>  $mime_header = $j-&gt;MIME_Header;
    </pre> <p>In which case the resulting $mime_header is MIME-B-encoded UTF-8 whereas &quot;$j-&gt;mime_encode()&quot; returnes MIME-B-encoded ISO-2022-JP. Most modern MUAs support both.</p> </dd> 
<dt>$j-&gt;mime_decode;</dt> 
<dd>Decodes MIME-Header in Jcode object. For perl 5.8.1 or better, you can also do the same as:  <pre>  Jcode-&gt;new($str, 'MIME-Header')
    </pre> </dd>
</dl> <h3>Hankaku vs. Zenkaku</h3>
<dl> 
<dt>$j-&gt;h2z([$keep_dakuten])</dt> 
<dd>Converts X201 kana (Hankaku) to X208 kana (Zenkaku). When $keep_dakuten is set, it leaves dakuten as is (That is, &quot;ka + dakuten&quot; is left as is instead of being converted to &quot;ga&quot;) <p>You can retrieve the number of matches via $j-&gt;nmatch;</p> </dd> 
<dt>$j-&gt;z2h</dt> 
<dd>Converts X208 kana (Zenkaku) to X201 kana (Hankaku). <p>You can retrieve the number of matches via $j-&gt;nmatch;</p> </dd>
</dl> <h3>Regexp emulators</h3>
<p>To use &quot;-&gt;m()&quot; and &quot;-&gt;s()&quot;, you need perl 5.8.1 or better.</p>
<dl> 
<dt>$j-&gt;tr($from, $to, $opt);</dt> 
<dd>Applies &quot;tr/$from/$to/&quot; on Jcode object where $from and $to are EUC-JP strings. On perl 5.8.1 or better, $from and $to can also be flagged UTF-8 strings. <p>If $opt is set, &quot;tr/$from/$to/$opt&quot; is applied. $opt must be 'c', 'd' or the combination thereof.</p> <p>You can retrieve the number of matches via $j-&gt;nmatch;</p> <p>The following methods are available only for perl 5.8.1 or better.</p> </dd> 
<dt>$j-&gt;s($patter, $replace, $opt);</dt> 
<dd>Applies &quot;s/$pattern/$replace/$opt&quot;. $pattern and &quot;replace&quot; must be in EUC-JP or flagged UTF-8. $opt are the same as regexp options. See perlre for regexp options. <p>Like &quot;$j-&gt;tr()&quot;, &quot;$j-&gt;s()&quot; returns the object itself so you can nest the operation as follows;</p>  <pre>  $j-&gt;tr(&quot;a-z&quot;, &quot;A-Z&quot;)-&gt;s(&quot;foo&quot;, &quot;bar&quot;);
    </pre> </dd> 
<dt>[@match = ] $j-&gt;m($pattern, $opt);</dt> 
<dd>Applies &quot;m/$patter/$opt&quot;. Note that this method DOES NOT RETURN AN OBJECT so you can't chain the method like &quot;$j-&gt;s()&quot;.</dd>
</dl> <h3>Instance Variables</h3>
<p>If you need to access instance variables of Jcode object, use access methods below instead of directly accessing them (That's what OOP is all about)</p>
<p>FYI, Jcode uses a ref to array instead of ref to hash (common way) to optimize speed (Actually you don't have to know as long as you use access methods instead; Once again, that's OOP)</p>
<dl> 
<dt>$j-&gt;r_str</dt> 
<dd>Reference to the EUC-coded String.</dd> 
<dt>$j-&gt;icode</dt> 
<dd>Input charcode in recent operation.</dd> 
<dt>$j-&gt;nmatch</dt> 
<dd>Number of matches (Used in $j-&gt;tr, etc.)</dd>
</dl> <h2>Subroutines</h2>
<dl> 
<dt>($code, [$nmatch]) = getcode($str)</dt> 
<dd>Returns char code of $str. Return codes are as follows  <pre> ascii   Ascii (Contains no Japanese Code)
 binary  Binary (Not Text File)
 euc     EUC-JP
 sjis    SHIFT_JIS
 jis     JIS (ISO-2022-JP)
 ucs2    UCS2 (Raw Unicode)
 utf8    UTF8
    </pre> <p>When array context is used instead of scaler, it also returns how many character codes are found. As mentioned above, $str can be \$str instead.</p> <p><b>jcode.pl Users:</b> This function is 100% upper-conpatible with <b>jcode::getcode()</b> -- well, almost;</p>  <pre> * When its return value is an array, the order is the opposite;
   jcode::getcode() returns $nmatch first.
 * jcode::getcode() returns 'undef' when the number of EUC characters
   is equal to that of SJIS.  Jcode::getcode() returns EUC.  for
   Jcode.pm there is no in-betweens.
    </pre> </dd> 
<dt>Jcode::convert($str, [$ocode, $icode, $opt])</dt> 
<dd>Converts $str to char code specified by $ocode. When $icode is specified also, it assumes $icode for input string instead of the one checked by <b>getcode()</b>. As mentioned above, $str can be \$str instead. <p><b>jcode.pl Users:</b> This function is 100% upper-conpatible with <b>jcode::convert()</b> !</p> </dd>
</dl> <h2>BUGS</h2>
<p>For perl is 5.8.1 or later, Jcode acts as a wrapper to Encode. Meaning Jcode is subject to bugs therein.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot in motivation, design, and code, to the jcode.pl for Perl4 by Kazumasa Utashiro &lt;utashiro@iij.ad.jp&gt;.</p>
<p>Hiroki Ohzaki &lt;ohzaki@iod.ricoh.co.jp&gt; has helped me polish regexp from the very first stage of development.</p>
<p>JEncode by makamaka@donzoko.net has inspired me to integrate Encode to Jcode. He has also contributed Japanese POD.</p>
<p>And folks at Jcode Mailing list &lt;jcode5@ring.gr.jp&gt;. Without them, I couldn't have coded this far.</p> <h2>SEE ALSO</h2>
<p>Encode</p>
<p>Jcode::Nihongo</p>
<p>&lt;http://www.iana.org/assignments/character-sets&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999-2005 Dan Kogai &lt;dankogai@dan.co.jp&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
