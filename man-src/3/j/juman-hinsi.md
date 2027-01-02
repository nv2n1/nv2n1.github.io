---
title: "Juman::Hinsi(3)"
name: "juman-hinsi"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-hinsi/"
description: "Juman::Hinsi – Juman 品詞体系を扱うライブラリ"
---

<p>Juman::Hinsi – Juman 品詞体系を扱うライブラリ</p> <h2>SYNOPSIS</h2>
<pre><code> use Juman::Hinsi qw/ get_hinsi_id /;
 $id = &amp;get_hinsi_id( '名詞' );</code></pre><h2>DESCRIPTION</h2>
<p>Juman 品詞体系の情報を得るための関数を提供するライブラリである．</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>get_hinsi ( ID )</dt> 
<dd>品詞番号から品詞を得る</dd> 
<dt>get_hinsi_id ( STR )</dt> 
<dd>品詞から品詞番号を得る</dd> 
<dt>get_bunrui ( HINSI, ID )</dt> 
<dd>細分類番号から細分類を得る</dd> 
<dt>get_bunrui_id ( HINSI, STR )</dt> 
<dd>細分類から細分類番号を得る</dd> 
<dt>get_type ( ID )</dt> 
<dd>活用型番号から活用型を得る</dd> 
<dt>get_type_id ( STR )</dt> 
<dd>活用型から活用型番号を得る</dd> 
<dt>get_form ( TYPE, ID )</dt> 
<dd>活用型と活用形番号から活用形を得る</dd> 
<dt>get_form_id ( TYPE, STR )</dt> 
<dd>活用型と活用形から活用形番号を得る</dd>
</dl> <h2>NOTES</h2>
<p>&quot;Juman&quot; オブジェクトのメソッドとして利用することもできる．</p>

<pre>  Example:
     use Juman;
     $juman = new Juman();
     $id = $juman-&gt;get_hinsi_id( '名詞' );
</pre> <h2>SEE ALSO</h2>
<ul> <li>Juman</li> <li>Juman::Grammar</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> 土屋 雅稔 &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 15:</dt> 
<dd>Non-ASCII character seen before =encoding in '品詞体系を扱うライブラリ'. Assuming UTF-8</dd>
</dl>
