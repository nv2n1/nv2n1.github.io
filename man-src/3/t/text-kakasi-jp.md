---
title: "Text::Kakasi::JP(3)"
name: "text-kakasi-jp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-kakasi-jp/"
description: "Text::Kakasi::JP – Text::Kakasi ÆüËÜ¸ì¥É¥¥å¥á¥ó¥È"
---

<p>Text::Kakasi::JP – Text::Kakasi ÆüËÜ¸ì¥É¥¥å¥á¥ó¥È</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Kakasi;
  # functional
  $res = Text::Kakasi::getopt_argv('kakasi', '-ieuc', '-w');
  $str = Text::Kakasi::do_kakasi($japanese_text);
  # object-oriented
  $obj = Text::Kakasi-&gt;new('-ieuc','-w');
  $str = $obj-&gt;get($japanese_text);</code></pre><h2>DESCRIPTION</h2>
<p>ËÜ¥â¥¸¥å¡¼¥ë¤Ïkakasi (kanji kana simple inverter)¤Ø¤Î¥¤¥ó¥¿¡¼¥Õ¥§¡¼¥¹ ¤òÄó¶¡¤·¤Þ¤¹¡£kakasi¤¬Äó¶¡¤¹¤ë¤Î¤Ï¡¢input method¤ÈµÕ¡¢¤¹¤Ê¤ï¤Á¤«¤Ê´Á»ú ¤Þ¤¸¤êÊ¸¤ò¤Ò¤é¤¬¤Ê¡¢¥«¥¿¥«¥Ê¡¢¥í¡¼¥Þ»ú¤Ê¤É¤ËµÕÊÑ´¹¤¹¤ëµ¡Ç½¤Ç¤¹¡£kakasi ¤Ï¤Þ¤¿Ê¸½ñ¤ÎÊ¬¤«¤Á½ñ¤¤Ë¤âÍøÍÑ¤¹¤ë¤³¤È¤¬¤Ç¤¤Þ¤¹¡£¾Ü¤·¤¯¤Ï &lt;http://kakasi.namazu.org/&gt; ¤ò¸æÍ÷²¼¤µ¤¤¡£</p>
<p>Text::Kakasi ¤Ï¡¢ÅÁÅýÅª¤Ê´Ø¿ô¥Ù¡¼¥¹¤ª¤è¤Ó¥ª¥Ö¥¸¥§¥¯¥È»Ø¸þ¤ÎÁÐÊý¤Î¥¤¥ó ¥¿¡¼¥Õ¥§¥¤¥¹¤òÄó¶¡¤·¤Þ¤¹¡£´Ø¿ô¥Ù¡¼¥¹¤ÎÊý¤Ï ver. 1.05 ¤È 100% ¸ß´¹¤Ç¤¹ ¤¬¡¢Perl 5.8 °Ê¹ß¤Î¿·µ¡Ç½¤ò»È¤¦¤Ë¤Ï¥ª¥Ö¥¸¥§¥¯¥È»Ø¸þ¥¤¥ó¥¿¡¼¥Õ¥§¥¤¥¹¤ò »È¤¦É¬Í×¤¬¤¢¤ê¤Þ¤¹¡£</p> <h2>Functional APIs</h2>
<p>Ãí°Õ:°Ê²¼¤ÎÀâÌÀ¤Ç¤Ï &quot;Text::Kakasi::&quot; ¤Ï¾ÊÎ¬¤·¤Æ¤¤¤Þ¤¹¡£¥Ç¥Õ¥©¥ë¥È¤Ç¤Ï Text::Kakasi ¤Ï²¿¤â export ¤·¤Þ¤»¤ó¡£°Ê²¼¤Î´Ø¿ô¤ò import ¤¹¤ë¤Ë¤Ï¡¢Îã ¤¨¤Ð°Ê²¼¤Î¤è¤¦¤Ë¤·¤Þ¤¹¡£</p>

<pre>  use Text::Kakasi qw/getopt_argv do_kakasi/;
</pre>
<dl> 
<dt>$err = getopt_argv($arg1, $arg2, ...)</dt> 
<dd>kakasi¤ò½é´ü²½¤·¤Þ¤¹¡£°ú¿ô¤Ïkakasi¤Î¥ª¥×¥·¥ç¥ó¤ÈÆ±Åù¤Ç¤¹¡£°Ê²¼¤Ï kakasi 2.3.4 ¤Ë¤ª¤±¤ë¥ª¥×¥·¥ç¥ó¤Î³µÍ×¤Ç¤¹¡£  <pre>  -a[jE] -j[aE] -g[ajE] -k[ajKH]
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
    </pre> <p>ËÜ´Ø¿ô¤Ï¡¢À®¸ù»þ¤Ë0¤ò¡¢¼ºÇÔ»þ¤Ë¤Ï¤½¤ì°Ê³°¤ÎÃÍ¤òÊÖ¤·¤Þ¤¹¡£</p> </dd> 
<dt>$processed_str = do_kakasi($str)</dt> 
<dd>$str¤ËÂÐ¤·¤Ækakasi¤ò¼Â¹Ô¤·¡¢·ë²Ì¤òÊÖ¤·¤Þ¤¹¡£²¿¤é¤«¤ÎÌäÂê¤¬È¯À¸¤·¤¿ ¾ì¹ç¡¢&quot;undef&quot;¤òÊÖ¤·¤Þ¤¹¡£ <p>Ver. 1.x ¤È°Û¤Ê¤ê¡¢°ú¿ô¤ÎºÇ½é¤Ë&quot;kakasi&quot;¤ò¤Ä¤±¤ëÉ¬Í×¤Ï¤¢¤ê¤Þ¤»¤ó¡£¤â¤Á ¤í¤óº£¤Þ¤Ç¤É¤ª¤ê¤Ä¤±¤Æ¤â¹½¤¤¤Þ¤»¤ó¡£</p> </dd> 
<dt><b>close_kanwadic()</b></dt> 
<dd>°Å¼¨Åª¤Ëopen¤µ¤ì¤¿¼½ñ¥Õ¥¡¥¤¥ë¤òclose¤·¤Þ¤¹¡£ËÜ´Ø¿ô¤Ï²áµî¤Î¸ß´¹À¤Î¤ß ¤Î¤¿¤á¤ËÂ¸ºß¤·¡¢¸½ºß¤Ç¤ÏÍøÍÑ¤¹¤ëÉ¬Í×¤Ï¤Þ¤º¤Ê¤¤¤Ç¤·¤ç¤¦¡£</dd>
</dl> <h2>Object-Oriented APIs</h2>
<p>Version 2.0 ¤è¤ê¡¢ËÜ¥â¥¸¥å¡¼¥ë¤Ï¥ª¥Ö¥¸¥§¥¯¥È»Ø¸þ(OOP)¤ÎAPI¤âÄó¶¡¤·¤Þ¤¹¡£</p>
<dl> 
<dt>$k = Text::Kakasi-&gt;new($args ...)</dt> 
<dd>¥ª¥Ö¥¸¥§¥¯¥È¤òÀ¸À®¤·¤Þ¤¹¡£°ú¿ô¤¬Â¸ºß¤¹¤ë¾ì¹ç¤Ï¡¢ &quot;Text::Kakasi-&gt;new-&gt;set($args ...)&quot; ¤·¤¿¤Î¤ÈÆ±¤¸·ë²Ì¤È¤Ê¤ê¤Þ¤¹¡£</dd> 
<dt>$k-&gt;set($args ...)</dt> 
<dd>&quot;getopt_argv&quot; ¤Ø¤ÎOOP¥¤¥ó¥¿¡¼¥Õ¥§¥¤¥¹¡£  <pre>  my $k = Text::Kakasi-&gt;new;
  $k-&gt;set('-w'); # Text::Kakasi::getopt_argv('-w');
    </pre> <p>¥¹¥Æ¡¼¥¿¥¹¤òÊÖ¤¹ getopt_argv() ¤È¤Ï°Û¤Ê¤ê¡¢ &quot;set&quot; ¤Ï¾ï¤Ë¥ª¥Ö¥¸¥§¥¯ ¥È¼«¿È¤òÊÖ¤¹¤Î¤Ç¡¢°Ê²¼¤Î¤è¤¦¤ÊÉ½µ¤¬²ÄÇ½¤Ç¤¹¡£</p>  <pre>  my $tokenized = $k-&gt;set('-w')-&gt;get($raw_japanese);
    </pre> <p>¥¹¥Æ¡¼¥¿¥¹¤¬Íß¤·¤¤¾ì¹ç¤Ë¤Ï¡¢ &quot;$k-&gt;error&quot; ¤ò»È¤¤¤Þ¤¹¡£</p> </dd> 
<dt>$k-&gt;error</dt> 
<dd>ºÇ¸å¤Ë¸Æ¤Ð¤ì¤¿¥á¥½¥Ã¥É¤Î¥¹¥Æ¡¼¥¿¥¹¤òÊÖ¤·¤Þ¤¹¡£</dd> 
<dt>$processed = $k-&gt;get($raw_japanese);</dt> 
<dd>&quot;do_kakasi&quot; ¤Ø¤ÎOOP¥¤¥ó¥¿¡¼¥Õ¥§¥¤¥¹¡£°Ê²¼¤ÎÆó¤Ä¤Î¥³¡¼¥É¤ÏÅù²Á¤Ç¤¹¡£  <pre>  # Functional
  getopt_argv('-w'); $processed = do_kakasi($raw_japanese);
  # OOP
  $k-&gt;set('-w')-&gt;get($raw_japanese);
    </pre> </dd>
</dl> <h2>Perl 5.8 Features</h2>
<p>Perl 5.8 ¤Ç¡¢Ê¸»ú¥³¡¼¥ÉÊÑ´¹¤ÎÉ¸½àÅª¤ÊÏÈÁÈ¤ß¤¬Encode¥â¥¸¥å¡¼¥ë¤Ë¤è¤Ã ¤ÆÄó¶¡¤µ¤ì¤Þ¤·¤¿¡£ËÜ¥â¥¸¥å¡¼¥ë¤Ï perl 5.8 °Ê¹ß¤Ë¤Æ¤³¤Îµ¡Ç½¤òÍøÍÑ¤¹¤ë¤è ¤¦¤Ë¤Ê¤Ã¤Æ¤¤¤Þ¤¹¡£</p>
<p>&quot;$k-&gt;set($args ...)&quot;¤Ø¤Î°ú¿ô¤Ë¡¢&quot;-i<i>encoding</i>&quot; ¤ª¤è¤Ó &quot;-o<i>encoding</i>&quot;¡¡¤¬´Þ¤Þ¤ì¤ë¾ì¹ç¡¢Ê¸»ú¥³¡¼¥ÉÊÑ´¹¤ÏEncode¤¬¹Ô¤¤¤Þ¤¹¡£ °ú¿ô¤Ë¤Ïkakasi¤¬¥µ¥Ý¡¼¥È¤·¤Æ¤¤¤ë¤â¤Î°Ê³°¤Ë¤â¡¢Encode¤¬¥µ¥Ý¡¼¥È¤·¤Æ ¤¤¤ë¤â¤Î¤ÏÁ´¤Æ»È¤¨¤Þ¤¹¡£ Îã¤¨¤Ð¡¢</p>

<pre>  $result = $k-&gt;set(qw/-iutf8 -outf8 -w/)-&gt;get($utf8);
</pre>
<p>¤Ï°Ê²¼¤È¤Û¤ÜÆ±µÁ¤Ç¤¹¡£</p>

<pre>  $euc = encode('eucjp' =&gt; $utf8);
  getopt_argv('-w');
  $tmp = do_kakasi($euc);
  $result = decode('eucjp' =&gt; $tmp);
</pre>
<p>&quot;-outf8&quot;,¤¬´Þ¤Þ¤ì¤Æ¤¤¤ë¾ì¹ç¤Ï¡¢ &quot;$k-&gt;get&quot; ¤Ïutf8¥Õ¥é¥°ÉÕ¤¤ÎÊ¸»ú Îó¤òÊÖ¤·¤Þ¤¹¡£</p>
<p>¤³¤ì¤é¤Îµ¡Ç½¤Ï¡¢ $Text::Kakasi::HAS_ENCODE¤Ë0¤òÀßÄê¤¹¤ë¤³¤È¤ÇÍøÍÑ¤· ¤Ê¤¤¤è¤¦¤Ë¤¹¤ë¤³¤È¤â²ÄÇ½¤Ç¤¹¡£ÄÌ¾ïÊÑ¿ô¤Ï¡¢ËÜ¥â¥¸¥å¡¼¥ë¤òuse¤·¤¿ºÝ¤Ë¼« Æ°Åª¤ËÀßÄê¤µ¤ì¤Þ¤¹¡£</p> <h2>SEE ALSO</h2>
<p><b>kakasi</b>(1), &lt;http://kakasi.namazu.org/&gt;,Encode,perlunicode</p> <h2>COPYRIGHT</h2>
<pre>  (C) 1998, 1999, 2000 NOKUBI Takatsugu &lt;knok@daionet.gr.jp&gt;
  (C) 2003 Dan Kogai &lt;dankogai@dan.co.jp&gt;
</pre>
<p>There is no warranty for this free software. Anyone can modify and/or redistribute this module under GNU GENERAL PUBLIC LICENSE. See COPYING file that is included in the archive for more details.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 7:</dt> 
<dd>Non-ASCII character seen before =encoding in 'ÆüËÜ¸ì¥É¥¥å¥á¥ó¥È'. Assuming CP1252</dd>
</dl>
