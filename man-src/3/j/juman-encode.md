---
title: "Juman::Encode(3)"
name: "juman-encode"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-encode/"
description: "Juman::Encode – character encoding functions"
---

<p>Juman::Encode – character encoding functions</p> <h2>DESCRIPTION</h2>
<p>Perl-5.8.x は内部文字コードとして Unicode を採用している．そのため，日 本語 EUC を使っているプロセスとの入出力を行う場合や，日本語 EUC で記述 されたデータを参照する場合には，常に明示的に encode/decode を行う必要 がある．</p>
<p>このライブラリでは，そのための関数を定義している．</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$octets = encode ( $string )</dt> 
<dd>文字列を，&quot;encoding&quot; プラグマで指定されている文字コードで encode して， バイト列を得る．</dd> 
<dt>$string = decode ( $octets )</dt> 
<dd>バイト列を，&quot;encoding&quot; プラグマで指定されている文字コードで decode し て，文字列を得る．</dd> 
<dt>set_encoding ( $handle )</dt> 
<dd>指定されたファイルハンドルとの通信に，&quot;encoding&quot; プラグマで指定されて いる文字コードを使うように設定する．</dd>
</dl>
<p>いずれの関数も，&quot;encoding&quot; プラグマが指定されていない場合には，何もし ない．</p> <h2>MEMO</h2>
<p>このライブラリは，変数 &quot;${^ENCODING}&quot; を参照する必要のある関数の定義 を，一ヶ所にまとめるために導入した．なぜならば，変数 &quot;${^ENCODING}&quot; を参照しようとするコードは，Jperl-5.005 では syntax error となるためで ある．</p>

<pre>  Sample Script:
    use English qw/ $PERL_VERSION /;
    if( $PERL_VERSION &gt; 5.008 ){
        ${^ENCODING}-&gt;encode( ... );
    }
  Error Message:
    syntax error at sample.perl line 3, near &quot;{^&quot;
</pre> <h2>SEE ALSO</h2>
<ul> <li>encoding</li> <li>Encode</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> 土屋 雅稔 &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 14:</dt> 
<dd>Non-ASCII character seen before =encoding in 'は内部文字コードとして'. Assuming UTF-8</dd> 
<dt>Around line 108:</dt> 
<dd>=over without closing =back</dd>
</dl>
