---
title: "Text::Kakasi(3)"
name: "text-kakasi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-kakasi/"
description: "Text::Kakasi – perl frontend to kakasi"
---

<p>Text::Kakasi – perl frontend to kakasi</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Kakasi;
  # functional
  $res = Text::Kakasi::getopt_argv('-JJ', '-c', '-w');
  $str = Text::Kakasi::do_kakasi($japanese_text);
  # object-oriented
  $obj = Text::Kakasi-&gt;new('-JJ', '-c', '-w');
  $str = $obj-&gt;get($japanese_text);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides interface to kakasi (kanji kana simple inverter). kakasi is a set of programs and libraries which does what Japanese input methods do in reverse order. You feed Japanese and kakasi converts it to phonetic representation thereof. kakasi can also be used to tokenizing Japanese text. To find more about kakasi, see &lt;http://kakasi.namazu.org/&gt; .</p>
<p>Text::Kakasi now features both functional and object-oriented APIs. functional APIs are 100% compatible with ver. 1.05. But to take advantage of &quot;Perl 5.8 Features&quot;, you should use OOP APIs instead.</p>
<p>See Text::Kakasi::JP for the Japanese version of this document.</p> <h2>Functional APIs</h2>
<p>Note &quot;Text::Kakasi::&quot; is omitted. Text::Kakasi does not export these functions by default. You can import these function as follows;</p>

<pre>  use Text::Kakasi qw/getopt_argv do_kakasi/;
</pre>
<dl> 
<dt>$err = getopt_argv($arg1, $arg2, ...)</dt> 
<dd>initializes kakasi with options options are the same as &quot;kakasi&quot; command. Here is the summery as of kakasi 2.3.4.  <pre>  -a[jE] -j[aE] -g[ajE] -k[ajKH]
  -E[aj] -K[ajkH] -H[ajkK] -J[ajkKH]
  -i{oldjis,newjis,dec,euc,sjis}
   -o{oldjis,newjis,dec,euc,sjis}
  -r{hepburn,kunrei} -p -s -f -c&quot;chars&quot; 
   [jisyo1, jisyo2,,,]
  Character Sets:
       a: ascii  j: jisroman  g: graphic  k: kana 
       (j,k     defined in jisx0201)
       E: kigou  K: katakana  H: hiragana J: kanji
       (E,K,H,J defined in jisx0208)
  Options:
    -i: input coding system    -o: output coding system
    -r: romaji conversion system
    -p: list all readings (with -J option)
    -s: insert separate characters (with -J option)
    -f: furigana mode (with -J option)
    -c: skip chars within jukugo
        (with -J option: default TAB CR LF BLANK)
    -C: romaji Capitalize (with -Ja or -Jj option)
    -U: romaji Upcase     (with -Ja or -Jj option)
    -u: call fflush() after 1 character output
    -w: wakatigaki mode
    </pre> <p>Returns 0 on success and nonzero on failure.</p> <p>Unlike version 1.x where you have to start the first argument with &quot;kakasi&quot;, you can omit that in version 2.x (adding &quot;kakasi&quot; does not harm so compatibility is preserved).</p> </dd> 
<dt>$result_str = do_kakasi($str)</dt> 
<dd>apply kakasi to $str and returns result. If anything goes wrong it return &quot;undef&quot;.</dd> 
<dt><b>close_kanwadic()</b></dt> 
<dd>closes dictionary files which are implicitly opened. This function is for backward compatibity only and you should never have to use this function today.</dd>
</dl> <h2>Object-Oriented APIs</h2>
<p>As of 2.0, Text::Kakasi also offers OOP APIs.</p>
<dl> 
<dt>$k = Text::Kakasi-&gt;new($args ...)</dt> 
<dd>Constructs object. When argument is fed, it is the same as &quot;Text::Kakasi-&gt;new-&gt;set($args ...)&quot;</dd> 
<dt>$k-&gt;set($args ...)</dt> 
<dd>OOP interface to &quot;getopt_argv&quot;.  <pre>  my $k = Text::Kakasi-&gt;new;
  $k-&gt;set('-w'); # Text::Kakasi::getopt_argv('-w');
    </pre> <p>Unlike getopt_argv() which returns the status, &quot;set&quot; returns the object itself so you can go like this;</p>  <pre>  my $tokenized = $k-&gt;set('-w')-&gt;get($raw_japanese);
    </pre> <p>To get the status of &quot;$k-&gt;set&quot;, use &quot;$k-&gt;error&quot;.</p> <p>See also &quot;Perl 5.8 Features&quot;.</p> </dd> 
<dt>$k-&gt;error</dt> 
<dd>returns the status of last method.</dd> 
<dt>$result = $k-&gt;get($raw_japanese);</dt> 
<dd>OOP interface to &quot;do_kakasi&quot;. The following codes are equivalent.  <pre>  # Functional
  getopt_argv('-w'); $result = do_kakasi($raw_japanese);
  # OOP
  $k-&gt;set('-w')-&gt;get($raw_japanese);
    </pre> </dd>
</dl> <h2>Perl 5.8 Features</h2>
<p>Perl 5.8 introduces Encode module which transcodes various encodings. This module takes advantage of this feature but to keep backward compatibility with version 1.x, This feature is enabled only when you use OOP interface (version 1.x only provided functional APIs).</p>
<p>On Perl 5.8 and up, &quot;-i<i>encoding</i>&quot; and &quot;-o<i>encoding</i>&quot;are handled by Encode module so you can use encodings Kakasi does not suppport such as utf8. In other words,</p>

<pre>  $result = $k-&gt;set(qw/-iutf8 -outf8 -w/)-&gt;get($utf8);
</pre>
<p>Is analogous to:</p>

<pre>  $euc = encode('eucjp' =&gt; $utf8);
  getopt_argv('-w');
  $tmp = do_kakasi($euc);
  $result = decode('eucjp' =&gt; $tmp);
</pre>
<p>When you specify &quot;-outf8&quot;, &quot;$k-&gt;get&quot; will return the string with utf8 flag on.</p>
<p>You can suppress this feature by setting $Text::Kakasi::HAS_ENCODE to 0 in which case this feature is not used.</p> <h2>SEE ALSO</h2>
<p><b>kakasi</b>(1), &lt;http://kakasi.namazu.org/&gt;,Encode,perlunicode</p> <h2>COPYRIGHT</h2>
<pre>  (C) 1998, 1999, 2000 NOKUBI Takatsugu &lt;knok@daionet.gr.jp&gt;
  (C) 2003 Dan Kogai &lt;dankogai@dan.co.jp&gt;
</pre>
<p>There is no warranty for this free software. Anyone can modify and/or redistribute this module under GNU GENERAL PUBLIC LICENSE. See COPYING file that is included in the archive for more details.</p>
