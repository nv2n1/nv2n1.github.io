---
title: "Juman::Result(3)"
name: "juman-result"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-result/"
description: "Juman::Result – 形態素解析結果オブジェクト in Juman"
---

<p>Juman::Result – 形態素解析結果オブジェクト in Juman</p> <h2>SYNOPSIS</h2>
<pre><code>  $result = new Juman::Result( "解析...\n...\nEOS\n" );</code></pre><h2>DESCRIPTION</h2>
<p>Juman による形態素解析の結果を保持するオブジェクト．</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( RESULT )</dt> 
<dd>Juman の出力を行を単位として格納されたリストに対するリファレンス RESULT を引数として呼び出すと，その形態素解析結果を表すオブジェクトを生成する．</dd> 
<dt>new ( OPTIONS )</dt> 
<dd>以下の拡張オプションを指定してコンストラクタを呼び出す．</dd>
</dl> <dl> 
<dt>result =&gt; RESULT</dt> 
<dd>Juman の出力文字列，または，その文字列を行を単位として格納されたリスト に対するリファレンスを指定する．</dd> 
<dt>pattern =&gt; STRING</dt> 
<dd>解析結果を終端するためのパターンを指定する．</dd> 
<dt>mclass =&gt; NAME</dt> 
<dd>形態素オブジェクトを指定する．無指定の場合は，&quot;Juman::Morpheme&quot; を用 いる．</dd>
</dl>  <h2>METHODS</h2>
<p>本オブジェクトは，形態素列オブジェクト &quot;Juman::MList&quot; を継承するよう 実装されている．したがって，形態素列オブジェクトに対して有効な以下のメ ソッドが利用可能である．</p>
<dl> 
<dt>mrph</dt> 
 
<dt>spec</dt> 
<dd>形態素列の全文字列を返す．Juman による出力と同じ形式の結果が得られる．</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Juman::Morpheme</li> <li>Juman::MList</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> 土屋 雅稔 &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 11:</dt> 
<dd>Non-ASCII character seen before =encoding in '形態素解析結果オブジェクト'. Assuming UTF-8</dd> 
<dt>Around line 101:</dt> 
<dd>You forgot a '=back' before '=head1'</dd> 
<dt>Around line 144:</dt> 
<dd>=over without closing =back</dd>
</dl>
