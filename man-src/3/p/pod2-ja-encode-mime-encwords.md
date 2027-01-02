---
title: "POD2::JA::Encode::MIME::EncWords(3)"
name: "pod2-ja-encode-mime-encwords"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-encode-mime-encwords/"
description: "Encode::MIME::EncWords~[ja] – MIME の「B」・「Q」ヘッダエンコーディング (代替案)"
---

<p>Encode::MIME::EncWords~[ja] – MIME の「B」・「Q」ヘッダエンコーディング (代替案)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::MIME::EncWords;
    use Encode qw/encode decode/;
    
    # ヘッダデコードする。
    $utf8   = decode('MIME-EncWords', $header);
    
    # 初期のキャラクタセット (UTF-8) でヘッダエンコードする。
    $header = encode('MIME-EncWords', $utf8);
    
    # ほかのキャラクタセットでヘッダエンコードする。
    Encode::MIME::EncWords-&gt;config(Charset =&gt; 'GB2312');
    $header = encode('MIME-EncWords', $utf8);</code></pre><h2>ABSTRACT</h2>
<p>このモジュールは、RFC 2047 に述べる MIME のヘッダエンコーディングを実装している。 エンコーディングの名前には、みっつの変種と、 キャラクタセットに特化したひとつの簡易版がある。</p>

<pre>  エンコーディング名         encode() の結果        備考
  ------------------------------------------------------------------
  MIME-EncWords              (B と Q を自動判別)
  MIME-EncWords-B            =?XXXX?B?...?=         初期値は UTF-8。
  MIME-EncWords-Q            =?XXXX?Q?...?=                ,,
  MIME-EncWords-ISO_2022_JP  =?ISO-2022-JP?B?...?=
</pre>
<p><b>decode()</b> の結果は、どのエンコーディングでも同じになる。</p> <h2>DESCRIPTION</h2>
<p>このモジュールは、Encode::MIME::Header コアモジュールが提供する &quot;MIME-*&quot; エンコーディングの代替となることを意図している。 このモジュールの使いかたをよく知るためには、Encode を参照してほしい。</p> <h3>モジュール独自の機能</h3>
<dl> 
<dt>config(KEY =&gt; VALUE, ...);</dt> 
<dd><i>クラスメソッド。</i> KEY =&gt; VALUE の対でオプションを設定する。 次のオプションが使える。</dd>
</dl> <dl> 
<dt>Charset</dt> 
<dd>[encode] データ要素を変換するのに使うキャラクタセット。 初期値は &quot;UTF-8&quot;。 &quot;MIME-EncWords-ISO_2022_JP&quot; では &quot;ISO-2022-JP&quot; に固定。</dd> 
<dt>Detect7bit</dt> 
<dd>[decode/encode] エンコードされていない部分の 7 ビットキャラクタセットを判別しようとする。 初期値は &quot;YES&quot;。</dd> 
<dt>Field</dt> 
<dd>[encode] ヘッダフィールドの名前。エンコードされた結果の最初の行で、 これの長さが考慮される。 初期値は &quot;undef&quot;。</dd> 
<dt>Mapping</dt> 
<dd>[decode/encode] キャラクタセットの名前に対して実際に使うマッピングを指定する。 初期値は &quot;EXTENDED&quot;。</dd> 
<dt>MaxLineLen</dt> 
<dd>[encode] 行の最大長 (改行を除く)。 初期値は 76。</dd> 
<dt>Minimal</dt> 
<dd>[encode] エンコーディングを最小限にするか否か。 初期値は &quot;YES&quot;。</dd>
</dl> <p>オプションの詳細については MIME::EncWords~[ja] を参照。</p> <h2>CAVEAT</h2>
<ul> <li>MIME ヘッダエンコーディング用のエンコーディングモジュールは、 こみいったヘッダフィールドを簡単に作り出したり、 そこから望みの要素を取り出したりできる打ち出の小槌ではない。 <p>アドレスヘッダフィールド (To:、From: など) をデコードするには、 まず mailbox-list を分解する。 そして、個々の要素をエンコーディングモジュールでデコードする。 これをエンコードするには、 今度は個々の要素をエンコーディングモジュールでエンコードする。 そして、エンコードした要素から mailbox-list を組み立てる。 mailbox-list の組み立てや分解には、Mail::Address のようなモジュールが使えるだろう。</p> </li> <li>行を LF (&quot;\n&quot;) で区切る。 RFC5322 は、インターネットのメッセージでは行を CRLF (&quot;\r\n&quot;) で区切るとしている。</li>
</ul> <h2>BUGS</h2>
<p>バグやバグのような動作は開発者に知らせてください。</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MIME-EncWords&gt;.</p> <h2>VERSION</h2>
<p>$VERSION 変数を参照してほしい。</p>
<p><b>これは実験的なリリースである</b>。仕様は近い将来、変わるかもしれない。</p>
<p>このパッケージの開発版が次の場所にある。 &lt;http://hatuka.nezumi.nu/repos/MIME-EncWords/&gt;。</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::MIME::Header, MIME::EncWords~[ja].</p>
<p>RFC 2047 <i>MIME (Multipurpose Internet Mail Extensions) Part Three:</i> <i>Message Header Extensions for Non-ASCII Text</i>.</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Hatuka*nezumi - IKEDA Soji.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
