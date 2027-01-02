---
title: "Juman::Simple(3)"
name: "juman-simple"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-simple/"
description: "Juman::Simple – 形態素解析を行うモジュール"
---

<p>Juman::Simple – 形態素解析を行うモジュール</p> <h2>DESCRIPTION</h2>
<p>&quot;Juman::Simple&quot; は，Juman を用いて形態素解析を行う関数 &quot;juman&quot; を定 義するモジュールである．</p>
<p>このモジュールを使うと，&quot;Juman&quot; モジュールを簡単に，しかし制限された 形で利用することができる．例えば，このモジュールは，最初に作成した &quot;Juman&quot; オブジェクトを再利用するので，オプションの途中変更などはでき ない．より高度な設定で形態素解析を行う必要がある場合は，&quot;Juman&quot; モジュー ルを直接呼び出すこと．</p> <h2>FUNCTION</h2>
<dl> 
<dt>juman ($str)</dt> 
<dd>指定された文字列を対象として形態素解析を行う関数．&quot;Juman::Result&quot; オ ブジェクトを返す．  <pre>  Example:
    use Juman::Simple;
    $result = &amp;juman( &quot;この文を形態素解析してください．&quot; );
    print $result-&gt;all();
    </pre> <p>形態素解析のオプションを変更する場合は，&quot;use&quot; の時点で指定しておく．</p>  <pre>  Example:
    use Juman::Simple -Option =&gt; &quot;-B -e2&quot;;
    $result = &amp;juman( &quot;この文を形態素解析してください．&quot; );
    print $result-&gt;all();
    </pre> <p>オプションには，&quot;Juman::new&quot; の受け付けるオプションと同じものが指定で きる．</p> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Juman</li> <li>Juman::Result</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> 土屋 雅稔 &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 12:</dt> 
<dd>Non-ASCII character seen before =encoding in '形態素解析を行うモジュール'. Assuming UTF-8</dd> 
<dt>Around line 87:</dt> 
<dd>=over without closing =back</dd>
</dl>
