---
title: "POD2::JA::Unicode::LineBreak(3)"
name: "pod2-ja-unicode-linebreak"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-ja-unicode-linebreak/"
description: "Unicode::LineBreak~[ja] – UAX #14 Unicode 行分割アルゴリズム"
---

<p>Unicode::LineBreak~[ja] – UAX #14 Unicode 行分割アルゴリズム</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::LineBreak;
    $lb = Unicode::LineBreak-&gt;new();
    $broken = $lb-&gt;break($string);</code></pre><h2>DESCRIPTION</h2>
<p>Unicode::LineBreak は、Unicode 標準の附属書14 [UAX #14] で述べる Unicode 行分割アルゴリズムを実行する。 分割位置を決定する際に、附属書11 [UAX #11] で定義される East_Asian_Width 参考特性も考慮する。</p> <h3>用語</h3>
<p>便宜的に以下の用語を使う。</p>
<p><b>強制分割</b>〔mandatory break〕は、基本規則で定められており、周囲の文字に関係なく義務的に実行される行分割動作。 <b>任意分割</b>は、基本規則で認められており、ユーザが実行すると決めた場合に行われる行分割動作。 [UAX #14] で定義される任意分割には<b>直接分割</b>〔direct break〕と<b>間接分割</b>〔indirect break〕とがある。</p>
<p><b>音素文字的な文字</b>〔alphabetic characters〕は、通常、他の文字が分割の機会を与えないかぎり、文字同士の間で行分割できない文字。 <b>表語文字的な文字</b>〔ideographic characters〕は、通常、その前後で行分割できる文字。 [UAX #14] では音素文字的な文字のほとんどを AL に、表語文字的な文字のほとんどを ID に分類している (これらの用語は文字学の観点からすれば不正確である)。 若干の用字系では、個々の文字からは分割位置が明確にならないため、辞書による発見的方法を用いる。</p>
<p>文字列の<b>桁数</b>は、文字列に含まれる文字の数と等しいとはかぎらない。 個々の文字は<b>広い</b>〔wide〕か、<b>狭い</b>〔narrow〕か、前進を伴わない〔nonspacing〕かのいずれかであり、各々 2 桁、1 桁、0 桁を占める。 若干の文字は、使われる文脈によって広くも狭くもなり得る。 カスタマイズによって、文字はより多様な幅を持ちうる。</p> <h2>PUBLIC INTERFACE</h2> <h3>行の分割</h3>
<dl> 
<dt>new ([KEY =&gt; VALUE, ...])</dt> 
<dd><i>コンストラクタ</i>。 KEY =&gt; VALUE の対については &quot;オプション&quot; を参照。</dd> 
<dt>break (STRING)</dt> 
<dd><i>インスタンスメソッド</i>。 Unicode 文字列 STRING を分割し、それを返す。 配列コンテクストでは、結果の各行の配列を返す。</dd> 
<dt>break_partial (STRING)</dt> 
<dd><i>インスタンスメソッド</i>。 <b>break()</b> と同じだが、文字列を少しずつ追加して入力する場合。 入力が完了したことを示すには、STRING 引数に &quot;undef&quot; を与える。</dd> 
<dt>config (KEY)</dt> 
 
<dt>config (KEY =&gt; VALUE, ...)</dt> 
<dd><i>インスタンスメソッド</i>。 設定を取得または変更する。 KEY =&gt; VALUE の対については &quot;オプション&quot; を参照。</dd> 
<dt>copy</dt> 
<dd><i>コピーコンストラクタ</i>。 オブジェクトインスタンスの複製をつくる。</dd>
</dl> <h3>情報の取得</h3>
<dl> 
<dt>breakingRule (BEFORESTR, AFTERSTR)</dt> 
<dd><i>インスタンスメソッド</i>。 文字列 BEFORESTR と AFTERSTR の間での行分割動作を得る。 返値については &quot;定数&quot; を参照。 <p><b>注</b>: このメソッドは、行分割のおおまかな動作を表す値を返すにすぎない。 実際のテキストを行折りするには、<b>break()</b> 等のメソッドを使ってほしい。</p> </dd> 
<dt>context ([Charset =&gt; CHARSET], [Language =&gt; LANGUAGE])</dt> 
<dd><i>関数</i>。 キャラクタセット CHARSET および言語コード LANGUAGE から、それを使う言語/地域の文脈を得る。</dd>
</dl> <h3>オプション</h3>
<p>&quot;new&quot;、&quot;config&quot; の両メソッドには以下の対を指定できる。 桁数の算出 ([<b>E</b>])、書記素クラスタ分節 ([<b>G</b>]) (Unicode::GCString~[ja] も参照)、行分割動作 ([<b>L</b>]) に影響するものがある。</p>
<dl> 
<dt>BreakIndent =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] 行頭の SPACE の並び (インデント) の後では常に分割を許す。 [UAX #14] は SPACE のこのような用法を考慮していない。 初期値は &quot;YES&quot;。 <p><b>注</b>: このオプションはリリース 1.011 で導入された。</p> </dd> 
<dt>CharMax =&gt; NUMBER</dt> 
<dd>[<b>L</b>] 行に含みうる最大の文字数。行末の空白文字と改行の文字列を除く。 文字数は一般に行の長さを表さないことに注意。 初期値は 998。 0 にはできない。</dd> 
<dt>ColMin =&gt; NUMBER</dt> 
<dd>[<b>L</b>] 任意分割された行の、改行の文字列と行末の空白文字を含めない最小桁数。 初期値は 0。</dd> 
<dt>ColMax =&gt; NUMBER</dt> 
<dd>[<b>L</b>] 行の、改行の文字列と行末の空白文字を含めない最大桁数。つまり、行の最大長。 初期値は 76。</dd>
</dl>
<p>&quot;Urgent&quot; オプションおよび &quot;ユーザ定義の行分割動作&quot; も参照。</p>
<dl> 
<dt>ComplexBreaking =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] 東南アジアの複雑な文脈で、発見的な行折りを行う。 初期値は、東南アジアの表記体系での単語分節が有効なら &quot;YES&quot;。</dd> 
<dt>Context =&gt; CONTEXT</dt> 
<dd>[<b>E</b>][<b>L</b>] 言語/地域の文脈を指定する。 現在使える文脈は &quot;EASTASIAN&quot; か &quot;NONEASTASIAN&quot;。 初期の文脈は &quot;NONEASTASIAN&quot;。 <p>&quot;EASTASIAN&quot; 文脈では、East_Asian_Width 特性が曖昧 (A) であれば「広い」文字とみなし、行分割特性が AI であれば表語文字的 (ID) とみなす。</p> <p>&quot;NONEASTASIAN&quot; 文脈では、East_Asian_Width 特性が曖昧 (A) であれば「狭い」文字とみなし、行分割特性が AI であれば音素文字的 (AL) とみなす。</p> </dd> 
<dt>EAWidth =&gt; &quot;[&quot; ORD &quot;=&gt;&quot; PROPERTY &quot;]&quot;</dt> 
 
<dt>EAWidth =&gt; &quot;undef&quot;</dt> 
<dd>[<b>E</b>] 個々の文字の East_Asian_Width 特性を手直しする。 ORD は文字の UCS インデクス値か、それらの配列への参照。 PROPERTY は East_Asian_Width 特性値か拡張値のいずれか (&quot;定数&quot; を参照)。 このオプションは複数回指定できる。 &quot;undef&quot; を指定すると、それまでの手直しをすべて取り消す。 <p>初期値では、East_Asian_width 特性の手直しはしない。 &quot;文字の特性の手直し&quot; も参照。</p> </dd> 
<dt>Format =&gt; METHOD</dt> 
<dd>[<b>L</b>] 分割した行を整形する方法を指定する。</dd>
</dl> <dl> 
<dt>&quot;SIMPLE&quot;</dt> 
<dd>初期の方法。 任意分割の位置に改行を挿入するだけ。</dd> 
<dt>&quot;NEWLINE&quot;</dt> 
<dd>&quot;Newline&quot; オプションで指定したもので改行を置き換える。 改行の前とテキスト終端の空白文字を除去する。 テキスト終端に改行がなければ追加する。</dd> 
<dt>&quot;TRIM&quot;</dt> 
<dd>任意分割の位置に改行を挿入する。 改行の前の空白文字を除去する。</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>なにもしない (改行の挿入も)。</dd> 
<dt>サブルーチンへの参照</dt> 
<dd>&quot;行の整形&quot; を参照。</dd>
</dl> 
<dl> 
<dt>HangulAsAL =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] ハングル音節とハングル連結チャモ〔conjoining jamo〕を音素文字的な文字 (AL) と扱う。 初期値は &quot;NO&quot;。</dd> 
<dt>LBClass =&gt; &quot;[&quot; ORD &quot;=&gt;&quot; CLASS &quot;]&quot;</dt> 
 
<dt>LBClass =&gt; &quot;undef&quot;</dt> 
<dd>[<b>G</b>][<b>L</b>] 個々の文字の行分割特性 (分類) を手直しする。 ORD は文字の UCS インデクス値か、それらの配列への参照。 CLASS は行分割特性値のいずれか (&quot;定数&quot; を参照)。 このオプションは複数回指定できる。 &quot;undef&quot; を指定すると、それまでの手直しをすべて取り消す。 <p>初期値では、行分割特性の手直しはしない。 &quot;文字の特性の手直し&quot; も参照。</p> </dd> 
<dt>LegacyCM =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>G</b>][<b>L</b>] 前に空白文字がついた結合文字を単独の結合文字 (ID) と扱う。 Unicode 5.0 版からは、空白文字のこのような使いかたは推奨されない。 初期値は &quot;YES&quot;。</dd> 
<dt>Newline =&gt; STRING</dt> 
<dd>[<b>L</b>] 改行の文字列とする Unicode 文字列。 初期値は &quot;\n&quot;。</dd> 
<dt>Prep =&gt; METHOD</dt> 
<dd>[<b>L</b>] ユーザ定義の行分割動作を追加する。 このオプションは複数回指定できる。 METHOD には以下のものを指定できる。</dd>
</dl> <dl> 
<dt>&quot;NONBREAKURI&quot;</dt> 
<dd>URI を分割しない。</dd> 
<dt>&quot;BREAKURI&quot;</dt> 
<dd>URI を、印刷物に適した規則で分割する。 詳しくは [CMOS] の 6.17 節と 17.11 節を参照。</dd> 
<dt>&quot;[&quot; REGEX, SUBREF &quot;]&quot;</dt> 
<dd>正規表現 REGEX にマッチする文字列を、SUBREF で参照されるサブルーチンで分割する。 詳細は &quot;ユーザ定義の行分割動作&quot; を参照。</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>それまでに追加した動作をすべて取り消す。</dd>
</dl> 
<dl> 
<dt>Sizing =&gt; METHOD</dt> 
<dd>[<b>L</b>] 文字列の長さを算出する方法を指定する。 以下のオプションが使える。</dd>
</dl> <dl> 
<dt>&quot;UAX11&quot;</dt> 
<dd>初期の方法。 組み込みの文字データベースによって文字の桁数を算出する。</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>文字列に含まれる書記素クラスタ (Unicode::GCString 参照) の数を返す。</dd> 
<dt>サブルーチンへの参照</dt> 
<dd>&quot;文字列長の算出&quot; を参照。</dd>
</dl> <p>&quot;ColMax&quot;、&quot;ColMin&quot;、&quot;EAWidth&quot; オプションも参照。</p> <dl> 
<dt>Urgent =&gt; METHOD</dt> 
<dd>[<b>L</b>] 長すぎる行の扱いかたを指定する。 以下のオプションが使える。</dd>
</dl> <dl> 
<dt>&quot;CROAK&quot;</dt> 
<dd>エラーメッセージを出力して死ぬ。</dd> 
<dt>&quot;FORCE&quot;</dt> 
<dd>長すぎる文字列を無理やり分割する。</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>初期の方法。 長すぎる文字列も分割しない。</dd> 
<dt>サブルーチンへの参照</dt> 
<dd>&quot;ユーザ定義の行分割動作&quot; を参照。</dd>
</dl> 
<dl> 
<dt>ViramaAsJoiner =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>G</b>] ヴィラーマ記号 (ヒンディ語では「ハラント」、クメール文字での「脚」) とそれに続く字とを分離しない。 初期値は &quot;YES&quot;。 <b>注</b>: このオプションはリリース 2011.001_29 で導入された。 以前のリリースでは &quot;NO&quot; に固定であった。 これは、[UAX #29] で定義する「初期の」書記素クラスタには含まれない仕様である。</dd>
</dl> <h3>定数</h3>
<dl> 
<dt>&quot;EA_Na&quot;, &quot;EA_N&quot;, &quot;EA_A&quot;, &quot;EA_W&quot;, &quot;EA_H&quot;, &quot;EA_F&quot;</dt> 
<dd>[UAX #11] で定義される 6 つの East_Asian_Width 特性値。 狭 (Na)、中立 (N)、曖昧 (A)、広 (W)、半角 (H)、全角 (F)。</dd> 
<dt>&quot;EA_Z&quot;</dt> 
<dd>前進を伴わない文字の East_Asian_Width 特性の値。 <p><b>注</b>: この「前進を伴わない」値は当モジュールによる拡張であり、 [UAX #11] の一部ではない。</p> </dd> 
<dt>&quot;LB_BK&quot;, &quot;LB_CR&quot;, &quot;LB_LF&quot;, &quot;LB_NL&quot;, &quot;LB_SP&quot;, &quot;LB_OP&quot;, &quot;LB_CL&quot;, &quot;LB_CP&quot;, &quot;LB_QU&quot;, &quot;LB_GL&quot;, &quot;LB_NS&quot;, &quot;LB_EX&quot;, &quot;LB_SY&quot;, &quot;LB_IS&quot;, &quot;LB_PR&quot;, &quot;LB_PO&quot;, &quot;LB_NU&quot;, &quot;LB_AL&quot;, &quot;LB_HL&quot;, &quot;LB_ID&quot;, &quot;LB_IN&quot;, &quot;LB_HY&quot;, &quot;LB_BA&quot;, &quot;LB_BB&quot;, &quot;LB_B2&quot;, &quot;LB_CB&quot;, &quot;LB_ZW&quot;, &quot;LB_CM&quot;, &quot;LB_WJ&quot;, &quot;LB_H2&quot;, &quot;LB_H3&quot;, &quot;LB_JL&quot;, &quot;LB_JV&quot;, &quot;LB_JT&quot;, &quot;LB_SG&quot;, &quot;LB_AI&quot;, &quot;LB_CJ&quot;, &quot;LB_SA&quot;, &quot;LB_XX&quot;, &quot;LB_RI&quot;</dt> 
<dd>[UAX #14] で定義される 40 の行分割特性値 (分類)。 <p><b>注</b>: 特性値 CP はUnicode 5.2.0版で導入された。 特性値 HL と CJ はUnicode 6.1.0版で導入された。 特性値 RI は Unicode 6.2.0版で導入された。</p> </dd> 
<dt>&quot;MANDATORY&quot;, &quot;DIRECT&quot;, &quot;INDIRECT&quot;, &quot;PROHIBITED&quot;</dt> 
<dd>行分割動作を表す 4 つの値。 強制分割。直接分割も間接分割も認める。間接分割を認めるが直接分割は禁ずる。分割を禁ずる。</dd> 
<dt>&quot;Unicode::LineBreak::SouthEastAsian::supported&quot;</dt> 
<dd>東南アジアの表記体系のための単語分節機能が有効かどうかを示すフラグ。 この機能が有効になっていれば、空でない文字列。 そうでなければ &quot;undef&quot;。 <p><b>注</b>: 現リリースでは現代タイ語のタイ文字にのみ対応している。</p> </dd> 
<dt>&quot;UNICODE_VERSION&quot;</dt> 
<dd>このモジュールが参照する Unicode 標準の版を示す文字列。</dd>
</dl> <h2>CUSTOMIZATION</h2> <h3>行の整形</h3>
<p>&quot;Format&quot; オプションにサブルーチンへの参照を指定する場合、そのサブルーチンは 3 つの引数を取らなければならない。</p>

<pre>    $修正後 = &amp;サブルーチン(SELF, EVENT, STR);
</pre>
<p>SELF は Unicode::LineBreak オブジェクト、EVENT はサブルーチンが呼ばれた文脈を表す文字列、STR は分割位置の前または後の Unicode 文字列の断片。</p>

<pre>    EVENT |駆動の契機           |STR
    -----------------------------------------------------------------
    &quot;sot&quot; |テキスト先頭         |最初の行の断片
    &quot;sop&quot; |強制分割の後         |次の行の断片
    &quot;sol&quot; |任意分割の後         |続きの行の断片
    &quot;&quot;    |分割の直前           |行全体 (終端の空白文字を除く)
    &quot;eol&quot; |任意分割             |分割位置の前の空白文字
    &quot;eop&quot; |強制分割             |改行とその前の空白文字
    &quot;eot&quot; |テキスト終端         |テキスト終端の空白文字 (と改行)
    -----------------------------------------------------------------
</pre>
<p>サブルーチンは、テキストの断片を修正して返さなければならない。なにも修正しなかったことを示すには、&quot;undef&quot; を返せばよい。 なお、&quot;sot&quot;、&quot;sop&quot;、&quot;sol&quot; の文脈での修正はその後の分割位置の決定に影響するが、ほかの文脈での修正は影響しない。</p>
<p><b>注意</b>: 文字列の引数は実際には書記素クラスタ列である。 Unicode::GCString~[ja] 参照。</p>
<p>たとえば次のコードは、行末の空白を取り除いて行折りをする。</p>

<pre>    sub fmt {
        if ($_[1] =~ /^eo/) {
            return &quot;\n&quot;;
        }
        return undef;
    }
    my $lb = Unicode::LineBreak-&gt;new(Format =&gt; \&amp;fmt);
    $output = $lb-&gt;break($text);
</pre> <h3>ユーザ定義の行分割動作</h3>
<p>任意分割によって生じる行が CharMax、ColMax、ColMin のいずれかの制限を超えると見込まれるときは、引き続く文字列に対して<b>緊急分割</b>を実行できる。 &quot;Urgent&quot; オプションにサブルーチンへの参照を指定する場合、そのサブルーチンは 2 つの引数を取らなければならない。</p>

<pre>    @分割後 = &amp;サブルーチン(SELF, STR);
</pre>
<p>SELF は Unicode::LineBreak オブジェクト、STR は分割すべき Unicode 文字列。</p>
<p>サブルーチンは、文字列 STR を分割した結果の配列を返さなければならない。</p>
<p><b>注意</b>: 文字列の引数は実際には書記素クラスタ列である。 Unicode::GCString~[ja] 参照。</p>
<p>たとえば次のコードは、若干の化学物質 (チチンのような) の名称にハイフンを挿入し、行折りできるようにする。</p>

<pre>    sub hyphenize {
        return map {$_ =~ s/yl$/yl-/; $_} split /(\w+?yl(?=\w))/, $_[1];
    }
    my $lb = Unicode::LineBreak-&gt;new(Urgent =&gt; \&amp;hyphenize);
    $output = $lb-&gt;break(&quot;Methionylthreonylthreonylglutaminylarginyl...&quot;);
</pre>
<p>&quot;Prep&quot; オプションに [REGEX, SUBREF] の配列参照を指定する場合、サブルーチンは 2 つの引数を取らなければならない。</p>

<pre>    @分割後 = &amp;サブルーチン(SELF, STR);
</pre>
<p>SELF は Unicode::LineBreak オブジェクト、STR は REGEX にマッチする分割すべき Unicode 文字列。</p>
<p>サブルーチンは、文字列 STR を分割した結果の配列を返さなければならない。</p>
<p>たとえば次のコードは、HTTP URL を [CMOS] の規則を用いて分割する。</p>

<pre>    my $url = qr{http://[\x21-\x7E]+}i;
    sub breakurl {
        my $self = shift;
        my $str = shift;
        return split m{(?&lt;=[/]) (?=[^/]) |
                       (?&lt;=[^-.]) (?=[-~.,_?\#%=&amp;]) |
                       (?&lt;=[=&amp;]) (?=.)}x, $str;
    }
    my $lb = Unicode::LineBreak-&gt;new(Prep =&gt; [$url, \&amp;breakurl]);
    $output = $lb-&gt;break($string);
</pre>
<p><i>状態の保存</i></p>
<p>Unicode::LineBreak オブジェクトはハッシュ参照としてふるまう。 任意の要素を、オブジェクトの存在期間中保存できる。</p>
<p>たとえば次のコードは、段落を空行で分ける。</p>

<pre>    sub paraformat {
        my $self = shift;
        my $action = shift;
        my $str = shift;
        
        if ($action eq 'sot' or $action eq 'sop') {
            $self-&gt;{'line'} = '';
        } elsif ($action eq '') {
            $self-&gt;{'line'} = $str;
        } elsif ($action eq 'eol') {
            return &quot;\n&quot;;
        } elsif ($action eq 'eop') {
            if (length $self-&gt;{'line'}) {
                return &quot;\n\n&quot;;
            } else {
                return &quot;\n&quot;;
            }
        } elsif ($action eq 'eot') {
            return &quot;\n&quot;;
        }
        return undef;
    }
    my $lb = Unicode::LineBreak-&gt;new(Format =&gt; \&amp;paraformat);
    $output = $lb-&gt;break($string);
</pre> <h3>文字列長の算出</h3>
<p>&quot;Sizing&quot; オプションにサブルーチンへの参照を指定する場合、そのサブルーチンは 5 つの引数を取らなければならない。</p>

<pre>    $桁数 = &amp;サブルーチン(SELF, LEN, PRE, SPC, STR);
</pre>
<p>SELF は Unicode::LineBreak オブジェクト、LEN は先行する文字列の長さ、PRE は先行する Unicode 文字列、SPC は追加される空白文字、STR は処理する Unicode 文字列。</p>
<p>サブルーチンは &quot;PRE.SPC.STR&quot; の桁数を算出して返さなければならない。 桁数は整数でなくてもよい。桁数の単位は随意に選べるが、&quot;ColMin&quot; オプションおよび &quot;ColMax&quot; オプションのそれと一致させなければならない。</p>
<p><b>注意</b>: 文字列の引数は実際には書記素クラスタ列である。 Unicode::GCString~[ja] 参照。</p>
<p>たとえば次のコードは、行に 8 桁ごとのタブストップがあるものとして処理する。</p>

<pre>    sub tabbedsizing {
        my ($self, $cols, $pre, $spc, $str) = @_;
     
        my $spcstr = $spc.$str;
        while ($spcstr-&gt;lbc == LB_SP) {
            my $c = $spcstr-&gt;item(0);
            if ($c eq &quot;\t&quot;) {
                $cols += 8 - $cols % 8;
            } else {
                $cols += $c-&gt;columns;
            }
            $spcstr = $spcstr-&gt;substr(1);
        }
        $cols += $spcstr-&gt;columns;
        return $cols;
    };
    my $lb = Unicode::LineBreak-&gt;new(LBClass =&gt; [ord(&quot;\t&quot;) =&gt; LB_SP],
                                     Sizing =&gt; \&amp;tabbedsizing);
    $output = $lb-&gt;break($string);
</pre> <h3>文字の特性の手直し</h3>
<p>&quot;LBClass&quot; オプションおよび &quot;EAWidth&quot; オプションで個々の文字の行分割特性 (分類) や East_Asian_Width 特性を手直しできる。その際に便利な定数をいくつか定義してある。</p>
<p><i>行分割特性</i></p>
<p>仮名などの行頭禁則文字</p>
<p>初期値では、若干の仮名や仮名に準ずるものを行頭禁則文字 (NS または CJ) と扱う。 以下の対を LBClass オプションに指定すれば、これらの文字を通常の表語文字的な文字 (ID) と扱える。</p>
<dl> 
<dt>&quot;KANA_NONSTARTERS() =&gt; LB_ID&quot;</dt> 
<dd>下記の文字すべて。</dd> 
<dt>&quot;IDEOGRAPHIC_ITERATION_MARKS() =&gt; LB_ID&quot;</dt> 
<dd>表語文字的な繰り返し記号。 U+3005 繰返し記号、U+303B ゆすり点、U+309D 平仮名繰返し記号、U+309E 平仮名繰返し記号 (濁点)、U+30FD 片仮名繰返し記号、U+30FE 片仮名繰返し記号 (濁点)。 <p>注。仮名ではないものもある。</p> </dd> 
<dt>&quot;KANA_SMALL_LETTERS() =&gt; LB_ID&quot;</dt> 
 
<dt>&quot;KANA_PROLONGED_SOUND_MARKS() =&gt; LB_ID&quot;</dt> 
<dd>小書き仮名。 小書き平仮名 U+3041 ぁ, U+3043 ぃ, U+3045 ぅ, U+3047 ぇ, U+3049 ぉ, U+3063 っ, U+3083 ゃ, U+3085 ゅ, U+3087 ょ, U+308E ゎ, U+3095 ゕ, U+3096 ゖ。 小書き片仮名 U+30A1 ァ, U+30A3 ィ, U+30A5 ゥ, U+30A7 ェ, U+30A9 ォ, U+30C3 ッ, U+30E3 ャ, U+30E5 ュ, U+30E7 ョ, U+30EE ヮ, U+30F5 ヵ, U+30F6 ヶ。 片仮名表音拡張 U+31F0 ㇰ - U+31FF ㇿ。 小書き片仮名 (代替名称) U+FF67 ｧ - U+FF6F ｯ。 <p>長音記号。 U+30FC 長音記号、U+FF70 長音記号 (代替名称)。</p> <p>注。これらの文字は行頭禁則文字と扱われることも、通常の表語文字的な文字と扱われることもある。[JIS X 4051] 6.1.1、[JLREQ] 3.1.7 や [UAX14] を参照。</p> <p>注。U+3095 ゕ, U+3096 ゖ, U+30F5 ヵ, U+30F6 ヶ は仮名ではないとされる。</p> </dd> 
<dt>&quot;MASU_MARK() =&gt; LB_ID&quot;</dt> 
<dd>U+303C ます記号。 <p>注。この文字は仮名ではないが、通常 &quot;ます&quot; や &quot;マス&quot; の略記として用いられる。</p> <p>注。この文字は [UAX #14] では行頭禁則文字 (NS) に分類されるが、[JIS X 4051] や [JLREQ] では文字クラス (13) や cl-19 (ID に相当) に分類される。</p> </dd>
</dl>
<p>曖昧な引用符</p>
<p>初期値では、若干の記号を曖昧な引用符 (QU) と扱う。</p>
<dl> 
<dt>&quot;BACKWARD_QUOTES() =&gt; LB_OP, FORWARD_QUOTES() =&gt; LB_CL&quot;</dt> 
<dd>ある言語 (オランダ語、英語、イタリア語、ポルトガル語、スペイン語、トルコ語、 および東アジアの多くの言語) では、開き記号に 9 が回転した形状の引用符 (‘ “) を、閉じ記号に 9 の形状の引用符 (’ ”) を用いる。</dd> 
<dt>&quot;FORWARD_QUOTES() =&gt; LB_OP, BACKWARD_QUOTES() =&gt; LB_CL&quot;</dt> 
<dd>ほかの言語 (チェコ語、ドイツ語、スロヴァク語) では、9 の形状の引用符 (’ ”) を開き記号に、9 が回転した形状の引用符 (‘ “) を閉じ記号に用いる。</dd> 
<dt>&quot;BACKWARD_GUILLEMETS() =&gt; LB_OP, FORWARD_GUILLEMETS() =&gt; LB_CL&quot;</dt> 
<dd>フランス語、ギリシャ語、ロシア語などでは、左向きのギュメ (« ‹) を開き記号に、右向きのギュメ (» ›) を閉じ記号に用いる。</dd> 
<dt>&quot;FORWARD_GUILLEMETS() =&gt; LB_OP, BACKWARD_GUILLEMETS() =&gt; LB_CL&quot;</dt> 
<dd>ドイツ語やスロヴァク語では、右向きのギュメ (» ›) を開き記号に、左向きのギュメ (« ‹) を閉じ記号に用いる。</dd>
</dl>
<p>デーン語、フィン語、ノルウェー語、スウェーデン語では、9 の形状の引用符や 右向きのギュメ (’ ” » ›) を開き記号にも閉じ記号にも用いる。</p>
<p>和字間隔</p>
<dl> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_BA&quot;</dt> 
<dd>U+3000 和字間隔が行頭に来ないようにする。 これが初期の挙動である。</dd> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_ID&quot;</dt> 
<dd>和字間隔が行頭に来ることがある。 Unicode 6.2以前はこれが初期の挙動であった。</dd> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_SP&quot;</dt> 
<dd>和字間隔が行頭に来ず、行末でははみ出すようにする。</dd>
</dl>
<p><i>East_Asian_Width 特性</i></p>
<p>ラテン、ギリシア、キリルの各用字系では、特定の文字が曖昧 (A) の East_Asian_Width 特性を持っている。このため、こういった文字は &quot;EASTASIAN&quot; 文脈で広い文字と扱われる。 &quot;EAWidth =&gt; [ AMBIGUOUS_&quot;*&quot;() =&gt; EA_N ]&quot; と指定することで、そのような文字を常に狭い文字と扱う。</p>
<dl> 
<dt>&quot;AMBIGUOUS_ALPHABETICS() =&gt; EA_N&quot;</dt> 
<dd>下記の文字すべてを East_Asian_Width 特性 N (中立) の文字と扱う。</dd> 
<dt>&quot;AMBIGUOUS_CYRILLIC() =&gt; EA_N&quot;</dt> 
 
<dt>&quot;AMBIGUOUS_GREEK() =&gt; EA_N&quot;</dt> 
 
<dt>&quot;AMBIGUOUS_LATIN() =&gt; EA_N&quot;</dt> 
<dd>曖昧 (A) の幅を持つキリル、ギリシア、ラテン用字系の文字を中立 (N) の文字と扱う。</dd>
</dl>
<p>いっぽう、東アジアの符号化文字集合に対する多くの実装でたびたび広い文字に描画されてきたにもかかわらず、Unicode 標準では全角 (F) の互換文字を持つがゆえに狭い (Na) 文字とされている文字が若干ある。EAWidth オプションに以下のように指定することで、これらの文字を &quot;EASTASIAN&quot; 文脈で広い文字と扱える。</p>
<dl> 
<dt>&quot;QUESTIONABLE_NARROW_SIGNS() =&gt; EA_A&quot;</dt> 
<dd>U+00A2 セント記号、U+00A3 ポンド記号、U+00A5 円記号 (または元記号)、U+00A6 破断線、U+00AC 否定、U+00AF マクロン。</dd>
</dl> <h3>設定ファイル</h3>
<p>&quot;new&quot; メソッドおよび &quot;config&quot; メソッドのオプション引数の組み込み初期値は、 設定ファイルで上書きできる。 <i>Unicode/LineBreak/Defaults.pm</i>。 詳細は <i>Unicode/LineBreak/Defaults.pm.sample</i> を読んでほしい。</p> <h2>BUGS</h2>
<p>バグやバグのような動作は、開発者に教えてください。</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Unicode-LineBreak&gt;.</p> <h2>VERSION</h2>
<p>$VERSION 変数を参照してほしい。</p> <h3>非互換な変更</h3>
<dl> 
<dt>2012.06</dt> 

</dl> <ul> <li><b>eawidth()</b> メソッドを廃止した。 代わりに &quot;columns&quot; in Unicode::GCString が使えるかもしれない。</li> <li><b>lbclass()</b> メソッドを廃止した。 &quot;lbc&quot; in Unicode::GCString や &quot;lbcext&quot; in Unicode::GCString を使ってほしい。</li>
</ul>  <h3>標準への適合性</h3>
<p>このモジュールで用いている文字の特性値は、Unicode 標準 8.0.0版による。</p>
<p>このモジュールでは、実装水準 UAX14-C2 を実装しているつもり。</p> <h2>IMPLEMENTATION NOTES</h2>
<ul> <li>一部の表語文字的な文字を NS として扱うか ID として扱うかを選べる。</li> <li>ハングル音節およびハングル連結チャモを ID として扱うか AL として扱うかを選べる。</li> <li>AI に分類される文字を AL と ID のどちらに解決するかを選べる。</li> <li>CB に分類される文字は解決しない。</li> <li>CJ に分類される文字は常に NS に解決する。より柔軟な手直しの機構が提供される。</li> <li>東南アジアの表記体系の単語分節に対応しない場合は、 SA に分類される文字は AL に解決する。 ただし、Grapheme_Cluster_Break 特性の値が Extend か SpacingMark である文字は CM に解決する。</li> <li>SG や XX に分類される文字は AL に解決する。</li> <li>以下の UCS の範囲にあるコードポイントは、文字が割り当てられていなくても決まった特性値を持つ。  <pre>    範囲               | UAX #14    | UAX #11    | 説明
    -------------------------------------------------------------
    U+20A0..U+20CF     | PR [*1]    | N [*2]     | 通貨記号
    U+3400..U+4DBF     | ID         | W          | CJK漢字
    U+4E00..U+9FFF     | ID         | W          | CJK漢字
    U+D800..U+DFFF     | AL (SG)    | N          | サロゲート
    U+E000..U+F8FF     | AL (XX)    | F か N (A) | 私用領域
    U+F900..U+FAFF     | ID         | W          | CJK漢字
    U+20000..U+2FFFD   | ID         | W          | CJK漢字
    U+30000..U+3FFFD   | ID         | W          | 古漢字
    U+F0000..U+FFFFD   | AL (XX)    | F か N (A) | 私用領域
    U+100000..U+10FFFD | AL (XX)    | F か N (A) | 私用領域
    その他未割り当て   | AL (XX)    | N          | 未割り当て、
                       |            |            | 予約、非文字
    -------------------------------------------------------------
    [*1] U+20A7 ペセタ記号 (PO)、U+20B6 トゥール・リーヴル記号 
      (PO)、U+20BB スカンディナヴィア・マルク記号 (PO)、U+20BE
      ラリ記号 (PO) を除く。
    [*2] U+20A9 ウォン記号 (H)、U+20AC ユーロ記号 (F か N (A)) を
      除く。
    </pre> </li> <li>一般カテゴリ特性が Mn、Me、Cc、Cf、Zl、Zp のいずれかである文字は、前進を伴わない文字とみなす。</li>
</ul> <h2>REFERENCES</h2>
<dl> 
<dt>[CMOS]</dt> 
<dd><i>The Chicago Manual of Style</i>, 15th edition. University of Chicago Press, 2003.</dd> 
<dt>[JIS X 4051]</dt> 
<dd>JIS X 4051:2004 <i>日本語文書の組版方法</i>. 日本規格協会, 2004.</dd> 
<dt>[JLREQ]</dt> 
<dd>阿南康宏他. <i>日本語組版処理の要件</i>, W3C 技術ノート 2012年4月3日. &lt;http://www.w3.org/TR/2012/NOTE-jlreq-20120403/ja/&gt;.</dd> 
<dt>[UAX #11]</dt> 
<dd>A. Freytag (ed.) (2008-2009). <i>Unicode Standard Annex #11: East Asian Width</i>, Revisions 17-19. &lt;http://unicode.org/reports/tr11/&gt;.</dd> 
<dt>[UAX #14]</dt> 
<dd>A. Freytag and A. Heninger (eds.) (2008-2015). <i>Unicode Standard Annex #14: Unicode Line Breaking Algorithm</i>, Revisions 22-35. &lt;http://unicode.org/reports/tr14/&gt;.</dd> 
<dt>[UAX #29]</dt> 
<dd>Mark Davis (ed.) (2009-2013). <i>Unicode Standard Annex #29: Unicode Text Segmentation</i>, Revisions 15-23. &lt;http://www.unicode.org/reports/tr29/&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::LineFold~[ja], Text::Wrap, Unicode::GCString~[ja].</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2018 Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
