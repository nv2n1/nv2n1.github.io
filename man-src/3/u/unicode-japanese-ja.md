---
title: "Unicode::Japanese::JA(3)"
name: "unicode-japanese-ja"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-japanese-ja/"
description: "Unicode::Japanese::JA – 日本語文字コード変換"
---

<p>Unicode::Japanese::JA – 日本語文字コード変換</p> <h2>概要</h2>
<pre> use Unicode::Japanese;
 use Unicode::Japanese qw(unijp);
 
 # convert utf8 -&gt; sjis
 
 print Unicode::Japanese-&gt;new($str)-&gt;sjis;
 print unijp($str)-&gt;sjis; # same as above.
 
 # convert sjis -&gt; utf8
 
 print Unicode::Japanese-&gt;new($str,'sjis')-&gt;get;
 
 # convert sjis (imode_EMOJI) -&gt; utf8
 
 print Unicode::Japanese-&gt;new($str,'sjis-imode')-&gt;get;
 
 # convert zenkaku (utf8) -&gt; hankaku (utf8)
 
 print Unicode::Japanese-&gt;new($str)-&gt;z2h-&gt;get;
</pre> <h2>説明</h2>
<p>Unicode::Japanese は，日本語の文字コードの相互変換を行うモジュールです．</p> <h3>機能</h3>
<ul> <li>Unicode::Japanese のインスタンスは，UTF-8 で文字列を保持します．</li> <li>XS 使用/不使用を共にサポートしています． XS 版はパフォーマンスが必要な場合に， No-XS 版は手軽に使用したい場合に使用して下さい (Japanese.pm をコピーするだけで動作します)．</li> <li>全角半角変換，カタカナひらがな変換をサポートしています．</li> <li>携帯電話 (DoCoMo i-mode，KDDI AU, Softbank Mobile, ASTEL dot-i) の絵文字を Unicode 私用領域にマッピングすることで，DB 等で安全に扱うことができます．</li> <li>異なる携帯電話同士で，同じイメージの絵文字は相互変換することが可能です．</li> <li>SJIS は， MS-CP932 とみなして Unicode とマッピングを行います．</li> <li>Unicode -&gt; SJIS（及びEUC-JP/JIS） のマッピング時，SJIS で表現できない文字は &amp;#dddd; 形式に変換します． ただしUnicode私用領域におかれている絵文字は '?'になります. また, 携帯電話向けの変換時には, すべての対応しない文字は'?'になります.</li> <li>Perl-5.8.0 以降において, utf8 フラグの設定処理を行います. utf-8 `バイト'列 の取得には <b>utf8()</b> メソッドを, utf-8 `文字'列 の取得には <b>getu()</b> メソッドを使います. <p><b>get()</b> メソッドは現時点では utf-8 `バイト'列 を返します (将来的に変更される可能性もあります).</p> <p><b>sjis()</b>, <b>jis()</b>, <b>utf8()</b>, etc.. メソッドではバイト列を返します. new, set, getcode メソッドの入力には, utf8-flaged/bytes を問いません.</p> </li>
</ul> <h2>動作に必要なもの</h2>
<ul> <li>perl 5.10.x, 5.8.x, etc. (5.004 以降).</li> <li>(なくてもOK) C コンパイラ. このモジュールは XS と Pure Perl 両方に対応しています. C コンパイラがないときには, Unicode::Japanese は Pure Perl モジュールとしてインストールされます.</li> <li>(なくてもOK) テスト用に Test.pm 及び Test::More.</li>
</ul>
<p>実行時に必須なモジュールはありません.</p> <h2>メソッド</h2>
<dl> 
<dt>$s = Unicode::Japanese-&gt;new($str [, $icode [, $encode]])</dt> 
<dd>新しい Unicode::Japanese インスタンスを指定します． <p>パラメータを指定すると，&quot;set&quot; メソッドに渡されます．</p> </dd> 
<dt>$s = unijp($str [, $icode [, $encode]])</dt> 
<dd>Unicode::Janaese-&gt;new(...) と同義.</dd> 
<dt>$s-&gt;set($str [, $icode [, $encode]])</dt> 

</dl> <dl> 
<dt>$str: 文字列</dt> 
 
<dt>$icode: 文字コード指定．省略可．省略時は 'utf8'</dt> 
 
<dt>$encode: バイナリ符号化方式．省略可．</dt> 

</dl> <p>インスタンスに文字列をセットします． 文字コード指定を省略すると UTF-8 と見なされます．</p>
<p>利用可能な文字コード:</p>

<pre> auto
 utf8 ucs2 ucs4
 utf16-be utf16-le utf16
 utf32-be utf32-le utf32
 sjis cp932 euc euc-jp jis
 sjis-imode sjis-imode1 sjis-imode2
 utf8-imode utf8-imode1 utf8-imode2
 sjis-doti sjis-doti1
 sjis-jsky sjis-jsky1 sjis-jsky2
 jis-jsky  jis-jsky1  jis-jsky2
 utf8-jsky utf8-jsky1 utf8-jsky2
 sjis-au sjis-au1 sjis-au2
 jis-au  jis-au1  jis-au2
 sjis-icon-au sjis-icon-au1 sjis-icon-au2
 euc-icon-au  euc-icon-au1  euc-icon-au2
 jis-icon-au  jis-icon-au1  jis-icon-au2
 utf8-icon-au utf8-icon-au1 utf8-icon-au2
 ascii binary
</pre>
<p>(&quot;サポートされているエンコーディング&quot; も参照.)</p>
<p>文字コードを自動判別する場合は，'auto' を指定しなくてはいけません． 'auto' 時の文字コード自動判別は，<b>getcode()</b> メソッドにより 行われます．</p>
<p>バイナリ符号化方式には，'base64' のみ指定可能です． base64 を指定した場合は，base64 デコードされてから Unicode::Japanese クラスの文字列となります．</p>
<p>渡された文字列を変更せずそのまま格納して欲しい場合には，文字コードとして 'binary' を指定します．</p>
<p>sjis-imode，sjis-doti，の場合，文字列中の &amp;#dddd; は 絵文字に変換されます．</p>
<p>文字コードは領域が重なっている場合があるため， 自動判別は確実ではありません．</p>
<p>sjis, utf8 の両方に解釈できる文字列の場合は，sjis， sjis-au，sjis-doti の両方に解釈できる文字列の場合は，sjis-au， を返します．</p> <dl> 
<dt>$str = $s-&gt;get</dt> 

</dl> <dl> 
<dt>$str: 文字列(UTF-8)</dt> 

</dl> <p>文字列を UTF-8 コードで取り出します．</p>
<p>現在は `バイト' 列 を返しますが, 将来的に変更される可能性もあります.</p>
<p>バイト列が必要なら <b>utf8()</b> メソッドを, 文字列が必要なら <b>getu()</b> メソッドを使うことをオススメします.</p> <dl> 
<dt>$str = $s-&gt;getu</dt> 

</dl> <dl> 
<dt>$str: 文字列(UTF-8)</dt> 

</dl> <p>文字列を UTF-8 コードで取り出します．</p>
<p>Perl-5.8.0 以降においては, utf-8 フラグのついた utf-8 文字列として 返します.</p> <dl> 
<dt>$code = $s-&gt;getcode($str)</dt> 

</dl> <dl> 
<dt>$str: 文字列</dt> 
 
<dt>$code: 文字コードを表す文字列</dt> 

</dl> <p>渡された文字列(<i>$str</i><i></i>)の文字コードを自動判別します．</p>
<p>この関数では, 例外的に, インスタンスに保持されている 文字列のコードを判別するのではないことに注意してください．</p>
<p>文字コード自動判別時は，以下のアルゴリズムにより判定が行われます．</p>
<p>(PurePerl時)</p>
<dl> 
<dt>1.</dt> 
<dd>UTF-32 の BOM があれば，utf32 と判定します．</dd> 
<dt>2.</dt> 
<dd>UTF-16 の BOM があれば，utf16 と判定します．</dd> 
<dt>3.</dt> 
<dd>UTF-32BE として正しい形式なら，utf32-be と判定します．</dd> 
<dt>4.</dt> 
<dd>UTF-32LE として正しい形式なら，utf32-le と判定します．</dd> 
<dt>5.</dt> 
<dd>ESC 文字 または 8 ビット目の立っている文字が含まれていなければ，ascii と判定しま す。ESC を除いた ASCII 制御文字 (0x00-0x1F 及び 0x7F) は ascii の範囲内と見做しま す。</dd> 
<dt>6.</dt> 
<dd>JISエスケープシーケンスが含まれていれば，jis と判定します．</dd> 
<dt>7.</dt> 
<dd>J-PHONE の絵文字が含まれていれば，sjis-jsky と判別します．</dd> 
<dt>8.</dt> 
<dd>EUC-JP コードとして正しい形式なら，euc と判定します．</dd> 
<dt>9.</dt> 
<dd>SJIS コードとして正しい形式なら，sjis と判定します．</dd> 
<dt>10.</dt> 
<dd>SJIS コードと au の絵文字として正しい形式なら，sjis-au と判定します．</dd> 
<dt>11.</dt> 
<dd>SJIS と i-mode の絵文字として正しい形式なら，sjis-imode と判別します．</dd> 
<dt>12.</dt> 
<dd>SJIS と dot-i の絵文字として正しい形式なら，sjis-doti と判別します．</dd> 
<dt>13.</dt> 
<dd>UTF-8 として正しい形式なら，utf8 と判定します．</dd> 
<dt>14.</dt> 
<dd>いずれにも当てはまらない場合，unknown と判定します．</dd>
</dl> <p>(XS時)</p>
<dl> 
<dt>1.</dt> 
<dd>UTF-32 の BOM があれば，utf32 と判定します．</dd> 
<dt>2.</dt> 
<dd>UTF-16 の BOM があれば，utf16 と判定します．</dd> 
<dt>3.</dt> 
<dd>以下のコードについて, 正しい文字コードであることを状態遷移を用いて調べます. <p>ascii / euc / sjis / jis / utf8 / utf32-be / utf32-le / sjis-jsky / sjis-imode / sjis-au / sjis-doti</p> </dd> 
<dt>4.</dt> 
<dd>最後まで正しかったものの中から, 以下の優先順で１つをえらんで, それと判定します. <p>utf32-be / utf32-le / ascii / jis / euc / sjis / sjis-jsky / sjis-imode / sjis-au / sjis-doti / utf8</p> </dd> 
<dt>5.</dt> 
<dd>いずれにも当てはまらない場合，unknown と判定します．</dd>
</dl> <p>以上のアルゴリズムのため，以下の点に注意してください．</p>
<ul> <li>UTF-8 文字列でも，SJISコードと見なされる可能性があります．</li> <li>UCS2 の自動判別はできません．</li> <li>UTF-16 は BOM がある場合のみ自動認識します．</li> <li>携帯絵文字は，バイナリで直接絵文字がある場合のみ認識できます． <br/> &amp;#dddd; 形式で記述されている場合は，携帯絵文字の自動判別は行われません．</li>
</ul> <p>XSとPurePerlでは, 判別のアルゴリズムに違いがあるため, 異なる結果になる可能性があります. 特に, エスケープ文字を含んでいるsjisの場合, PurePerlではsjisと認識しますが XSでは認識しません. これはsjis-jskyと区別できなくなるためです. また, この 作用による誤認識を防ぐため, euc-jpにおいても, 同様にエスケープ文字を受け付けなく なっています.</p> <dl> 
<dt>$code = $s-&gt;getcodelist($str)</dt> 

</dl> <dl> 
<dt>$str: 文字列</dt> 
 
<dt>$code: 文字コードを表す文字列</dt> 

</dl> <p>渡された文字列(<i>$str</i><i></i>)の文字コードを自動判別します．</p>
<p>getcode とは違い, すべての受理可能な文字コードの 一覧を返します.</p> <dl> 
<dt>$str = $s-&gt;conv($ocode, $encode)</dt> 

</dl> <dl> 
<dt>$ocode: 出力コード (以下から指定)</dt> 
<dd> <pre> utf8 ucs2 ucs4 utf16
 sjis cp932 euc euc-jp jis
 sjis-imode sjis-imode1 sjis-imode2
 utf8-imode utf8-imode1 utf8-imode2
 sjis-doti sjis-doti1
 sjis-jsky sjis-jsky1 sjis-jsky2
 jis-jsky  jis-jsky1  jis-jsky2
 utf8-jsky utf8-jsky1 utf8-jsky2
 sjis-au sjis-au1 sjis-au2
 jis-au  jis-au1  jis-au2
 sjis-icon-au sjis-icon-au1 sjis-icon-au2
 euc-icon-au  euc-icon-au1  euc-icon-au2
 jis-icon-au  jis-icon-au1  jis-icon-au2
 utf8-icon-au utf8-icon-au1 utf8-icon-au2
 binary
    </pre> <p>(&quot;サポートされているエンコーディング&quot; も参照.)</p> <p>携帯向け文字コードのうち，末尾に数字がついているものは，数字が大きいほど 大きな絵文字セット（最新機種の絵文字セット）を表しています． 数字なしのものは，もっとも数字が大きい文字コードと同一です．</p> </dd> 
<dt>$encode: バイナリ符号化方式．省略可．</dt> 
 
<dt>$str: 文字列</dt> 

</dl> <p>文字列を指定した文字コードに変換してから取り出します．</p>
<p>文字エンコードには，'base64' のみ指定可能です． base64 を指定した場合は，base64 エンコードされた 文字列が返されます．</p>
<p>perl-5.8.0 以降において, 出力は utf-8 フラグを持たないバイト列になります.</p> <dl> 
<dt>$s-&gt;tag2bin</dt> 
<dd>文字列中に含まれる &amp;#dddd; 形式の文字列を，それが表す文字自体に置き換えます．</dd> 
<dt>$s-&gt;z2h</dt> 
<dd>全角を半角に変換します．</dd> 
<dt>$s-&gt;h2z</dt> 
<dd>半角を全角に変換します．</dd> 
<dt>$s-&gt;hira2kata</dt> 
<dd>ひらがなをカタカナに変換します．</dd> 
<dt>$s-&gt;kata2hira</dt> 
<dd>カタカナをひらがなに変換します．</dd> 
<dt>$str = $s-&gt;jis</dt> 
<dd>$str: JIS エンコーディング形式のバイト列 <p>文字列を JIS（ISO-2022-JP） コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;euc</dt> 
<dd>$str: euc-jp エンコーディング形式のバイト列 <p>文字列を EUC-JP コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;utf8</dt> 
<dd>$str: utf-8 エンコーディング形式のバイト列 <p>文字列を UTF-8 コードで取り出します．</p> <p>perl-5.8.0 以降においても, バイト列を返します.</p> </dd> 
<dt>$str = $s-&gt;ucs2</dt> 
<dd>$str: ucs2 エンコーディング形式のバイト列 <p>文字列を UCS2 コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;ucs4</dt> 
<dd>$str: ucs4 エンコーディング形式のバイト列 <p>文字列を UCS4 コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;utf16</dt> 
<dd>$str: ucs-16 エンコーディング形式のバイト列 <p>文字列を UTF-16 コードで取り出します． BOMは付きません． ビックエンディアン形式で返されます．</p> </dd> 
<dt>$str = $s-&gt;sjis</dt> 
<dd>$str: sjis エンコーディング形式のバイト列 <p>文字列を SJIS（MS-CP932） コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;sjis_imode</dt> 
<dd>$str: sjis/imode絵文字 エンコーディング形式のバイト列 <p>文字列を i-mode 端末向けの SJIS コードで取り出します． 最新のimode絵文字の別名です.</p> </dd> 
<dt>$str = $s-&gt;sjis_imode1</dt> 
<dd>$str: sjis/imode 絵文字 エンコーディング形式のバイト列 <p>文字列を i-mode 端末向けの SJIS コードで取り出します． 基本絵文字だけから成ります.</p> </dd> 
<dt>$str = $s-&gt;sjis_imode2</dt> 
<dd>$str: sjis/imode 絵文字 エンコーディング形式のバイト列 <p>文字列を i-mode 端末向けの SJIS コードで取り出します． 基本絵文字, 拡張絵文字を含みます.</p> </dd> 
<dt>$str = $s-&gt;sjis_doti</dt> 
<dd>$str: sjis/dot-i 絵文字 エンコーディング形式のバイト列 <p>文字列を dot-i 端末向けの SJIS コードで取り出します．</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky</dt> 
<dd>$str: sjis/j-sky 絵文字 エンコーディング形式のバイト列 <p>文字列を j-sky 端末向けの SJIS コードで取り出します． 最新のj-sky絵文字(VERSION 0.15 では, jsky2)の別名です.</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky1</dt> 
<dd>$str: sjis/j-sky 絵文字 エンコーディング形式のバイト列 <p>文字列を j-sky 端末向けの SJIS コードで取り出します． Page 1～3 のみの絵文字を含みます.</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky</dt> 
<dd>$str: sjis/j-sky 絵文字 エンコーディング形式のバイト列 <p>文字列を j-sky 端末向けの SJIS コードで取り出します． Page 1～6 の絵文字を含みます.</p> </dd> 
<dt>$str = $s-&gt;sjis_icon_au</dt> 
<dd>$str: sjis/AU iconタグ エンコーディング形式のバイト列 <p>文字列を AU 端末向けの SJIS コードで取り出します．</p> </dd> 
<dt>$str_arrayref = $s-&gt;strcut($len)</dt> 

</dl> <dl> 
<dt>$len: 分割する文字数(全角相当)</dt> 
 
<dt>$str_arrayref: 文字列</dt> 

</dl> <p><i>$len</i><i></i>で指定された文字数(全角)以下の文字列の配列に分割します．</p>
<p>配列の各要素は, utf-8 フラグを持ったutf-8文字列です.</p> <dl> 
<dt>$len = $s-&gt;strlen</dt> 
<dd>$len: 文字列の表示幅 <p>UTF-8 文字に対して <b>length()</b> を使うと全角文字は１文字あたり長さ 3 になってしまいますが， このメソッドを使用すると，従来の SJIS のように，全角文字は１文字あたり長さ 2 を返します．</p> </dd> 
<dt>$s-&gt;join_csv(@values);</dt> 
<dd>@values: データ配列 <p>配列を CSV 文字列に変換し，インスタンスに格納します． 文字列の最後には改行(&quot;\n&quot;)が追加されます．</p> </dd> 
<dt>@values = $s-&gt;split_csv;</dt> 
<dd>@values: データ配列 <p>インスタンスに格納されている文字列を CSV と見なし，配列に分割します． 文字列の最後にある改行(&quot;\n&quot;)は取り除かれてから分割されます．</p> <p>入力が binary でなければ utf-8 文字列を返します. binary だったときはバイト列を返します.</p> </dd>
</dl> <h2>サポートされているエンコーディング</h2>
<pre> +---------------+----+-----+-------+
 |encoding       | in | out | guess |
 +---------------+----+-----+-------+
 |auto           : OK : --  | ----- |
 +---------------+----+-----+-------+
 |utf8           : OK : OK  | OK    |
 |ucs2           : OK : OK  | ----- |
 |ucs4           : OK : OK  | ----- |
 |utf16-be       : OK : --  | ----- |
 |utf16-le       : OK : --  | ----- |
 |utf16          : OK : OK  | OK(#) |
 |utf32-be       : OK : --  | OK    |
 |utf32-le       : OK : --  | OK    |
 |utf32          : OK : --  | OK(#) |
 +---------------+----+-----+-------+
 |sjis           : OK : OK  | OK    |
 |cp932          : OK : OK  | ----- |
 |euc            : OK : OK  | OK    |
 |euc-jp         : OK : OK  | ----- |
 |jis            : OK : OK  | OK    |
 +---------------+----+-----+-------+
 |sjis-imode     : OK : OK  | OK    |
 |sjis-imode1    : OK : OK  | ----- |
 |sjis-imode2    : OK : OK  | ----- |
 |utf8-imode     : OK : OK  | ----- |
 |utf8-imode1    : OK : OK  | ----- |
 |utf8-imode2    : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-doti      : OK : OK  | OK    |
 |sjis-doti1     : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-jsky      : OK : OK  | OK    |
 |sjis-jsky1     : OK : OK  | ----- |
 |sjis-jsky2     : OK : OK  | ----- |
 |jis-jsky       : OK : OK  | ----- |
 |jis-jsky1      : OK : OK  | ----- |
 |jis-jsky2      : OK : OK  | ----- |
 |utf8-jsky      : OK : OK  | ----- |
 |utf8-jsky1     : OK : OK  | ----- |
 |utf8-jsky2     : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-au        : OK : OK  | OK    |
 |sjis-au1       : OK : OK  | ----- |
 |sjis-au2       : OK : OK  | ----- |
 |jis-au         : OK : OK  | ----- |
 |jis-au1        : OK : OK  | ----- |
 |jis-au2        : OK : OK  | ----- |
 |sjis-icon-au   : OK : OK  | ----- |
 |sjis-icon-au1  : OK : OK  | ----- |
 |sjis-icon-au2  : OK : OK  | ----- |
 |euc-icon-au    : OK : OK  | ----- |
 |euc-icon-au1   : OK : OK  | ----- |
 |euc-icon-au2   : OK : OK  | ----- |
 |jis-icon-au    : OK : OK  | ----- |
 |jis-icon-au1   : OK : OK  | ----- |
 |jis-icon-au2   : OK : OK  | ----- |
 |utf8-icon-au   : OK : OK  | ----- |
 |utf8-icon-au1  : OK : OK  | ----- |
 |utf8-icon-au2  : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |ascii          : OK : --  | OK    |
 |binary         : OK : OK  | ----- |
 +---------------+----+-----+-------+
 (#): guessed when it has bom.
</pre> <h3>自動認識優先順位</h3>
<pre> 1.  utf32 (#)
 2.  utf16 (#)
 3.  utf32-be
 4.  utf32-le
 5.  ascii
 6.  jis
 7.  sjis-jsky (pp)
 8.  euc
 9.  sjis
 10. sjis-jsky (xs)
 11. sjis-au
 12. sjis-imode
 13. sjis-doti
 14. utf8
 15. unknown
</pre> <h2>DESCRIPTION OF UNICODE MAPPING</h2>
<p>Unicode とのマッピングは以下のように行われます．</p>
<dl> 
<dt>Shift_JIS</dt> 
<dd>MS-CP932 として Unicode へマッピングを行います． マッピングテーブルは以下のURLのものを使用しています． <p>&lt;ftp://ftp.unicode.org/Public/MAPPINGS/VENDORS/MICSFT/WINDOWS/CP932.TXT&gt;</p> <p>Unicode から SJIS へマッピングする場合に，表現できない文字があると， その文字は &amp;#dddd; 形式に変換します． ただし，携帯絵文字は「?」に変換されます．</p> <p>また，携帯向けの SJIS へ変換するときは，全ての表現できない文字は「?」に変換されます．</p> </dd> 
<dt>EUC-JP/ISO-2022-JP</dt> 
<dd>一度SJISコードに変換してから，Unicode へマッピングします． このとき，SJIS で表現できない文字が含まれていた場合， その文字は正しくマッピングできません．</dd> 
<dt>DoCoMo i-mode</dt> 
<dd>F800 - F9FF の領域のうち絵文字が存在する部分を，U+0FF800 - U+0FF9FF の領域にマッピングします．</dd> 
<dt>ASTEL dot-i</dt> 
<dd>F000 - F4FF の領域のうち絵文字が存在する部分を，U+0FF000 - U+0FF4FF の領域にマッピングします．</dd> 
<dt>J-PHONE J-SKY</dt> 
<dd>J-SKY の絵文字は，エスケープシーケンス &quot;\e\$&quot; の後に，絵文字1バイト目， 1つ以上の絵文字2バイト目，&quot;\x0f&quot;，と続きます． 1バイト目が同じ絵文字が続く場合は，2バイト目のみを連続して書くことで 圧縮することができます． <p>この1バイト目と2バイト目のペアを1文字と見なして，4500 - 47FF の領域を， U+0FFB00 - U+0FFDFF の領域にマッピングします．</p> <p>Unicode::Japanese では，Unicode から J-SKY 絵文字にマッピングするとき， 1バイト目が同一である絵文字が連続している場合は，圧縮処理を自動的に行います．</p> </dd> 
<dt>AU</dt> 
<dd>絵文字が存在する部分を，U+0FF500 - U+0FF6FF の領域にマッピングします．</dd>
</dl> <h2>PurePerl mode</h2>
<pre>   use Unicode::Japanese qw(PurePerl);
</pre>
<p>use 時の引数に 'PurePerl' を与えることで, XSを使わないことを明示的に宣言できます.</p> <h2>バグ</h2>
<p>バグや要望は &quot;bug-unicode-japanese at rt.cpan.org&quot; 宛に 報告してください. 若しくは &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Unicode-Japanese&gt;. にある web インターフェースからでもかまいません. そこから私に通知され, そして私が変更を行うことで報告頂いたバグの進捗は 自動的にあなたに伝わります.</p>
<ul> <li>EUC-JP，JIS コードは，SJIS に変換されてから UTF-8 へ変換されるため， SJIS で表現できない文字列は正しく変換することはできません．</li> <li>XSを使用している場合，EUC-JP，SJIS(絵文字含む)コードの文字列中に \e が含まれると，EUC-JP，SJIS コードの判定に失敗し， 正しく自動判別や変換を行うことが出来ません．</li> <li>Japanese.pm はファイル後半にバイナリを含むため，FTP の ASCII モードで 転送するとファイルが壊れます．</li>
</ul> <h2>サポート</h2>
<p>このモジュールのドキュメントは perldoc コマンドで見ることが出来ます.</p>

<pre>    perldoc Unicode::Japanese
</pre>
<p>また, 以下の場所でも見ることが出来ます:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Unicode-Japanese&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Unicode-Japanese&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Unicode-Japanese&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Unicode-Japanese&gt;</p> </li>
</ul> <h2>CREDITS</h2>
<p>Thanks very much to:</p>
<p>NAKAYAMA Nao</p>
<p>SUGIURA Tatsuki &amp; Debian JP Project</p> <h2>著作権及びライセンス</h2>
<p>Copyright 2001-2008 SANO Taku (SAWATARI Mikage) and YAMASHINA Hio, all rights reserved.</p>
<p>このプログラムはフリーソフトウェアです。あなたは Perl と同じ ライセンスの 元で再配布及び変更を行うことが出来ます.</p>
