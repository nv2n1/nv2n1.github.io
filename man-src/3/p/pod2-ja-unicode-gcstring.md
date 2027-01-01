---
title: "POD2::JA::Unicode::GCString(3)"
name: "pod2-ja-unicode-gcstring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-unicode-gcstring/"
description: "Unicode::GCString~[ja] – UAX #29 書記素クラスタの列としての文字列"
---

<p>Unicode::GCString~[ja] – UAX #29 書記素クラスタの列としての文字列</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::GCString;
    $gcstring = Unicode::GCString-&gt;new($string);</code></pre><h2>DESCRIPTION</h2>
<p>Unicode::GCString はUnicode文字列を、Unicode標準附属書29 [UAX #29] で定義される「拡張書記素クラスタ」〔extended grapheme cluster〕の列として扱う。</p>
<p><b>書記素クラスタ</b>〔grapheme cluster〕は、Unicode文字の列で、ひとつの<b>書記素基底</b>〔grapheme base〕と、付加的な<b>書記素エキステンダ</b>〔grapheme extender〕および/または<b>「前置」文字</b>〔“prepend” character〕から成る。これは人が「文字」とみなすものに近い。</p> <h3>公開インタフェース</h3>
<p><i>コンストラクタ</i></p>
<dl> 
<dt>new (STRING, [KEY =&gt; VALUE, ...])</dt> 
 
<dt>new (STRING, [LINEBREAK])</dt> 
<dd><i>コンストラクタ</i>。 Unicode文字列 STRING から新たに書記素クラスタ文字列 (Unicode::GCString オブジェクト) を作る。 <p>KEY =&gt; VALUE の対については &quot;オプション&quot; in Unicode::LineBreak~[ja]を参照。 第二の形式では、 Unicode::LineBreak~[ja] オブジェクト LINEBREAK で分節の仕様を決定する。</p> <p><b>注</b>: 最初の形式はリリース 2012.10 で導入された。</p> </dd> 
<dt>copy</dt> 
<dd><i>コピーコンストラクタ</i>。 書記素クラスタ文字列の複製を作る。 新たな文字列では、次の位置は先頭になる。</dd>
</dl>
<p><i>長さ</i></p>
<dl> 
<dt>chars</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列に含まれるUnicode文字の数、つまりUnicode文字列としての長さを返す。</dd> 
<dt>columns</dt> 
<dd><i>インスタンスメソッド</i>。 組み込みの文字データベースで決定される書記素クラスタ文字列の桁数を返す。 詳しくは &quot;DESCRIPTION&quot; in Unicode::LineBreak~[ja] を参照。</dd> 
<dt>length</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列に含まれる書記素クラスタの数を返す。</dd>
</dl>
<p><i>文字列としての操作</i></p>
<dl> 
<dt>as_string</dt> 
 
<dt>&quot;&quot;&quot;OBJECT&quot;&quot;&quot;</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列を明示的にUnicode文字列に変換する。</dd> 
<dt>cmp (STRING)</dt> 
 
<dt>STRING &quot;cmp&quot; STRING</dt> 
<dd><i>インスタンスメソッド</i>。 文字列を比較する。特に風変わりなところはない。 文字列のどちらかがUnicode文字列でもよい。</dd> 
<dt>concat (STRING)</dt> 
 
<dt>STRING &quot;.&quot; STRING</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列を結合する。 STRING のどちらかがUnicode文字列でもよい。 結果の文字列の桁数 (<b>columns()</b> を参照) や書記素クラスタの数 (<b>length()</b> を参照) は、ふたつの文字列のそれの和になるとはかぎらないことに注意。 新たな文字列では、次の位置は左辺の文字列にセットされていた位置になる。</dd> 
<dt>join ([STRING, ...])</dt> 
<dd><i>インスタンスメソッド</i>。 STRING を、書記素クラスタ文字列をはさんでつなげる。 STRING のうちに Unicode文字列があってもよい。</dd> 
<dt>substr (OFFSET, [LENGTH, [REPLACEMENT]])</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列の部分文字列を返す。 OFFSET と LENGTH は書記素クラスタで数える。 REPLACEMENT を指定すると、部分文字列をそれで置き換える。 REPLACEMENT は Unicode文字列でもよい。 <p>Note: このメソッドは組み込み関数 <b>substr()</b> と異なり、左辺値を返すことはない。</p> </dd>
</dl>
<p><i>書記素クラスタの列としての操作</i></p>
<dl> 
<dt>as_array</dt> 
 
<dt>&quot;@{&quot;OBJECT&quot;}&quot;</dt> 
 
<dt>as_arrayref</dt> 
<dd><i>インスタンスメソッド</i>。 書記素クラスタ文字列を、書記素クラスタの情報の配列に変換する。</dd> 
<dt>eos</dt> 
<dd><i>インスタンスメソッド</i>。 現在の位置が書記素クラスタ文字列の最後かどうか調べる。</dd> 
<dt>item ([OFFSET])</dt> 
<dd><i>インスタンスメソッド</i>。 OFFSET番めの書記素クラスタを返す。 OFFSET を指定しないと、次の位置の書記素クラスタの情報を返す。</dd> 
<dt>next</dt> 
 
<dt>&quot;&lt;&quot;OBJECT&quot;&gt;&quot;</dt> 
<dd><i>インスタンスメソッド</i>、反復的。 次の位置の書記素クラスタを返し、次の位置をひとつ進める。</dd> 
<dt>pos ([OFFSET])</dt> 
<dd><i>インスタンスメソッド</i>。 OFFSET を指定した場合は、次の位置をそれにする。 書記素クラスタ文字列の次の位置を返す。</dd>
</dl>
<p><i>その他</i></p>
<dl> 
<dt>lbc</dt> 
<dd><i>インスタンスメソッド</i>。 最初の書記素クラスタの最初の文字の行分割クラス (Unicode::LineBreak~[ja] 参照) を返す。</dd> 
<dt>lbcext</dt> 
<dd><i>インスタンスメソッド</i>。 最後の書記素クラスタの最後の書記素エキステンダの行分割クラス (Unicode::LineBreak~[ja] 参照) を返す。 書記素エキステンダがないか、またはクラスが CM の場合は、 最後の書記素基底の行分割クラスを返す。</dd>
</dl> <h2>CAVEATS</h2>
<ul> <li>書記素クラスタを「書記素」と呼ぶべきではない (ラリーはそう呼ぶが)。</li> <li>Perl の 5.10.1 版あたりでは、Unicode::GCString オブジェクトから Unicode 文字列への暗黙の変換が &quot;utf8_mg_pos_cache_update&quot; キャッシュを混乱させることがある。 <p>たとえば、つぎのように</p>  <pre>    $sub = substr($gcstring, $i, $j);
    </pre> <p>するかわりに、つぎのようにするとよい。</p>  <pre>    $sub = substr(&quot;$gcstring&quot;, $i, $j);
    $sub = substr($gcstring-&gt;as_string, $i, $j);
    </pre> </li> <li>このモジュールでは「初期の」書記素クラスタ境界判別アルゴリズムを実装している。 手直し〔tailoring〕の機構にはまだ対応していない。</li>
</ul> <h2>VERSION</h2>
<p>$VERSION 変数を参照してほしい。</p> <h3>非互換な変更</h3>
<dl> 
<dt>2013.10</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>new()</b> メソッドは非Unicode文字列を引数に取れるようになった。 その場合、文字列をiso-8859-1 (Latin 1) キャラクタセットで復号する。 以前のリリースでは、このメソッドに非Unicodeを入力すると死ぬようになっていた。</dd>
</dl>  <h2>SEE ALSO</h2>
<p>[UAX #29] Mark Davis (ed.) (2009-2013). <i>Unicode Standard Annex #29: Unicode Text Segmentation</i>, Revisions 15-23. &lt;http://www.unicode.org/reports/tr29/&gt;.</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2013 Hatuka*nezumi - IKEDA Soji.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
