---
title: "Juman::Fork(3)"
name: "juman-fork"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-fork/"
description: "Juman::Fork – 非同期に実行される子プロセスを生成する"
---

<p>Juman::Fork – 非同期に実行される子プロセスを生成する</p> <h2>SYNOPSIS</h2>
<pre><code> use Juman::Fork;
 $p = new Juman::Fork( "sort" );
 $p-&gt;print( "abc\n", "def\n", "ace\n" );
 $p-&gt;close;
 while( $_ = $p-&gt;getline ){
     print;
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Juman::Fork&quot; は，指定されたコマンドを fork して子プロセスとして実行 し，その標準入力への書き込みと，標準出力及び標準エラー出力からの読み出 しを行うためのモジュールです．</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( COMMAND [,ARGV] )</dt> 
<dd>&quot;Juman::Fork&quot; オブジェクトを生成します．子プロセスとして実行するコマ ンドを第1引数に指定し，第2引数以降にそのコマンドに対するコマンドライン オプションを指定します． <p>Example:</p>  <pre>   $p = new Juman::Fork( &quot;cat&quot; &quot;-n&quot; );
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>print( [STR,] )</dt> 
<dd>引数によって指定された文字列を子プロセスの標準入力に渡すメソッドです．</dd> 
<dt>printf( FORMAT [,ARG] )</dt> 
<dd>第1引数によって指定された書式に従って，指定された文字列を子プロセスの 標準入力に渡すメソッドです．</dd> 
<dt><b>getline()</b></dt> 
<dd>子プロセスの標準出力及び標準エラー出力から1行分のデータを取り出すメソッ ドです．&quot;timeout&quot; によって設定された時間以内に読み出されなければ， &quot;undef&quot; を返します．</dd> 
<dt>timeout( VAL )</dt> 
<dd>子プロセスの出力を &quot;getline&quot; メソッドによって取り出す場合のタイムアウ ト時間を設定するメソッドです．タイムアウト時間の初期値には変数 $Juman::Fork::TIMEOUT の値が使われます．</dd> 
<dt><b>alive()</b></dt> 
<dd>子プロセスが残っているか調べるメソッドです．</dd> 
<dt><b>pid()</b></dt> 
<dd>子プロセスの PID を返すメソッドです．</dd> 
<dt><b>close()</b></dt> 
<dd>子プロセスの標準入力と連結されているパイプを閉じるメソッドです．</dd> 
<dt><b>kill()</b></dt> 
<dd>子プロセスを強制終了するメソッドです．</dd>
</dl> <h2>MEMO</h2>
<p>Perl-5.8 以降の場合，子プロセスとの通信には， &quot;encoding&quot; プラグマで指 定された文字コードが使われます．</p> <h2>AUTHOR</h2>
<p>TSUCHIYA Masatoshi &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 16:</dt> 
<dd>Non-ASCII character seen before =encoding in '非同期に実行される子プロセスを生成する'. Assuming UTF-8</dd>
</dl>
