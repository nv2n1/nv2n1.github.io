---
title: "Jcode::Nihongo(3)"
name: "jcode-nihongo"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jcode-nihongo/"
description: "Jcode::Nihongo"
---

<h2>名前</h2>
<p>Jcode - 日本語文字集合ハンドラ</p> <h2>概要</h2>
<pre> use Jcode;
 # 
 # 古式ゆかしく
 Jcode::convert($str, $ocode, $icode, &quot;z&quot;);
 # もしくはオブジェクト指向で！
 print Jcode-&gt;new($str)-&gt;h2z-&gt;tr($from, $to)-&gt;utf8;
</pre> <h2>説明</h2>
<p>Jcode.pmはオブジェクト的なアプローチと従来からのアプローチの両方を サポートしています。オブジェクト的なアプローチを使えばこんな感じで；</p>

<pre>  $iso_2022_jp = Jcode-&gt;new($str)-&gt;h2z-&gt;jis;
</pre>
<p>こちらよりエレガントでしょう：</p>

<pre>  $iso_2022_jp = $str;
  &amp;jcode::convert(\$iso_2022_jp, 'jis', &amp;jcode::getcode(\$str), &quot;z&quot;);
</pre>
<p>オブジェクトに馴染みの無い人のために、Jcode.pmはまだgetcode()と convert()をサポートしています。</p>
<p>Perlのバージョンが5.8.1以上なら、Jcodeは、Perl 5.8以降の標準的な文字集合 ハンドラモジュールであるEncodeのラッパーとして振る舞います。</p> <h2>メソッド</h2>
<p>特に言及しない限り、ここで挙げるメソッドは全てJcodeオブジェクトを返します。</p> <h3>コンストラクタ</h3>
<dl> 
<dt>$j = Jcode-&gt;new($str [, $icode])</dt> 
<dd>$strからJcodeオブジェクト$jを生成します。明示的に$icodeをセットしなければ、 入力コードは自動的に判定されます。利用可能な文字集合については、下の getcodeを参照してください。 <p>Perl 5.8.1以降では、$icodeにはEncodeが理解できる <i>どんなエンコーディング名</i>も使えます。</p>  <pre>  $j = Jcode-&gt;new($european, 'iso-latin1');
    </pre> <p>オブジェクトを文字列化すると、EUCに変換された文字列が返ります。ですから &quot;print $j-&gt;euc&quot;とする代わりに、&quot;print $j&quot;とできます。</p> </dd>
</dl> <dl> 
<dt>リファレンス渡し</dt> 
<dd>スカラー値の代わりに、以下のようにリファレンスを渡せます。  <pre> Jcode-&gt;new(\$str);
    </pre> <p>これはほんの少し時間を節約します。その代償として、$strの値そのものが 変換されます（ある意味、$strはjcodeオブジェクトに&quot;tieされる&quot;のです）。</p> </dd>
</dl> 
<dl> 
<dt>$j-&gt;set($str [, $icode])</dt> 
<dd>$jの内部文字列に$strをセットします。繰り返しJcodeオブジェクトを使うときに 便利です（オブジェクトを生成する時間とメモリの節約になります）。  <pre> # mailboxをSJIS形式に変換
 my $jconv = new Jcode;
 $/ = 00;
 while(&lt;&gt;){
     print $jconv-&gt;set(\$_)-&gt;mime_decode-&gt;sjis;
 }
    </pre> </dd> 
<dt>$j-&gt;append($str [, $icode]);</dt> 
<dd>$jの内部文字列に$strを加えます。</dd> 
<dt>$j = jcode($str [, $icode]);</dt> 
<dd>Jcode-&gt;<b>new()</b> の短縮形。以下のようにできます；  <pre> $sjis = jcode($str)-&gt;sjis;
    </pre> </dd>
</dl> <h3>文字列のエンコード</h3>
<p>一般に、$j-&gt;<i>encoded</i>とすることで<i>encoded</i>に変換された文字列を得ます。</p>
<dl> 
<dt>$sjis = $j-&gt;sjis</dt> 
 
<dt>$euc = $j-&gt;euc</dt> 
 
<dt>$jis = $j-&gt;jis</dt> 
 
<dt>$sjis = $j-&gt;sjis</dt> 
 
<dt>$ucs2 = $j-&gt;ucs2</dt> 
 
<dt>$utf8 = $j-&gt;utf8</dt> 
<dd>自明でしょう。 WYCIWYG = What you code is what you get :)</dd> 
<dt>$iso_2022_jp = $j-&gt;iso_2022_jp</dt> 
<dd>&quot;$j-&gt;h2z-&gt;jis&quot;と同じです。 半角カナは強制的に全角に変換されます。 <p>Perl 5.8.1以降では、Encodeがサポートするどんなエンコーディング名と エイリアスでも利用できます。例えば：</p>  <pre>  $european = $j-&gt;iso_latin1; # メソッド名用に'-'は'_'に置き換えます
    </pre> <p><b>参考</b>：Encode::Encoderがこれと同じ小技を使っています。</p> </dd>
</dl> <dl> 
<dt>$j-&gt;fallback($fallback)</dt> 
<dd>Perl 5.8.1以降では、Jcodeは内部の文字列をUTF-8で保持します。 <i>-&gt;encoding</i>にマップできない文字は'?'に置き換えられますが、 これはEncodeでの標準動作です。  <pre>  my $unistr = &quot;\x{262f}&quot;; # 陰陽マーク
  my $j = jcode($unistr);  # $j-&gt;euc の結果は '?' に
    </pre> <p>この振る舞いは、Encode同様、フォールバックを指定することで変更できます。 値はEncodeのものと一緒です。便宜のため、&quot;Jcode::FB_PERLQQ&quot;、 &quot;Jcode::FB_XMLCREF&quot;、&quot;Jcode::FB_HTMLCREF&quot;がEncodeのそれらへの エイリアスになっています。</p>  <pre>  print $j-&gt;fallback(Jcode::FB_PERLQQ)-&gt;euc;   # '\x{262f}'
  print $j-&gt;fallback(Jcode::FB_XMLCREF)-&gt;euc;  # '&amp;#x262f;'
  print $j-&gt;fallback(Jcode::FB_HTMLCREF)-&gt;euc; # '&amp;#9775;'
    </pre> <p>グローバル変数$Jcode::FALLBACKにデフォルトのフォールバックが保持 されていますので、この値を代入することでオーバーライドできます。</p>  <pre>  $Jcode::FALLBACK = Jcode::FB_PERLQQ; # デフォルトのフォールバックスキーマを設定
    </pre> </dd>
</dl> 
<dl> 
<dt>[@lines =] $jcode-&gt;jfold([$width, $newline_str, $kref])</dt> 
<dd>$width（デフォルト：72）毎にjcode文字列内の行を折り返します。 $widthは”半角”文字の数です。全角文字は2文字としてカウントします。 <p>$newline_str（デフォルトは&quot;\n&quot;）で指定された改行文字が加わります。 折り返された全行をリストで返します。</p> <p>Perl 5.8.1以降は3番目の引数$krefにEUCの文字列の配列リファレンスを 渡すことで、簡易的な行頭禁則処理（ぶら下がり）を行えます。</p> </dd> 
<dt>$length = $jcode-&gt;<b>jlength()</b>;</dt> 
<dd>バイト長ではなく、全角文字も一文字として数えた場合の文字数を返します。</dd>
</dl> <h3>MIME::Base64を使うメソッド</h3>
<p>下記のメソッドを使うには、MIME::Base64が必要です。インストールは単純に</p>

<pre>   perl -MCPAN -e 'CPAN::Shell-&gt;install(&quot;MIME::Base64&quot;)'
</pre>
<p>とします。お使いのPerlが5.6以降であるなら、MIME::Base64は バンドルされているので、インストールの必要はありません。</p>
<dl> 
<dt>$mime_header = $j-&gt;mime_encode([$lf, $bpl])</dt> 
<dd>$strをRFC1522にあるMIME-Headerに変換します。$lfを指定すると、 行の折り返しに$lfが使われます（デフォルト：\n）。 $bplを指定すると、折り返すバイト数に$bplが使われます（デフォルト：76； この数値は76以下でなければなりません）。 <p>Perl 5.8.1以降では、以下のようにしてもMIME Headerエンコードができます：</p>  <pre>  $mime_header = $j-&gt;MIME_Header;
    </pre> <p>この場合$mime_headerの戻り値はMIME-B-encoded UTF-8になります。 一方、&quot;$j-&gt;mime_encode()&quot;はMIME-B-encoded ISO-2022-JPを返します。 最近のほとんどのメーラーはどちらもサポートしています。</p> </dd> 
<dt>$j-&gt;mime_decode;</dt> 
<dd>Jcodeオブジェクトの内部文字列をMIME-Headerデコードします。Perl 5.8.1 以降なら、以下のようにして同じことができます：  <pre>  Jcode-&gt;new($str, 'MIME-Header');
    </pre> <p>こちらの場合、ISO-2022-JPだけではなくUTF-8などにも対応しており、 さらにMIME B EncodingのみならずMIME Q Encodingにも対応している ので、Perl 5.8.1以降であればこちらを使うべきでしょう。</p> </dd>
</dl> <h3>半角 ←→ 全角</h3>
<dl> 
<dt>$j-&gt;h2z([$keep_dakuten])</dt> 
<dd>X201カナ（半角）をX208カナ（全角）に変換します。 $keep_dakutenに真値をセットすると、濁点をそのままにします (これはつまり、「カ＋゛」は「ガ」に変換されずにそのまま になるということです) <p>$j-&gt;nmatchを通じてマッチした数を取得できます。</p> </dd> 
<dt>$j-&gt;z2h</dt> 
<dd>X208カナ（全角）をX201カナ（半角）に変換します。 <p>$j-&gt;nmatchを通じてマッチした数を取得できます。</p> </dd>
</dl> <h3>正規表現エミュレータ</h3>
<p>&quot;-&gt;m()&quot;と&quot;-&gt;s()&quot;を使うには、Perl 5.8.1以降が 必要です。</p>
<dl> 
<dt>$j-&gt;tr($from, $to, $opt);</dt> 
<dd>Jcodeオブジェクトに&quot;tr/$from/$to/&quot;を適用します。$fromと$toは EUC-JPの文字列です。Perl 5.8.1以降では、flag付きのUTF-8文字列 も受け付けます。 <p>$optをセットすると、&quot;tr/$from/$to/$opt&quot;が適用されます。$optは 'c'、'd'あるいはそれらの組み合わせでなければなりません。</p> <p>$j-&gt;nmatchを通じてマッチした数を取得できます。</p> <p>Perl 5.8.1以降では、trの形式に誤りのあった場合に-&gt;error_trを通じて、 $@を取得できます。</p> <p>以下のメソッドはPerl 5.8.1以降でのみ利用可能です。</p> </dd> 
<dt>$j-&gt;s($patter, $replace, $opt);</dt> 
<dd>個々に&quot;s/$pattern/$replace/$opt&quot;を適用します。$optは正規表現オプションと 同じです。正規表現のオプションについてはperlreを参照ください。 <p>&quot;$j-&gt;tr()&quot;、&quot;$j-&gt;s()&quot;はそのオブジェクト自身を返すので、 以下のように操作を連結できます。</p>  <pre>  $j-&gt;tr(&quot;A-Z&quot;, &quot;a-z&quot;)-&gt;s(&quot;foo&quot;, &quot;bar&quot;);
    </pre> </dd> 
<dt>[@match = ] $j-&gt;m($pattern, $opt);</dt> 
<dd>&quot;m/$patter/$opt&quot;を適用します。このメソッドは”オブジェクトを返さない” ので、&quot;$j-&gt;s()&quot;のようにメソッドを連結できないことに注意してください。 <p>正規表現の形式に誤りのあった場合、-&gt;error_m、-&gt;error_sを通じて $@を取得できます。</p> </dd>
</dl> <h3>インスタンス変数</h3>
<p>もしJcodeオブジェクトのインスタンス変数にアクセスしたいなら、直接それら にアクセスするのではなく、アクセスメソッドを利用しましょう（これぞOOP です）。</p>
<p>参考までに、Jcodeは（一般的な方法である）ハッシュリファレンスの代わりに、 配列リファレンスを使うことで、スピードを最適化しています（実際のところ、 アクセスメソッドを使う限りこのことを知る必要はありません； もう一度 いいますが、これはOOPなのです）。</p>
<p>Perl 5.8.1以降では、ハッシュリファレンスを使うように変更されました。 これにより、Jcodeの拡張はものすごく簡単になります。</p>
<dl> 
<dt>$j-&gt;r_str</dt> 
<dd>EUC文字列へのリファレンス。 <p>Perl 5.8.1以降ではUTF-8フラグの立ったUTF-8文字列へのリファレンスです。</p> </dd> 
<dt>$j-&gt;icode</dt> 
<dd>直近の操作における入力文字コード。</dd> 
<dt>$j-&gt;nmatch</dt> 
<dd>マッチした数（$j-&gt;tr等を使ったとき）。</dd>
</dl> <h2>サブルーチン</h2>
<dl> 
<dt>($code, [$nmatch]) = getcode($str)</dt> 
<dd>$strの文字コードを返します。返るコードは以下の通りです。  <pre> ascii   Ascii （日本語コードを含まない）
 binary  Binary （テキストファイルではない）
 euc     EUC-JP
 sjis    SHIFT_JIS
 jis     JIS (ISO-2022-JP)
 ucs2    UCS2 (Raw Unicode)
 utf8    UTF8
    </pre> <p>スカラーコンテキストの代わりに配列コンテキストを使うと、何文字分の コードが見つかったのかも返します。上の方で述べたように、$strは\$str でも構いません。</p> <p><b>jcode.pl 利用者の方へ：</b> この関数はjcode::<b>getcode()</b>と100%上位互換が あります。――まあ、ほぼ100%；</p>  <pre> * 戻り値が配列のとき、その順番は逆となります；
   jcode::getcode()は$nmatchを最初に返します。
 * jcode::getcode()は、EUC文字とSJIS文字の数が等しいとき、'undef'を
   返します。 Jcode::getcode()はEUCを返します。これはJcode.pmには
   中間がないためです。
    </pre> </dd> 
<dt>Jcode::convert($str, [$ocode, $icode, $opt])</dt> 
<dd>$strを$ocodeで指定した文字コードに変換します。$icodeも指定すると、 入力文字列をgetcode()でチェックする代わりに、$icodeと仮定します。 上の方で述べたように、$strは\$strでも構いません。 <p><b>jcode.pl 利用者の方へ：</b> この関数はjcode::<b>convert()</b>と100%上位互換が あります！</p> </dd>
</dl> <h2>バグ</h2>
<p>Perlが5.8.1以降の場合、JcodeはEncodeのラッパーとして振る舞います。 つまり、JcodeはEncode内のバグの影響を受けます。</p> <h2>謝辞</h2>
<p>このパッケージは、動機、デザインそしてコードの多くの点で、 歌代 和正 &lt;utashiro@iij.ad.jp&gt;氏のPerl4ライブラリjcode.plに負っています。</p>
<p>大崎 博基 &lt;ohzaki@iod.ricoh.co.jp&gt;氏は、開発の非常に初期の段階から 正規表現を磨きあげる手助けをしてくれました。</p>
<p>makamaka@donzoko.net の JEncode には、JcodeとEncodeをどう融合させれば いいか大変大きな啓示を受けました。また、本日本語マニュアルも寄贈して いただきました。</p>
<p>そしてJcode ML &lt;jcode5@ring.gr.jp&gt;の皆さん。この方達なしには、 ここまで完成しなかったことでしょう。</p> <h2>参考</h2>
<p>Encode</p>
<p>&lt;http://www.iana.org/assignments/character-sets&gt;</p> <h2>著作権</h2>
<p>Copyright 1999-2005 Dan Kogai &lt;dankogai@dan.co.jp&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
