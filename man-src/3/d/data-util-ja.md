---
title: "Data::Util::JA(3)"
name: "data-util-ja"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-util-ja/"
description: "Data::Util::JA – データとデータ型のためのユーティリティ集"
---

<p>Data::Util::JA – データとデータ型のためのユーティリティ集</p> <h2>VERSION</h2>
<p>This document describes Data::Util version 0.63</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Util qw(:validate);
        sub foo{
                # they will die if invalid values are supplied
                my $sref = scalar_ref(shift);
                my $aref = array_ref(shift);
                my $href = hash_ref(shift);
                my $cref = code_ref(shift);
                my $gref = glob_ref(shift);
                my $rref = regex_ref(shift);
                my $obj  = instance(shift, 'Foo');
                # ...
        }
        use Data::Util qw(:check);
        sub bar{
                my $x = shift;
                if(is_scalar_ref $x){
                        # $x is an array reference
                }
                # ...
                elsif(is_instance $x, 'Foo'){
                        # $x is an instance of Foo
                }
                # ...
        }
        # miscelaneous
        use Data::Util qw(:all);
        my $x = anon_scalar();
        $x = anon_scalar($x); # OK
        my $stash = get_stash('Foo');
        install_subroutine('Foo',
                hello  =&gt; sub{ "Hello!\n" },
                goodby =&gt; sub{ "Goodby!\n" },
        );
        print Foo::hello(); # Hello!
        my($pkg, $name) = get_code_info(\&amp;Foo::hello); # =&gt; ('Foo', 'hello')
        my $fqn         = get_code_info(\&amp;Foo::hello); # =&gt;  'Foo::Hello'
        my $code        = get_code_ref($fqn);          # =&gt; \&amp;Foo::hello
        uninstall_subroutine('Foo', qw(hello goodby));
        print neat("Hello!\n"); # =&gt; "Hello!\n"
        print neat(3.14);       # =&gt; 3.14
        print neat(undef);      # =&gt; undef</code></pre><h2>DESCRIPTION</h2>
<p>このモジュールはデータとデータ型のためのユーティリティ関数を提供します。</p>
<p>ユーティリティはチェック関数群と検証関数群とその他の関数群があります。 チェック関数群は値の型を調べ，真偽値を返す機能を提供します。 検証関数群は値の型を調べ，真であればその値自身を返し， 偽であれば致命的エラーとなる機能を提供します。 その他の関数群は，無名スカラーリファレンスの生成やシンボルテーブルの操作， コードリファレンスの操作などの機能を提供します。 これらユーティリティはいずれもコードの繰り返しを避けるために設計されました。</p>
<p>このモジュールはXSとPure Perl双方で実装されており，Cコンパイラのある 環境ではXSバックエンドが，ない環境ではPure Perlバックエンドが使用されます。 なお，環境変数&quot;DATA_UTIL_PUREPERL&quot;を真に設定することで，強制的にPure Perl バックエンドを使用することができます。</p>
<p>XSバックエンドは注意深く実装されており， Pure Perlバックエンドより2倍から10倍程度高速に動作します。 実際，XSバックエンドが提供するほぼ全ての関数は，等価のPure Perlコードを インラインで展開したコードよりも更に高速です。</p>
<p>ディストリビューションの<i>benchmark/</i>ディレクトリにベンチマークがあります。</p> <h2>INTERFACE</h2> <h3>Check functions</h3>
<p>チェック関数群は&quot;:check&quot;インポートタグによって導入できます。これらはある値 の型が目的の型であれば真を，そうでなければ偽を返します。</p>
<p>また，これらの関数はオーバーロードマジックも調べます。たとえば，&quot;${}&quot;が オーバーロードされているオブジェクトは，スカラーリファレンスとして扱われます。</p>
<p>リファレンスの型チェックをする関数は，オブジェクトリファレンスに対しては， オーバーロードされていない限り常に偽を返します。 これは，オブジェクトの実装に依存するコードを書かないようにするためです。</p>
<dl> 
<dt>is_scalar_ref(value)</dt> 
<dd>スカラーリファレンスかどうかのチェックを行います。</dd> 
<dt>is_array_ref(value)</dt> 
<dd>配列リファレンスかどうかのチェックを行います。</dd> 
<dt>is_hash_ref(value)</dt> 
<dd>ハッシュリファレンスかどうかのチェックを行います。</dd> 
<dt>is_code_ref(value)</dt> 
<dd>コードリファレンスかどうかのチェックを行います。</dd> 
<dt>is_glob_ref(value)</dt> 
<dd>グロブリファレンスかどうかのチェックを行います。</dd> 
<dt>is_regex_ref(value)</dt> 
<dd>&quot;qr//&quot;によって作られる正規表現かどうかのチェックを行います。</dd> 
<dt>is_instance(value, class)</dt> 
<dd><i>class</i>のインスタンスかどうかのチェックを行います。 <p>&quot;Scalar::Util::blessed($value) &amp;&amp; $value-&gt;isa($class)&quot;というコードと ほぼ等価です。</p> <p><i>class</i>が未定義値またはリファレンスであれば致命的エラーとなります。</p> </dd> 
<dt>is_invocant(value)</dt> 
<dd><i>value</i>に対してメソッドを起動できるかどうかをチェックします。</dd> 
<dt>is_value(value)</dt> 
<dd><i>value</i>がプリミティブ値かどうかをチェックします。すなわち，定義済みであり， リファレンスではなく，型グロブでもなければ真を返します。 <p>この関数(および&quot;is_string&quot;/is_number()/is_integer())は， オブジェクトリファレンスに対しては常に偽を返します。 たとえ<i>value</i>が文字列化/数値化/真偽値化オーバーロードメソッドを 持っていたとしても，それはプリミティブ値としては判断しません。</p> <p>この関数には検証を行う対応関数がありません。</p> </dd> 
<dt>is_string(value)</dt> 
<dd><i>value</i>がプリミティブ値であり， かつ文字列化したときに1文字以上の内容を持つ値かどうかをチェックします。 <p>&quot;do{ is_value($value) &amp;&amp; length($value) &gt; 0 }&quot;と同じです。</p> <p>この関数には検証を行う対応関数がありません。</p> </dd> 
<dt>is_number(value)</dt> 
<dd><i>value</i>が数値かどうかをチェックします。 ここで<b>数値</b>とは，数値コンテキスト(たとえば&quot;sprintf '%g', $value&quot;） で警告を出さずに数値に変換可能であり， かつPerlプログラム中にリテラルとしておくことができる値という意味です。 <p>すなわち，この関数はScalar::Util::looks_like_number()と異なり， &quot;Infinity&quot;や&quot;NaN&quot;はリテラルとしてプログラム中に置くことはできないため， 数値として扱いません。また，数値化したときに警告を出さない例外である &quot;0 but true&quot;も同じ理由で数値として扱いません。</p> <p>この関数には検証を行う対応関数がありません。</p> </dd> 
<dt>is_integer(value)</dt> 
<dd><i>value</i>が整数かどうかをチェックします。これはis_number()の判定に加えて， 整数値かどうかをチェックします。 <p>この関数には検証を行う対応関数がありません。</p> </dd>
</dl> <h3>Validating functions</h3>
<p>検証関数は&quot;:validate&quot;タグによって導入できます。これらはチェック関数と 同じ方法でチェックを行います。 ただし，その結果が真であれば第一引数をそのまま返し， 偽であれば致命的エラーとなります。</p>
<p>これらの関数もオーバーロードマジックを考慮します。</p>
<dl> 
<dt>scalar_ref(value)</dt> 
<dd>スカラーリファレンスかどうかの検証を行います。</dd> 
<dt>array_ref(value)</dt> 
<dd>配列リファレンスかどうかの検証を行います。</dd> 
<dt>hash_ref(value)</dt> 
<dd>ハッシュリファレンスかどうかの検証を行います。</dd> 
<dt>code_ref(value)</dt> 
<dd>コードリファレンスかどうかの検証を行います。</dd> 
<dt>glob_ref(value)</dt> 
<dd>グロブリファレンスかどうかの検証を行います。</dd> 
<dt>regex_ref(value)</dt> 
<dd>&quot;qr//&quot;によって作られる正規表現かどうかの検証を行います。</dd> 
<dt>instance(value, class)</dt> 
<dd><i>class</i>のインスタンスかどうかの検証を行います。 <p><i>class</i>が未定義値またはリファレンスであれば致命的エラーとなります。</p> </dd> 
<dt>invocant(value)</dt> 
<dd><i>value</i>に対してメソッドを起動できるかどうかの検証を行います。 <p><i>value</i>がクラス名である場合，そのクラス名を正規化した文字列を返します。 すなわち，&quot;::Foo&quot;や&quot;main::Foo&quot;を与えると&quot;Foo&quot;を返します。</p> </dd>
</dl> <h3>Micellaneous utilities</h3>
<p>その他，個別にインポートできるいくつかのユーティリティ関数があります。</p>
<dl> 
<dt><b>anon_scalar()</b></dt> 
<dd>&quot;undef&quot;を参照する匿名スカラーリファレンスを生成します。</dd> 
<dt>anon_scalar(value)</dt> 
<dd><i>value</i>のコピーを参照する匿名スカラーリファレンスを生成します。 <p>これは&quot;do{ my $tmp = $value; \$value; }&quot;というコードと等価です。</p> </dd> 
<dt>neat(value)</dt> 
<dd><i>value</i>を表示に適するよう整形した文字列を返します。 &quot;do{ defined($value) ? qq{&quot;$value&quot;} : 'undef' }&quot;を置き換える機能 として提供されますが，より高機能です。</dd> 
<dt>get_stash(invocant)</dt> 
<dd><i>invocant</i>のスタッシュ <b>stash</b>，つまりシンボルテーブルハッシュが 存在すれば，そのスタッシュを返します。 <p><i>invocant</i>がオブジェクトリファレンスであれば，そのオブジェクトのパッケージの スタッシュを返します。</p> <p><i>invocant</i>がパッケージ名であり，そのパッケージが既に存在すれば， そのパッケージのスタッシュを返します。</p> </dd> 
<dt>install_subroutine(package, name =&gt; subr [, ...])</dt> 
<dd>サブルーチン<i>subr</i>を<i>package</i>に<i>name</i>としてインストールします。 <p>&quot;do{ no strict 'refs'; *{$package.'::'.$name} = \&amp;subr; }&quot;というコードと ほぼ等価です。さらに，<i>subr</i>が匿名サブルーチンであれば，<i>package</i>に 名前付きサブルーチン<i>&amp;package::name</i>として命名します(ただし，Pure Perl版のコードでは匿名サブルーチンの命名は行いません)。</p> <p>サブルーチンを再インストールするときは，&quot;no warnings 'redefine'&quot; ディレクティブを使ってください。</p>  <pre>        no warnings 'redefine';
        install_subrouitne($package, $name =&gt; $subr);
    </pre> <p><i>package</i>か<i>name</i>が未定義値またはリファレンスであれば致命的エラーとなります。 <i>subr</i>がコードリファレンスでないときも致命的エラーとなりますが， オーバーロードマジックは考慮されます。</p> <p>この関数は&quot;no strict 'refs'&quot;を必要としないため，<b>strict無効化の誤謬</b>を犯す危険性がありません。strict無効化の誤謬とは，以下のような状況を指します。</p>  <pre>        my $property = ...;
        # ...
        no strict 'refs';
        # simple read-only accessor
        *{$pkg . '::' . $sub_name} = sub{
                my($self) = @_;
                return $self-&gt;{$property};
        }
    </pre> <p>これはオブジェクトのプロパティを参照するアクセサを生成するコードです。このアクセサは，正しく使う限りでは問題はありません。 しかし，このアクセサをクラスメソッドとして呼び出すと，問題が顕在化します。 つまりそのとき$selfに入っているのはクラスを表す文字列であり， &quot;$self-&gt;{$property}&quot;というコードはシンボリックリファレンスと解釈され， このアクセサが定義されたパッケージのグローバル変数としてデリファレンスされます。 これは多くの場合，単に&quot;undef&quot;を返すだけでしょう。 &quot;&lt;use strict 'refs'&quot;&gt;はまさにこのような誤ったシンボリックリファレンスの デリファレンスを検出するために用意されている機能なのですが，ここではその恩恵を 得ることができず，デバッグの難しいコードを生成してしまいます。</p> <p>このケースでstrictの恩恵を得るためには，以下のように無名関数内で再度 &quot;use strict&quot;を有効にする必要があります。</p>  <pre>        no strict 'refs';
        *{$pkg . '::' . $sub_name} = sub{
                use strict 'refs';
                my($self) = @_;
                return $self-&gt;{$property};
        }
    </pre> <p>そこで，install_subroutine()を使うとも&quot;strict&quot;を使用する必要がなくなります。</p>  <pre>        install_subroutine $pkg =&gt; (
                $sub_name =&gt; sub{
                        my($self) = @_;
                        return $self-&gt;{$property};
                },
        );
    </pre> <p>このstrict無効化の誤謬については，&quot;18.10&quot; in &quot;Perlベストプラクティス&quot; <i>「制約の無効化 - 制約または警告を無効にする場合は，明示的に，段階的に，最も狭いスコープで行う」</i> に解説があります。</p> </dd> 
<dt>uninstall_subroutine(package, name [=&gt; code], ...)</dt> 
<dd>サブルーチン<i>name</i>をパッケージ<i>package</i>から削除します。 <p>&quot;undef &amp;subr&quot;が&amp;subrを未定義にして型グロブのコードスロットを そのままにするのに対して，&quot;uninstall_subroutine&quot;は型グロブを シンボルテーブルから削除し，コードスロットを以外の値をシンボルテーブルに 戻します。 この挙動は&quot;namespace::clean&quot;や&quot;constant::lexical&quot;を実現するためのものです。</p> <p><i>name</i>に対して<i>code</i>が与えられている場合は，&amp;package::nameが<i>code</i>である 場合のみ削除します。すなわち，以下の二つのコードは等価です。</p>  <pre>        uninstall_subroutine($pkg, $name) if \&amp;{$pkg . '::' . $name} == $code;
        uninstall_subroutine($pkg, $name =&gt; $code);
    </pre> <p>この関数はSub::Delete::delete_sub()と同じアルゴリズムに基づいていますが， 複数のサブルーチンを一度に削除できます。</p> </dd> 
<dt>get_code_info(subr)</dt> 
<dd>サブルーチン<i>subr</i>のパッケージと名前のペアを返します。 これはSub::Identify::get_code_info()とほぼ同じ機能です。 ただし，スカラーコンテキストでは完全修飾名を返します。 <p><i>subr</i>の名前が不明なときは，リストコンテキストでは空リストを， スカラーコンテキストでは&quot;undef&quot;を返します。</p> </dd> 
<dt>get_code_ref(package, name)</dt> 
<dd><i>\&amp;package::name</i>が存在すれば，それを返します。 これは&quot;do{ no strict 'refs'; *{$package . '::' . $name}{CODE} }&quot; に似ていますが，<i>\&amp;package::name</i>が存在しない場合でも <i>*package::name</i>を生成しません。 <p>第三引数として&quot;-create&quot;を与えると，<i>\&amp;package::name</i>が存在しなくても スタブを生成してそれを返します。 これは&quot;do{ no strict 'refs'; \&amp;{$package . '::' . $name} }&quot;と同じです。</p> </dd> 
<dt>curry(subr, args and/or placeholders)</dt> 
<dd>サブルーチン<i>subr</i>のカリー化を行います。 つまり特定の引数を固定したクロージャを生成します。 <p><i>args and/or placeholders</i>には，固定する引数か，カリー化サブルーチンの引数に 置き換えられるプレースホルダを渡します。プレースホルダには，添え字<i>x</i>を参照 する&quot;\x&quot;と，&quot;\x&quot;で参照した最大の添え字の以降の引数リストを参照する *_があります。</p> <p>たとえば，以下の$closureと$curriedは同じ機能を持つサブルーチンとなります。</p>  <pre>        my $class = 'Foo';
        $closure = sub{ is_instance($_[0], $class) };
        $curried = curry \&amp;is_instance, \0, $class;
        $closure = sub{ install_subroutine($class, @_) };
        $curried = curry \&amp;install_subroutine, $class, *_;
    </pre> <p>なお，*_は&quot;\x&quot;で参照しなかった引数リストではないので注意してください。 たとえば，&quot;curry(\&amp;subr, *_, \1)-&gt;(0, 1, 2, 3)&quot;というカリー化では， &quot;subr(2, 3, 1)&quot;が呼び出され，カリー化されたサブルーチンに与えられた $_[0](つまり0)が無視されます。</p> <p>カリー化はクロージャよりも生成・呼び出しが高速です。</p> <p>より詳しいサンプルコードがData::Util::Curryにあります。</p> </dd> 
<dt>modify_subroutine(subr, modifier_type =&gt; [subroutines], ...)</dt> 
<dd>サブルーチン<i>subr</i>を<i>modifier_type</i>にしたがって<i>subroutines</i>で修飾し， 無名関数<i>modified_subr</i>として返します。 <p><i>modifier_type</i>には&quot;before&quot;, &quot;around&quot;, &quot;after&quot;があり，&quot;before&quot;は <i>subr</i>の呼び出し前に，&quot;after&quot;は<i>subr</i>の呼出し後に，<i>modified_subr</i>に 与えられた引数で呼び出されます。&quot;before&quot;と&quot;after&quot;の戻り値は捨てられます。 &quot;around&quot;は<i>subr</i>の入出力をフィルタリングするための修飾子です。</p> <p>その際，呼び出順は，&quot;before&quot;と&quot;around&quot;は後で定義されたものが先に呼び出され (last-defined-first-called)，&quot;after&quot;は先に定義されたものが先に呼び出されます(first-defined-first-called)。この呼び出し順はsubroutine_modifier()でも同じ です。</p> <p>たとえば：</p>  <pre>        $modified = modify_subroutine(\&amp;foo, around =&gt; [sub{
                my $next = shift;
                do_something();
                goto &amp;{$next}; # continuation
        }]);
        $modified-&gt;();
        $modified = modify_subroutine(\&amp;foo,
                before =&gt; \@befores,
                around =&gt; \@arounds,
                after  =&gt; \@afters,
        );
        $modified-&gt;();
    </pre> <p>XSによる実装では，サブルーチン修飾子のコストが非常に安くなっています。</p> <p>このディストリビューションに付属している<i>example/lib/Method/Modifiers.pm</i> (modify_subroutine()/subroutine_modifier()のデモ)のベンチマーク <i>benchmark/methext_bench.pl</i>によれば，メソッド修飾のコストはほぼ次のようになります：</p>  <pre>        with before modifier: 100% slower
        with after  modifier: 100% slower
        with around modifier: 200% slower
    </pre> <p>特に，&quot;before&quot;と&quot;after&quot;は&quot;SUPER::&quot;疑似クラスによってメソッドを拡張するよりも高速です。</p> <p>各修飾子については，&quot;Method Modifiers&quot; in Class::MOP::Classに 詳しい解説があります。Class::Method::Modifiersにも解説があります。 このモジュールが提供するAPIはこれらのモジュールより低水準ですが， 機能には互換性があります。</p> </dd> 
<dt>subroutine_modifier(modified, modifier_type =&gt; subroutines, ...)</dt> 
<dd>modify_subroutine()で生成した<i>modified</i>を操作します。 <p>引数を<i>modified</i>のみ渡した場合は，その<i>modified</i>がmodify_subroutine()で 生成されたものかどうかを示す真偽値を返します。</p>  <pre>        if(subroutine_modifier $subr){
                # $subrは修飾子つきサブルーチン
        }
    </pre> <p><i>modified</i>と<i>modifier_type</i>(&quot;before&quot;, &quot;around&quot;, &quot;after&quot;) を渡すと，その<i>modifier_type</i>に応じた修飾関数を返します。</p>  <pre>        @befores = subroutine_modifier $modified, 'before';
    </pre> <p>このほか，更に関数のリストを渡した場合には，<i>modified</i>の<i>modifier_type</i>に その関数を追加します。</p>  <pre>        subroutine_modifier $modified, before =&gt; @befores;
    </pre> </dd> 
<dt>mkopt(input, moniker, require_unique, must_be)</dt> 
<dd><i>input</i>を元に名前と値のペア配列からなる配列リファレンスを作成します。 <p>これはData::OptList::mkopt()に似ています。それに加えて，<i>must_be</i>は 名前と型のペアからなるハッシュリファレンスでもかまいません。</p> <p>For example:</p>  <pre>        $array_ref = mkopt([qw(foo bar), baz =&gt; [42]], 'moniker');
        # $array_ref == [ [foo =&gt; undef], [bar =&gt; undef], baz =&gt; [42] ]
    </pre> </dd> 
<dt>mkopt_hash(input, moniker, must_be)</dt> 
<dd><i>input</i>を元にハッシュリファレンスを作成します。 <p>これはData::OptList::mkopt_hash()に似ています。それに加えて，<i>must_be</i>は 名前と型のペアからなるハッシュリファレンスでもかまいません。</p> <p>For example:</p>  <pre>        $hash_ref = mkopt([qw(foo bar), baz =&gt; [42]], 'moniker');
        # $hash_ref == { foo =&gt; undef, bar =&gt; undef, baz =&gt; [42] }
    </pre> </dd>
</dl> <h3>Error handling</h3>
<p>検証関数によって放出される致命的エラーは，&quot;Data::Util::Error&quot;モジュールによって変更することができます。</p>

<pre>        package Foo;
        use Data::Util::Error sub{ Foo::InvalidArgument-&gt;throw(@_) };
        use Data::Util qw(:validate);
        # ...
</pre>
<p>このエラーハンドラはパッケージ毎に設定され，そのパッケージ内で&quot;Data::Util&quot;が発生させるエラーにはそのエラーハンドラが使われます。</p>  <h2>What is a X-reference?</h2>
<p>「Xのリファレンス」とは何を指すのでしょうか。ここではハッシュリファレンスを例にとって考えます。 まず，判断要素は以下の3つを想定します。</p>
<dl> 
<dt>1.</dt> 
<dd>&quot;ref($x) eq 'HASH'&quot;</dd> 
<dt>2.</dt> 
<dd>&quot;Scalar::Util::reftype($x) eq 'HASH'&quot;</dd> 
<dt>3.</dt> 
<dd>&quot;overload::Method($x, '%{}')&quot;</dd>
</dl>
<p>ref()は非常に高速なので，実用上はこれで事足りることが多いと思われます。しかし，これはオーバーロードマジックを考慮しません。</p>
<p>reftype()を使うべきではありません。$xがオブジェクトである場合，オブジェクトの実装型を参照し，カプセル化を壊してしまうことになるからです。</p>
<p>そして&quot;overload::Method&quot;が捕捉するのは，オブジェクトをある型のリファレンスとみなしてよい特殊なケースです。</p>
<p>なお，直接$xをハッシュリファレンスとみなして参照すること(&quot;$x-&gt;{$key}&quot;)は避けるべきです。これは$xがハッシュリファレンスでない場合に正しく致命的エラーを発生させますが，ブレスされたハッシュリファレンスのときにはアクセスが成功します。しかし，そのアクセスの成功はオブジェクトの実装に依存しています。</p>
<p>さて，それではis_hash_ref()は何を調べればいいのでしょうか。回答の一つは&quot;Params::Util&quot;が示しています。Version 0.35の時点では，&quot;P::U::_HASH&quot;は(1)を，&quot;P::U::_HASHLIKE&quot;は(2)と(3)をチェックします。しかし先に述べたように，(1)は高速ですがオーバーロードマジックを考慮しないので不完全であり，(2)はオブジェクトのカプセル化を壊すため使うべきではありません。このように考えると，is_hash_ref()は(1)と(3)によるチェックを行うのが正しい実装ということになります。</p>
<p>したがって，is_hash_ref()ではref()とoverload::Method()を使ってリファレンスの型を調べます。is_scalar_ref()，is_array_ref()，is_code_ref()，is_glob_ref()も同様です。</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>DATA_UTIL_PUREPERL</h3>
<p>真であれば，Pure Perl版のバックエンドが使われます。</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.10 or later.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to the author.</p> <h2>SEE ALSO</h2>
<p>overload.</p>
<p>Scalar::Util.</p>
<p>Class::MOP.</p>
<p>このモジュールのいくつかの機能は以下のモジュールの機能をXSに移植して 最適化したものであり，またいくつかはそれに加えて更に拡張を施したものです。</p>
<p>Params::Util.</p>
<p>Sub::Install.</p>
<p>Sub::Identify.</p>
<p>Sub::Delete.</p>
<p>Sub::Curry.</p>
<p>Class::Method::Modifiers.</p>
<p>Data::OptList.</p> <h2>AUTHOR</h2>
<p>Goro Fuji (gfx) &lt;gfuji(at)cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2008-2009, Goro Fuji (gfx) &lt;gfuji(at)cpan.org&gt;. Some rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
