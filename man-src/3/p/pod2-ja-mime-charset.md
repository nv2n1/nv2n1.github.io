---
title: "POD2::JA::MIME::Charset(3)"
name: "pod2-ja-mime-charset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-mime-charset/"
description: "MIME::Charset~[ja] – MIME のためのキャラクタセット情報"
---

<p>MIME::Charset~[ja] – MIME のためのキャラクタセット情報</p> <h2>SYNOPSIS</h2>
<pre><code>    use MIME::Charset:
    $charset = MIME::Charset-&gt;new("euc-jp");</code></pre><p>キャラクタセット情報の取得:</p><pre><code>    $benc = $charset-&gt;body_encoding; # 例 "Q"
    $cset = $charset-&gt;as_string; # 例 "US-ASCII"
    $henc = $charset-&gt;header_encoding; # 例 "S"
    $cset = $charset-&gt;output_charset; # 例 "ISO-2022-JP"</code></pre><p>テキストデータの変換:</p><pre><code>    ($text, $charset, $encoding) =
        $charset-&gt;header_encode(
           "\xc9\xc2\xc5\xaa\xc0\xde\xc3\xef\xc5\xaa".
           "\xc7\xd1\xca\xaa\xbd\xd0\xce\xcf\xb4\xef",
           Charset =&gt; 'euc-jp');
    # ...例えば (&lt;変換ずみ文字列&gt;, "ISO-2022-JP", "B") を返す。
    ($text, $charset, $encoding) =
        $charset-&gt;body_encode(
            "Collectioneur path\xe9tiquement ",
            Charset =&gt; 'latin1');
    # ...例えば (&lt;元の文字列&gt;, "ISO-8859-1", "QUOTED-PRINTABLE") を返す。
    $len = $charset-&gt;encoded_header_len(
        "Perl\xe8\xa8\x80\xe8\xaa\x9e",
        Charset =&gt; "utf-8",
        Encoding =&gt; "b");
    # ...例えば 28 を返す。</code></pre><p>モジュール既定値の操作:</p><pre><code>    MIME::Charset::alias("csEUCKR", "euc-kr");
    MIME::Charset::default("iso-8859-1");
    MIME::Charset::fallback("us-ascii");</code></pre><p>非OO関数 (近い将来に廃止):</p><pre><code>    use MIME::Charset qw(:info);
    $benc = body_encoding("iso-8859-2"); # "Q"
    $cset = canonical_charset("ANSI X3.4-1968"); # "US-ASCII"
    $henc = header_encoding("utf-8"); # "S"
    $cset = output_charset("shift_jis"); # "ISO-2022-JP"
    use MIME::Charset qw(:trans);
    ($text, $charset, $encoding) =
        header_encode(
           "\xc9\xc2\xc5\xaa\xc0\xde\xc3\xef\xc5\xaa".
           "\xc7\xd1\xca\xaa\xbd\xd0\xce\xcf\xb4\xef",
           "euc-jp");
    # ...(&lt;変換されたテキスト&gt;, "ISO-2022-JP", "B") を返す。
    ($text, $charset, $encoding) =
        body_encode(
            "Collectioneur path\xe9tiquement ".
            "\xe9clectique de d\xe9chets",
            "latin1");
    # ...(&lt;元のテキスト&gt;, "ISO-8859-1", "QUOTED-PRINTABLE") を返す。
    $len = encoded_header_len(
        "Perl\xe8\xa8\x80\xe8\xaa\x9e", "b", "utf-8"); # 28</code></pre><h2>DESCRIPTION</h2>
<p>MIME::Charset は、インターネット上での MIME メッセージに用いるキャラクタセットの情報を提供する。</p> <h3>定義</h3>
<p><b>キャラクタセット</b> とは、MIME での ``character set'' のことで、 オクテットの列を文字の列に変換する方法を指す。 これは、ISO/IEC における ``符号化文字集合'' (CCS) と ``文字符号化法'' (CES) の両方の概念を包含する。</p>
<p><b>エンコーディング</b> とは、MIME でのそれのことで、 メッセージ本体やメッセージヘッダ本体を印字可能な US-ASCII 文字の列として表現する方法を指す。</p> <h3>コンストラクタ</h3>
<dl> 
<dt>$charset = MIME::Charset-&gt;new([CHARSET [, OPTS]])</dt> 
<dd>キャラクタセットオブジェクトを作成して返す。 <p>OPTS には次の対を指定できる。 <b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 変換を行わないので、次のオプションは効果を持たない。</p> </dd>
</dl> <dl> 
<dt>Mapping =&gt; MAPTYPE</dt> 
<dd>キャラクタセット名に対して実際に使うマッピングの拡張をするかどうか。 &quot;EXTENDED&quot; は拡張マッピングを使う。 &quot;STANDARD&quot; は標準化されている厳密なマッピングを使う。 既定は &quot;EXTENDED&quot;。</dd>
</dl>  <h3>キャラクタセット情報の取得</h3>
<dl> 
<dt>$charset-&gt;body_encoding</dt> 
 
<dt>body_encoding CHARSET</dt> 
<dd>CHARSET のメッセージ本体で推奨される伝送エンコーディングを取得する。 <p>返値は &quot;B&quot; (BASE64)、&quot;Q&quot; (QUOTED-PRINTABLE)、&quot;S&quot; (どちらか短いほう)、 &quot;undef&quot; (伝送エンコードしなくてよい --- 7BIT か 8BIT) のいずれか。これはメッセージヘッダのエンコーディングとは違うこともある。</p> </dd> 
<dt>$charset-&gt;as_string</dt> 
 
<dt>canonical_charset CHARSET</dt> 
<dd>キャラクタセットの正規の名前を取得する。</dd> 
<dt>$charset-&gt;decoder</dt> 
<dd>キャラクタセットを Unicode に復号するのに使う &quot;Encode::Encoding&quot; オブジェクトを返す。 キャラクタセットが指定されていなかったか、当モジュールの知らないキャラクタセットであった場合は、undef 値を返す。</dd> 
<dt>$charset-&gt;dup</dt> 
<dd>キャラクタセットオブジェクトを複写する。</dd> 
<dt>$charset-&gt;encoder([CHARSET])</dt> 
<dd>インターネット上の MIME メッセージで使うことを推奨される互換キャラクタセットで符号化するのに使う &quot;Encode::Encoding&quot; オブジェクトを返す。 <p>CHARSET 引数を指定した場合、$charset オブジェクトの符号化器 (および出力キャラクタセット名) を、CHARSET のそれに置き換える。 つまり、$charset オブジェクトは元のキャラクタセットから新たな CHARSET への変換器となる。</p> </dd> 
<dt>$charset-&gt;header_encoding</dt> 
 
<dt>header_encoding CHARSET</dt> 
<dd>CHARSET のメッセージヘッダで推奨されるエンコーディング法を取得する。 <p>返値は &quot;B&quot;、&quot;Q&quot;、&quot;S&quot; (どちらか短くなるほう)、 &quot;undef&quot; (エンコードしなくてよい) のいずれか。これはメッセージ本体のエンコーディングとは違うこともある。</p> </dd> 
<dt>$charset-&gt;output_charset</dt> 
 
<dt>output_charset CHARSET</dt> 
<dd>指定した CHARSET と互換で、インターネット上の MIME メッセージで使うことを推奨されるキャラクタセット名を (当モジュールが知っていれば) 取得する。 <p>Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 この関数は単に &quot;canonical_charset&quot; の結果を返す。</p> </dd>
</dl> <h3>テキストデータの変換</h3>
<dl> 
<dt>$charset-&gt;body_encode(STRING [, OPTS])</dt> 
 
<dt>body_encode STRING, CHARSET [, OPTS]</dt> 
<dd>STRING を (必要なら) 変換したデータと、 メッセージ本体で推奨される伝送エンコーディングを取得する。 CHARSET は STRING を符号化しているキャラクタセット。 <p>OPTS には以下の対を指定できる。 <b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 変換を行わないので、以下のオプションは効果を持たない。</p> </dd>
</dl> <dl> 
<dt>Detect7bit =&gt; YESNO</dt> 
<dd>CHARSET がないとき、7ビットのキャラクタセットを自動認識しようとする。 既定は &quot;YES&quot;。</dd> 
<dt>Replacement =&gt; REPLACEMENT</dt> 
<dd>エラー処理法の指定。&quot;エラー処理&quot; 参照。</dd>
</dl> <p>3要素のリスト (<i>変換ずみの文字列</i>, <i>出力のキャラクタセット</i>, <i>伝送エンコーディング</i>) が返る。 <i>伝送エンコーディング</i> は &quot;BASE64&quot;、&quot;QUOTED-PRINTABLE&quot;、 &quot;7BIT&quot;、&quot;8BIT&quot; のいずれか。<i>出力のキャラクタセット</i> が決定できず、 <i>変換ずみの文字列</i> が ASCII以外のバイトを含むときは、 <i>出力のキャラクタセット</i> は &quot;undef&quot;、<i>伝送エンコーディング</i> は &quot;BASE64&quot; となる。 <i>出力のキャラクタセット</i> が &quot;US-ASCII&quot; となるのは、文字列が ASCII以外のバイトを含まないときに限る。</p> <dl> 
<dt>$charset-&gt;decode(STRING [,CHECK])</dt> 
<dd>STRING を Unicode 文字列に復号する。 <p><b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 この機能を実行すると死ぬ。</p> </dd> 
<dt>detect_7bit_charset STRING</dt> 
<dd>文字列 STRING を符号化している7 ビットキャラクタセットを推測する。 STRING が8ビットのバイトを含むときは &quot;undef&quot; を返す。 そうでないとき、キャラクタセットが不明なら初期キャラクタセットを返す。</dd> 
<dt>$charset-&gt;encode(STRING [, CHECK])</dt> 
<dd>STRING (Unicode 文字列または普通の文字列) を、 元のキャラクタセットと互換でインターネット上の MIME メッセージで使うことを推奨されるキャラクタセットを (当モジュールが知っていれば) 使って、符号化する。 元のキャラクタセットと互換キャラクタセットが同じでも、 文字列を Unicode に復号してから符号化することに注意。 <p><b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 この機能を実行すると死ぬ。</p> </dd> 
<dt>$charset-&gt;encoded_header_len(STRING [, ENCODING])</dt> 
 
<dt>encoded_header_len STRING, ENCODING, CHARSET</dt> 
<dd>STRING をメッセージヘッダとしてエンコードしたときの長さ (行折りはしないとして) を取得する。 <p>ENCODING は &quot;B&quot;、&quot;Q&quot;、&quot;S&quot; (&quot;B&quot; と &quot;Q&quot; のうち短くなるほう) のいずれか。</p> </dd> 
<dt>$charset-&gt;header_encode(STRING [, OPTS])</dt> 
 
<dt>header_encode STRING, CHARSET [, OPTS]</dt> 
<dd>STRING を (必要なら) 変換したデータと、 メッセージヘッダで推奨されるエンコーディング法を取得する。 CHARSET は STRING を符号化しているキャラクタセット。 <p>OPTS には以下の対を指定できる。 <b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 変換を行わないので、以下のオプションは効果を持たない。</p> </dd>
</dl> <dl> 
<dt>Detect7bit =&gt; YESNO</dt> 
<dd>CHARSET がないとき、7ビットのキャラクタセットを自動認識しようとする。 既定は &quot;YES&quot;。</dd> 
<dt>Replacement =&gt; REPLACEMENT</dt> 
<dd>エラー処理法の指定。&quot;エラー処理&quot; 参照。</dd>
</dl> <p>3要素のリスト (<i>変換ずみの文字列</i>, <i>出力のキャラクタセット</i>, <i>エンコーディング法</i>) が返る。 <i>エンコーディング法</i> は &quot;B&quot;、&quot;Q&quot;、&quot;undef&quot; (エンコードしなくてよい) のいずれか。 <i>出力のキャラクタセット</i> が決定できず、<i>変換ずみの文字列</i> が ASCII以外のバイトを含むときは、<i>出力のキャラクタセット</i> は &quot;8BIT&quot; (これはキャラクタセットの名前では<i>なく</i>、符号化が不可能なデータを表す特殊値) で <i>エンコーディング法</i> は &quot;undef&quot; (エンコードするべきではない) となる。 <i>出力のキャラクタセット</i> が &quot;US-ASCII&quot; となるのは、文字列が ASCII以外のバイトを含まないときに限る。</p> <dl> 
<dt>$charset-&gt;undecode(STRING [,CHECK])</dt> 
<dd>Unicode 文字列 string を、 $charset の入力キャラクタセットを使って文字列に変換する。 これは &quot;$charset-&gt;decoder-&gt;encode()&quot; と同等である。 <p><b>NOTE</b>: Unicode/マルチバイト対応が有効になっていないとき (&quot;USE_ENCODE&quot; 参照) は、 この機能を実行すると死ぬ。</p> </dd>
</dl> <h3>モジュール既定値の操作</h3>
<dl> 
<dt>alias ALIAS [, CHARSET]</dt> 
<dd>&quot;canonical_charset&quot; で正規名を決定するためのキャラクタセットの別名を取得/設定する。 <p>CHARSET があって偽でないとき、ALIAS が CHARSET の別名に登録される。 さもなければ、別名に変更はない。いずれの場合でも、 現在 ALIAS が登録されているキャラクタセットを返す。</p> </dd> 
<dt>default [CHARSET]</dt> 
<dd>既定キャラクタセットを取得/設定する。 <p><b>既定キャラクタセット</b>とは、 当モジュールで、処理のためのキャラクタセットが不明なときに用いるキャラクタセット。 当モジュールを利用するモジュールでは、 処理のためのキャラクタセットが不明なときや暗黙の既定値が必要なとき、 このキャラクタセットを使うことを推奨する。 これは既定では &quot;US-ASCII&quot;。</p> <p>CHARSET があって偽でなければ、それを既定キャラクタセットに設定する。 さもなければ、既定キャラクタセットは変わらない。いずれの場合でも、 現在の既定キャラクタセットを返す。</p> <p><b>NOTE</b>: 既定キャラクタセットは変更する<i>べきではない</i>。</p> </dd> 
<dt>fallback [CHARSET]</dt> 
<dd>予備キャラクタセットを取得/設定する。 <p><b>予備キャラクタセット</b>とは、 当モジュールで、指定されたキャラクタセットでの変換が失敗し、 エラー処理法に &quot;FALLBACK&quot; が指定されていたときに用いるキャラクタセット。 当モジュールを利用するモジュールでは、 キャラクタセット変換が失敗するときに最終手段としてこのキャラクタセットを使ってもよい。 これは既定では &quot;UTF-8&quot;。</p> <p>CHARSET があって偽でなければ、それを予備キャラクタセットに設定する。 CHARSET が &quot;NONE&quot; であれば、予備キャラクタセットを未定にする。 さもなければ、予備キャラクタセットは変わらない。いずれの場合でも、 現在の予備キャラクタセットを返す。</p> <p><b>NOTE</b>: 予備キャラクタセットに &quot;US-ASCII&quot; を指定する価値は<i>ある</i>。 変換の結果は、キャラクタセット情報がないときも可読となる。</p> </dd> 
<dt>recommended CHARSET [, HEADERENC, BODYENC [, ENCCHARSET]]</dt> 
<dd>キャラクタセットの特性を取得/設定する。 <p>必須でない引数があってそのどれかが偽でなければ、 その引数で CHARSET の特性を設定する。さもなければ、特性は変わらない。 いずれの場合でも、CHARSET の現在の特性を 3 要素のリスト (HEADERENC, BODYENC, ENCCHARSET) として返す。</p> <p>HEADERENC はメッセージヘッダで推奨されるエンコーディング法。 &quot;B&quot;、&quot;Q&quot;、&quot;S&quot; (どちらか短くなるほう)、 &quot;undef&quot; (エンコードしなくてよい) を指定できる。</p> <p>BODYENC はメッセージ本体で推奨される伝送エンコーディング。 &quot;B&quot;、&quot;Q&quot;、&quot;S&quot; (どちらか短くなるほう)、&quot;undef&quot; (伝送エンコードしなくてよい) を指定できる。</p> <p>ENCCHARSET は、指定した CHARSET と互換で、インターネット上の MIME メッセージで使うことを推奨されるキャラクタセット名。 変換が必要ない (または当モジュールが適当なキャラクタセットを知らない) ときは、 ENCCHARSET は &quot;undef&quot;。</p> <p><b>NOTE</b>: この関数の今後の版では、ほかにも必須でない引数をとれるようになるかもしれない (たとえば、文字幅、行分割の挙動などについての属性)。 そのため、返値の形式も変わるかもしれない。個々の特性を取得するには &quot;header_encoding&quot;、&quot;body_encoding&quot;、&quot;output_charset&quot; を使ってほしい。</p> </dd>
</dl> <h3>定数</h3>
<dl> 
<dt>USE_ENCODE</dt> 
<dd>Unicode/マルチバイト対応フラグ。 Unicode とマルチバイトへの対応が有効になっているときは、空でない文字列が設定されている。 現在、このフラグは Perl 5.7.3 以降で空でなく、それより以前の Perl では空の文字列。</dd>
</dl> <h3>エラー処理</h3>
<p>&quot;body_encode&quot; と &quot;header_encode&quot; の &quot;Replacement&quot; オプションには以下のものを指定できる:</p>
<dl> 
<dt>&quot;DEFAULT&quot;</dt> 
<dd>不正な文字を置き換え文字で置き換える。 UCM に基づく符号化器を持つキャラクタセットでは &lt;subchar&gt; を使うことがある。</dd> 
<dt>&quot;FALLBACK&quot;</dt> 
<dd><i>予備キャラクタセット</i> を使って &quot;DEFAULT&quot; 方式をやってみる (&quot;fallback&quot; 参照)。 予備キャラクタセットが未定で変換がエラーを起こしたときは、 コードはエラーメッセージを出力して死ぬ。</dd> 
<dt>&quot;CROAK&quot;</dt> 
<dd>コードはエラーメッセージを出力してすぐ死ぬ。 したがって、本当にエラーで死なせたくなければ eval{} で致命的エラーを受け止めなければいけない。 &quot;STRICT&quot; でも同じ。</dd> 
<dt>&quot;PERLQQ&quot;</dt> 
 
<dt>&quot;HTMLCREF&quot;</dt> 
 
<dt>&quot;XMLCREF&quot;</dt> 
<dd>Encode モジュールで定義している &quot;FB_PERLQQ&quot;、&quot;FB_HTMLCREF&quot;、&quot;FB_XMLCREF&quot; の方式を使う。</dd> 
<dt>数値</dt> 
<dd>数値を指定することもできる。 詳細は &quot;Handling Malformed Data&quot; in Encode を見てほしい。</dd>
</dl>
<p>エラー処理法が指定されないか、上記以外のエラー処理法が指定されたときは、 &quot;DEFAULT&quot; とみなす。</p> <h3>設定ファイル</h3>
<p>オプションのパラメタの組み込み既定値は、設定ファイル <i>MIME/Charset/Defaults.pm</i> で変更することができる。 詳しくは <i>MIME/Charset/Defaults.pm.sample</i> を読んでほしい。</p> <h2>VERSION</h2>
<p>$VERSION 変数を見てほしい。</p>
<p>このモジュールの開発版が &lt;http://hatuka.nezumi.nu/repos/MIME-Charset/&gt; にある。</p> <h3>非互換な変更</h3>
<dl> 
<dt>1.001</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>new()</b> メソッドは CHARSET 引数を指定しなくてもオブジェクトを返すようになった。</dd>
</dl> 
<dl> 
<dt>1.005</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>encoded-word に含まれる文字種を RFC 2047 の 5 (3) 節のとおりにした。 <b>encoded_header_len()</b> メソッドの返値も変わる。</dd>
</dl> 
<dl> 
<dt>1.008.2</dt> 

</dl> <ul> <li><b>body_encoding()</b> メソッドも &quot;S&quot; を返せるようになった。</li> <li><b>body_encode()</b> メソッドの UTF-8 に対する返値のエンコーディング要素は、 これまでのリリースでは &quot;BASE64&quot; に固定だったが、&quot;QUOTED-PRINTABLE&quot; になることがある。</li>
</ul>  <h2>SEE ALSO</h2>
<p>Multipurpose Internet Mail Extensions (MIME).</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2017 Hatuka*nezumi - IKEDA Soji. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
