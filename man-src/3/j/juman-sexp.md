---
title: "Juman::Sexp(3)"
name: "juman-sexp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-sexp/"
description: "Juman::Sexp – S式を読み込むモジュール"
---

<p>Juman::Sexp – S式を読み込むモジュール</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use Juman::Sexp qw/ parse /;
 print &amp;Dumper( &amp;parse( file =&gt; "Noun.dic" ) );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Juman::Sexp&quot; は，Juman 辞書や設定ファイルに用いられているS式を読み込 むための関数 &quot;parse&quot; を定義している．</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>parse</dt> 
<dd>指定された対象を，S式として解析する関数．以下のオプションを受け付ける．</dd>
</dl> <dl> 
<dt>file =&gt; FILE</dt> 
<dd>解析するファイルを指定する．</dd> 
<dt>string =&gt; STRING</dt> 
<dd>解析する文字列を指定する．</dd> 
<dt>comment =&gt; STRING</dt> 
<dd>コメント開始文字列を指定する．コメントをまったく含まない対象を解析する 場合は，以下のように未定義値を指定する．  <pre>  Example:
    &amp;parse( file =&gt; &quot;example.dat&quot;, comment =&gt; undef );
    </pre> </dd> 
<dt>debug =&gt; BOOLEAN</dt> 
<dd>デバッグ用の情報を出力するように指示する．</dd>
</dl> 
<p>例えば，文字列を対象として解析する場合は，以下のように指定する．</p>

<pre>  Example:
    &amp;parse( string =&gt;
            &quot;(名詞 (普通名詞 ((読み かめ)(見出し語 亀 かめ カメ))))&quot; );
</pre>
<p>この場合，次のような解析結果が返される．</p>

<pre>    ( [ '名詞',
         [ '普通名詞',
           [ [ '読み', 'かめ' ],
             [ '見出し語', '亀', 'かめ', 'カメ' ]
           ]
         ]
       ] )
</pre> <h2>AUTHOR</h2>
<dl> 
<dt> TSUCHIYA Masatoshi &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>利用及び再配布については GPL2 または Artistic License に従ってください。</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 12:</dt> 
<dd>Non-ASCII character seen before =encoding in 'S式を読み込むモジュール'. Assuming UTF-8</dd>
</dl>
