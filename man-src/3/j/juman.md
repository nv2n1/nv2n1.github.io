---
title: "Juman(3)"
name: "juman"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman/"
description: "Juman – 形態素解析を行うモジュール"
---

<p>Juman -	形態素解析を行うモジュール</p> <h2>SYNOPSIS</h2>
<pre><code> use Juman;
 $juman = new Juman;
 $result = $juman-&gt;analysis( "この文を形態素解析してください．" );
 print $result-&gt;all();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Juman&quot; は，形態素解析器 JUMAN を Perl から利用するためのモジュールで ある．</p>
<p>単純に形態素解析を行うだけならば、&quot;Juman::Simple&quot; が利用できる． &quot;Juman::Simple&quot; は，&quot;Juman&quot; モジュールのラッパーであり，より簡単に形 態素解析器を利用できるように設計されている．</p> <h2>CONSTRUCTOR</h2>
<p>&quot;Juman&quot; オブジェクトを生成するコンストラクタは，以下の引数を受け付け る．</p> <h3>Synopsis</h3>
<pre>    $juman = new Juman
               [ -Server        =&gt; string,]
               [ -Port          =&gt; integer,]
               [ -Command       =&gt; string,]
               [ -Timeout       =&gt; integer,]
               [ -Option        =&gt; string,]
               [ -Rcfile        =&gt; filename,]
               [ -IgnorePattern =&gt; string,]
</pre> <h3>Options</h3>
<p>各引数の意味は次の通り．</p><p>-Server</p>
<p>JUMAN サーバーのホスト名．省略された場合は，環境変数 &quot;JUMANSERVER&quot; で 指定されたサーバーが利用される．環境変数も指定されていない場合は， Juman を子プロセスとして呼び出す．</p>
<p>-Port</p>
<p>サーバーのポート番号．</p>
<p>-Command</p>
<p>Juman の実行ファイル名．Juman サーバーを利用しない場合に参照される．</p>
<p>-Timeout</p>
<p>サーバーまたは子プロセスと通信する時の待ち時間．</p>
<p>-Option</p>
<p>JUMAN を実行する際のコマンドライン引数．省略した場合は， $Juman::DEFAULT{option} の値が用いられる．</p>
<p>ただし，設定ファイルを指定する &quot;-r&quot; オプションと，KNP によって無視さ れる行頭パターンを指定する &quot;-i&quot; オプションについては，それぞれ個別に &quot;-Rcfile&quot;, &quot;-IgnorePattern&quot; によって指定するべきである．</p>
<p>-Rcfile</p>
<p>JUMAN の設定ファイルを指定するオプション．</p>
<p>このオプションと，Juman サーバーの利用は両立しないことが多い．特に，サー バーが利用している辞書と違う辞書を指定している設定ファイルは，意図した 通りには動作しない．</p>
<p>-IgnorePattern</p>
<p>JUMAN によって無視される行頭パターン．</p> <h2>METHODS</h2>
<dl> 
<dt>analysis( STR )</dt> 
<dd>指定された文字列 STR を形態素解析し，その結果を &quot;Juman::Result&quot; オブ ジェクトとして返す．</dd> 
<dt>juman ( STR )</dt> 
<dd>&quot;analysis&quot; の別名．</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>JUMANSERVER</dt> 
<dd>環境変数 &quot;JUMANSERVER&quot; が設定されている場合は，指定されているホストを Juman サーバーとして利用する．</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Juman::Result</li> <li>Juman::Simple</li>
</ul> <h2>HISTORY</h2>
<p>This module is the completely rewritten version of the original module written by Taku Kudoh &lt;taku-ku@is.aist-nara.ac.jp&gt;.</p> <h2>AUTHOR</h2>
<dl> 
<dt> TSUCHIYA Masatoshi &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>利用及び再配布については GPL2 または Artistic License に従ってください。</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 13:</dt> 
<dd>Non-ASCII character seen before =encoding in '形態素解析を行うモジュール'. Assuming UTF-8</dd> 
<dt>Around line 49:</dt> 
<dd>You can't have =items (as at line 53) unless the first thing after the =over is an =item</dd>
</dl>
