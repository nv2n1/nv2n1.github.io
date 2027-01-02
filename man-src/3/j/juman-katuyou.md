---
title: "Juman::Katuyou(3)"
name: "juman-katuyou"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-katuyou/"
description: "Juman::Katuyou – 形態素オブジェクトの活用形を操作する"
---

<p>Juman::Katuyou – 形態素オブジェクトの活用形を操作する</p> <h2>DESCRIPTION</h2>
<p>形態素オブジェクト Juman::Morpheme の活用形を操作するメソッドを追加 する．</p> <h2>FILE</h2>
<p>活用形辞書 <i>JUMAN.katuyou.db</i> を参照する．この辞書は，Juman 本体に付 属している辞書 <i>JUMAN.katuyou</i> から機械的に生成され，<i>Katuyou.pm</i> と 同じディレクトリにインストールされているはずである．</p>
<p>なお，活用形辞書は BerkeleyDB 形式で作成され，DB_File モジュールを 通じてアクセスされる．juman-perl のインストール時に DB_File モジュー ルが存在しないと，辞書の作成は行われないので，本モジュールで提供される メソッドは利用できない．</p> <h2>METHODS</h2>
<dl> 
<dt>kihonkei</dt> 
<dd>形態素の基本形を返す．</dd> 
<dt>change_katuyou2 ( FORM )</dt> 
<dd>指定された活用形 <i>FORM</i> (基本形，命令形など)を持つ新たな形態素オブジェ クトを返す．指定された活用形が存在しない場合は未定義値を返す．</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Juman::Morpheme</dd>
</dl> <h2>HISTORY</h2>
<p>このモジュールは，KULM::Juman::Katuyou モジュールを原形として作成さ れた．</p> <h2>AUTHORS</h2>
<dl> 
<dt> 佐藤 理史 &lt;sato@i.kyoto-u.ac.jp&gt;</dt> 
 
<dt> 土屋 雅稔 &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 12:</dt> 
<dd>Non-ASCII character seen before =encoding in '形態素オブジェクトの活用形を操作する'. Assuming UTF-8</dd> 
<dt>Around line 135:</dt> 
<dd>=over without closing =back</dd>
</dl>
