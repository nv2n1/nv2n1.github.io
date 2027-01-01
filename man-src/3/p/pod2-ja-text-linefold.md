---
title: "POD2::JA::Text::LineFold(3)"
name: "pod2-ja-text-linefold"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-text-linefold/"
description: "Text::LineFold~[ja] – プレインテキストの行折り"
---

<p>Text::LineFold~[ja] – プレインテキストの行折り</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::LineFold;
    $lf = Text::LineFold-&gt;new();
    
    # 行折りする
    $folded = $lf-&gt;fold($string, 'PLAIN');
    $indented = $lf-&gt;fold(' ' x 8, ' ' x 4, $string);
    # 行折りを戻す
    $unfolded = $lf-&gt;unfold($string, 'FIXED');</code></pre><h2>DESCRIPTION</h2>
<p>Text::LineFold は、プレインテキストの行折りをしたり行折りを戻したりする。 電子メールメッセージを主眼に置いており、RFC 3676 の flowed 形式にも対応する。</p> <h3>公開インタフェース</h3>
<dl> 
<dt>new ([KEY =&gt; VALUE, ...])</dt> 
<dd><i>コンストラクタ</i>。 KEY =&gt; VALUE の対については config メソッドを参照。</dd> 
<dt>$self-&gt;config (KEY)</dt> 
 
<dt>$self-&gt;config ([KEY =&gt; VAL, ...])</dt> 
<dd><i>インスタンスメソッド</i>。 設定を取得または更新する。以下の KEY =&gt; VALUE 対を指定できる。</dd>
</dl> <dl> 
<dt>Charset =&gt; CHARSET</dt> 
<dd>入力文字列を符号化しているキャラクタセット。 文字列または MIME::Charset~[ja] オブジェクト。 初期値は &quot;UTF-8&quot;。</dd> 
<dt>Language =&gt; LANGUAGE</dt> 
<dd>Charset オプションとともに、言語/地域の文脈を決めるのに使える。 初期値は &quot;XX&quot;。 &quot;Context&quot; in Unicode::LineBreak~[ja] オプションも参照。</dd> 
<dt>Newline =&gt; STRING</dt> 
<dd>改行の文字列。 初期値は &quot;\n&quot;。</dd> 
<dt>OutputCharset =&gt; CHARSET</dt> 
<dd><b>fold()</b>/<b>unfold()</b> の結果を符号化するキャラクタセット。 文字列または MIME::Charset~[ja] オブジェクト。 特殊値 &quot;_UNICODE_&quot; を指定すると、結果は Unicode 文字列となる。 初期値は Charset オプションの値。</dd> 
<dt>TabSize =&gt; NUMBER</dt> 
<dd>タブストップの桁数。 0 を指定すると、タブストップを無視する。 初期値は 8。</dd> 
<dt>BreakIndent</dt> 
 
<dt>CharMax</dt> 
 
<dt>ColMax</dt> 
 
<dt>ColMin</dt> 
 
<dt>ComplexBreaking</dt> 
 
<dt>EAWidth</dt> 
 
<dt>HangulAsAL</dt> 
 
<dt>LBClass</dt> 
 
<dt>LegacyCM</dt> 
 
<dt>Prep</dt> 
 
<dt>Urgent</dt> 
<dd>&quot;オプション&quot; in Unicode::LineBreak~[ja] を参照。</dd>
</dl> 
<dl> 
<dt>$self-&gt;fold (STRING, [METHOD])</dt> 
 
<dt>$self-&gt;fold (INITIAL_TAB, SUBSEQUENT_TAB, STRING, ...)</dt> 
<dd><i>インスタンスメソッド</i>。 文字列 STRING を行折りする。 行末の余分な空白文字や水平タブ文字を除去し、 改行の文字列を Newline オプションで指定したものに置き換え、 テキスト末尾に改行がなければ追加する。 水平タブ文字は TabSize オプションによる幅のタブストップと見なす。 <p>ひとつめの形式では、METHOD 引数に以下のオプションを指定できる。</p> </dd>
</dl> <dl> 
<dt>&quot;FIXED&quot;</dt> 
<dd>&quot;&gt;&quot; で始まる行は行折りしない。 段落は空行で分かたれる。</dd> 
<dt>&quot;FLOWED&quot;</dt> 
<dd>RFC 3676 で定義される &quot;Format=Flowed; DelSp=Yes&quot; 形式。</dd> 
<dt>&quot;PLAIN&quot;</dt> 
<dd>初期の方法。すべての行を行折りする。</dd>
</dl> <p>ふたつめの形式は、&quot;<b>wrap()</b>&quot; in Text::Wrap に似ている。 すべての行を行折りする。段落の先頭には INITIAL_TAB を、ほかの行の先頭には SUBSEQUENT_TAB を挿入する。</p> <dl> 
<dt>$self-&gt;unfold (STRING, METHOD)</dt> 
<dd>文字列 STRING の行折りされた段落をつなぎ直してそれを返す。 <p>METHOD 引数には以下のオプションを指定できる。</p> </dd>
</dl> <dl> 
<dt>&quot;FIXED&quot;</dt> 
<dd>初期の方法。 &quot;&gt;&quot; で始まる行はつなぎ直さない。 空行を段落の区切りとみなす。</dd> 
<dt>&quot;FLOWED&quot;</dt> 
<dd>RFC 3676 で定義される &quot;Format=Flowed; DelSp=Yes&quot; 形式をつなぎ直す。</dd> 
<dt>&quot;FLOWEDSP&quot;</dt> 
<dd>RFC 3676 で定義される &quot;Format=Flowed; DelSp=No&quot; 形式をつなぎ直す。</dd>
</dl>  <h2>BUGS</h2>
<p>バグやバグのような動作は開発者に教えてください。</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Unicode-LineBreak&gt;.</p> <h2>VERSION</h2>
<p>$VERSION 変数を見てほしい。</p> <h2>SEE ALSO</h2>
<p>Unicode::LineBreak~[ja], Text::Wrap.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2012 Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
