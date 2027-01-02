---
title: "POD2::JA::MIME::EncWords(3)"
name: "pod2-ja-mime-encwords"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-mime-encwords/"
description: "MIME::EncWords~[ja] – RFC 2047 encoded-word 関連 (改良版)"
---

<p>MIME::EncWords~[ja] – RFC 2047 encoded-word 関連 (改良版)</p> <h2>SYNOPSIS</h2>
<p>MIME::EncWords は、RFC 2047 (旧 RFC 1522) の仕様により適合することをめざした MIME::Words の別実装です。 加えて、いくらかの改良がなされています。 以下の梗概と説明は、もとの MIME::Words から採ったものに、 改良点の説明 (**) および変更点の説明と明確化 (*) を加えたものです。</p><p>読み進める前に、MIME::Tools を見るべきだ。そうして、 あなたの成し遂げようとしていることのどこでこのモジュールを使うのかを、 理解してほしい。 いますぐ。待ってるから。</p><p>いいかな。はじめるよ...</p><pre><code>    use MIME::EncWords qw(:all);
    ### 文字列を、キャラクタセットは無視してデコードした文字列にする:
    $decoded = decode_mimewords(
          'To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;',
          );
    ### 文字列を、デコードされた [DATA,CHARSET] の対の配列にする:
    @decoded = decode_mimewords(
          'To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;',
          );
    ### 単一の「安全でない語」をエンコードする:
    $encoded = encode_mimeword("\xABFran\xE7ois\xBB");
    ### 文字列を、「安全でない語」を探しながらエンコードする:
    $encoded = encode_mimewords("Me and \xABFran\xE7ois\xBB in town");</code></pre><h2>DESCRIPTION</h2>
<p>合衆国の諸君。このモジュールでいったい何をやらかそうというのか、 わからないかもしれないね。欧州、ロシア等の諸君なら、わかるだろう。&quot;(:-)&quot;。</p>
<p>たとえば、これは有効な MIME ヘッダだ:</p>

<pre>      From: =?US-ASCII?Q?Keith_Moore?= &lt;moore@cs.utk.edu&gt;
      To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;
      CC: =?ISO-8859-1?Q?Andr=E9_?= Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
      Subject: =?ISO-8859-1?B?SWYgeW91IGNhbiByZWFkIHRoaXMgeW8=?=
       =?ISO-8859-2?B?dSB1bmRlcnN0YW5kIHRoZSBleGFtcGxlLg==?=
       =?US-ASCII?Q?.._cool!?=
</pre>
<p>これらのフィールドは、だいたいつぎのようにデコードできる:</p>

<pre>      From: Keith Moore &lt;moore@cs.utk.edu&gt;
      To: Keld Jørn Simonsen &lt;keld@dkuug.dk&gt;
      CC: André  Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
      Subject: If you can read this you understand the example... cool!
</pre>
<p><b>追補</b>: 合衆国、欧州の諸君。 このモジュールでいったいなにをやらかそうというのか、 わからないかもしれないね。東アジア等の諸君なら、わかるだろう。 &quot;(^_^)&quot;.</p>
<p>たとえば、これは有効な MIME ヘッダだ:</p>

<pre>      Subject: =?EUC-KR?B?sNTAuLinKGxhemluZXNzKSwgwvzB9ri7seIoaW1w?=
       =?EUC-KR?B?YXRpZW5jZSksILGzuLgoaHVicmlzKQ==?=
</pre>
<p>これらのフィールドは、だいたいつぎのようにデコードできる:</p>

<pre>      Subject: 게으름(laziness), 참지말기(impatience), 교만(hubris)
</pre> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>decode_mimewords ENCODED, [OPTS...]</dt> 
<dd><i>関数</i>。 文字列から RFC 2047 スタイルの &quot;Q&quot; エンコーディング (quoted-printable の一種) や &quot;B&quot; エンコーディング (base64) を探し、それをデコードする。 <p><b>配列コンテクストでは</b>、文字列 ENCODED をデコードした &quot;[DATA, CHARSET]&quot; の対に分割し、そのリストを返す。 エンコードされていなかったデータは 1 要素の配列 &quot;[DATA]&quot; で返す (CHARSET は実質的に &quot;undef&quot;)。</p>  <pre>    $enc = '=?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;';
    foreach (decode_mimewords($enc)) {
        print &quot;&quot;, ($_[1] || 'US-ASCII'), &quot;: &quot;, $_[0], &quot;\n&quot;;
    }
    </pre> <p><b>**</b> ただし、隣り合う「encoded-word」を、キャラクタセットがおなじなら連結する。 これは、マルチバイト列を安全に扱えるようにするためである。</p> <p><b>**</b> RFC2231 第 5 節で定義している言語情報があれば、第 3 の要素として追加する。</p> <p><b>*</b> エンコードされていなかったデータの両端の空白文字は取り去らない。 これは、MIME::Words との互換性を保つためである。</p> <p><b>スカラコンテクストでは</b>、上記のリストの DATA 要素をすべて連結し、 それを返す。<i>注意: 情報の損失がある</i>ので、 望んだ結果が得られ<i>ない</i>かもしれない。 だが、文字列 ENCODED のすべての文字のキャラクタセットが同一だとわかっているのなら、 これは役に立つこともある。 (これを使う前に、&quot;unmime&quot; in MIME::WordDecoder を見てほしい。 これが望みのものかもしれない。) <b>**</b> 下記の &quot;Charset&quot; も参照。</p> <p>構文エラーが発生すると、$@ にエラーの説明をセットするが、 解析はできるかぎり (ヘッダのデコードで得られた<i>なにか</i>を返すために) 続行する。 エラーが見つからなければ、$@ は偽となる。</p> <p><b>*</b> 「encoded-word」が壊れているときは、エンコードしたままのものを返す。 この場合、$@ をセットする。</p> <p>ENCODED に引き続く引数は、ハッシュによるオプションの定義とみなす。 <b>**</b> Unicode/マルチバイト文字対応が有効になっていないとき (&quot;USE_ENCODE&quot; in MIME::Charset 参照) は、 以下のオプションはなんの効果も持たない。</p> </dd>
</dl> <dl> 
<dt>Charset <b>**</b></dt> 
<dd>スカラコンテクストで、DATA 要素をこの名前のキャラクタセットで変換する。 このオプションに特殊値 &quot;_UNICODE_&quot; を指定すると、 返す値は Unicode 文字列となる。 <p><b>Note</b>: この仕様は、<i>&quot;_UNICODE_&quot;</i><i> を指定したとき以外は</i>、 やはり情報の損失がある。</p> </dd> 
<dt>Detect7bit <b>**</b></dt> 
<dd>エンコードされていなかった部分の 7 ビットキャラクタセットを判別しようとする。 初期値は &quot;YES&quot;。</dd> 
<dt>Mapping <b>**</b></dt> 
<dd>スカラコンテクストで、 キャラクタセットの名前に対して実際に使うマッピングを指定する。 &quot;EXTENDED&quot; は拡張マッピングを使う。 &quot;STANDARD&quot; は標準化されている厳密なマッピングを使う。 初期値は &quot;EXTENDED&quot;。</dd>
</dl> 
<dl> 
<dt>encode_mimeword RAW, [ENCODING], [CHARSET]</dt> 
<dd><i>関数</i>。 「安全でない」文字のある単一の「語」RAW をエンコードする。 「語」全体がエンコードされる。  <pre>    ### &quot;«François»&quot; をエンコードする:
    $encoded = encode_mimeword(&quot;\xABFran\xE7ois\xBB&quot;);
    </pre> <p>エンコーディング ENCODING を指定できる (&quot;Q&quot; または &quot;B&quot;)。 初期値は &quot;Q&quot;。 <b>**</b> さらに、「特殊」な値も指定できる。 &quot;S&quot; は &quot;Q&quot; と &quot;B&quot; のうち短くなるほうを選ぶ。</p> <p>キャラクタセット CHARSET を指定できる。初期値は &quot;iso-8859-1&quot;。</p> <p><b>*</b> &quot;Q&quot; エンコーディングでは、空白を ``_'' でエスケープする。</p> </dd> 
<dt>encode_mimewords RAW, [OPTS]</dt> 
<dd><i>関数</i>。 文字列 RAW から、「安全でない」文字の列を見つけてエンコードしようとする。  <pre>    ### 「安全でない語」のある文字列をエンコードする:
    $encoded = encode_mimewords(&quot;Me and \xABFran\xE7ois\xBB&quot;);
    </pre> <p>エンコードした文字列を返す。</p> <p><b>**</b> RAW は Unicode でもよい。ただし Unicode/マルチバイト対応が有効な場合 (&quot;USE_ENCODE&quot; in MIME::Charset 参照)。 さらに RAW は、&quot;decode_mimewords&quot; が配列コンテクストで返すものへの参照でもよい。 後の場合は、&quot;Charset&quot; オプション (下記参照) が適宜上書きされる (下の注も参照)。</p> <p><b>Note</b>: <b>*</b> RAW が配列への参照であるときは、 隣り合う「encoded-word」 (つまり、ASCII 以外のキャラクタセット要素のある要素) を連結する。その上で、マルチバイト文字の文字境界を考慮しながら (ただしこれは Unicode/マルチバイト対応が有効なときだけ)、分割する。 エンコードしないデータ部分は両端に空白文字が必要。 そうしなければ隣り合う「encoded-word」に併合されてしまう。</p> <p>RAW に引き続く引数は、ハッシュによるオプションの定義とみなす:</p> </dd>
</dl> <dl> 
<dt>Charset</dt> 
<dd>「安全でない」ものはこのキャラクタセットでエンコードする。 初期値は 'ISO-8859-1' (別名 &quot;Latin-1&quot;)。</dd> 
<dt>Detect7bit <b>**</b></dt> 
<dd>&quot;Encoding&quot; オプション (下記参照) が &quot;a&quot; に指定してあって &quot;Charset&quot; オプションが不明なら、 RAW 文字列の 7 ビットキャラクタセットを判別しようとする。 初期値は &quot;YES&quot;。 Unicode/マルチバイト文字対応が有効になっていないとき (&quot;USE_ENCODE&quot; in MIME::Charset 参照) は、 このオプションはなんの効果も持たない。</dd> 
<dt>Encoding</dt> 
<dd>使用するエンコーディング。&quot;q&quot; または &quot;b&quot;。 <b>**</b> 「特殊」な値も指定できる。&quot;a&quot; は推奨されるエンコーディングを自動選択する (キャラクタセットに別のものが推奨されるときはキャラクタセット変換も行う。 MIME::Charset~[ja] 参照)。 &quot;s&quot; は &quot;q&quot; と &quot;b&quot; のうち短くなるほうを選ぶ。 <b>Note</b>: <b>*</b> リリース 1.005 で、初期値が &quot;q&quot; (MIME::Words での初期値) から &quot;a&quot; に変わった。</dd> 
<dt>Field</dt> 
<dd>この文字列を使うメールフィールドの名前。 <b>**</b> ヘッダをエンコードする際には、最初の行でメールフィールド名の長さを考慮する。</dd> 
<dt>Folding <b>**</b></dt> 
<dd>エンコードする行を「行折り」する文字の列。初期値は &quot;\n&quot;。 空文字列 &quot;&quot; を指定すると、行長 (下記 &quot;MaxLineLen&quot; 参照) を超える「encoded-word」を SPACE で分割するだけ。 <p><b>Note</b>: <b>*</b> RFC 5322 (旧 RFC 2822) には、インターネットのメッセージでは行を CRLF (&quot;\r\n&quot;) で区切ると明記してあるが、 このモジュールでは後方互換性を保つために LF (&quot;\n&quot;) を初期値としてきた。 初期値を使っている場合、 エンコードしたヘッダをセッションへと放つ前に、 改行文字の変換が必要になることもある。</p> </dd> 
<dt>Mapping <b>**</b></dt> 
<dd>キャラクタセットの名前に対して実際に使うマッピングを指定する。 &quot;EXTENDED&quot; は拡張マッピングを使う。 &quot;STANDARD&quot; は標準化されている厳密なマッピングを使う。 初期値は &quot;EXTENDED&quot;。 Unicode/マルチバイト文字対応が有効になっていないとき (&quot;USE_ENCODE&quot; in MIME::Charset 参照) は、 このオプションはなんの効果も持たない。</dd> 
<dt>MaxLineLen <b>**</b></dt> 
<dd>行の最大長 (改行を除く)。 初期値は 76。 負の値は行長無制限を意味する (リリース 1.012.3 以降)。</dd> 
<dt>Minimal <b>**</b></dt> 
<dd>エンコードするテキストの中の自然な語分離子 (要するに空白文字) に注意を払う。 &quot;NO&quot; を指定すると、 このモジュールは空白文字を考慮せずにテキスト全体をエンコード (エンコードが必要なら) し、行長を超える「encoded-word」は単にその長さによって分割される。 初期値は &quot;YES&quot; で、最小限の部分だけエンコードする。 &quot;DISPNAME&quot; を指定すると、RFC5322 (旧 RFC2822、RFC822) のアドレス仕様 (3.4節) で述べている特殊文字を含む部分もエンコードする。 これはアドレスフィールド中の display-name をエンコードする際に有用である。 <p><b>Note</b>: リリース 0.040 で、初期値が &quot;YES&quot; に変わった。 MIME::Words との互換性を保つためである。 それ以前のリリースでは、このオプションは &quot;NO&quot; 固定であった。</p> <p><b>Note</b>: &quot;DISPNAME&quot; はリリース 1.012 で導入された。</p> </dd> 
<dt>Replacement <b>**</b></dt> 
<dd>&quot;エラー処理&quot; in MIME::Charset~[ja] 参照。</dd>
</dl>  <h3>設定ファイル <b>**</b></h3>
<p>&quot;decode_mimewords&quot; ('Charset' オプションを除く) および &quot;encode_mimewords&quot; のオプション引数の組み込み初期値は、 設定ファイルで上書きできる。 <i>MIME/Charset/Defaults.pm</i> と <i>MIME/EncWords/Defaults.pm</i>。 詳細は <i>MIME/EncWords/Defaults.pm.sample</i> を読んでほしい。</p> <h2>VERSION</h2>
<p>$VERSION 変数を参照してほしい。</p>
<p>このモジュールの開発版が &lt;http://hatuka.nezumi.nu/repos/MIME-EncWords/&gt; にある。</p> <h2>SEE ALSO</h2>
<p>MIME::Charset~[ja], MIME::Tools</p> <h2>AUTHORS</h2>
<p><b>decode_mimewords()</b> 関数の元の版は MIME::Words モジュールから引き継いだもので、著者は以下のとおり: <br/> Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). <br/> David F. Skoll (dfs@roaringpenguin.com) http://www.roaringpenguin.com</p>
<p>そのほかの部分は、次の者が書き直しあるいは加えた: <br/> Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
