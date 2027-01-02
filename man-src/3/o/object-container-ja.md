---
title: "Object::Container::ja(3)"
name: "object-container-ja"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-container-ja/"
description: "Object::Container::ja – シンプルなオブジェクトコンテナインタフェース"
---

<p>Object::Container::ja – シンプルなオブジェクトコンテナインタフェース</p> <h2>SYNOPSIS</h2>
<pre><code>    use Object::Container;
    ## OO インタフェース
    # 初期化
    my $container = Object::Container-&gt;new;
    
    # クラスを登録
    $container-&gt;register('HTML::TreeBuilder');
    
    # クラスをイニシャライザ指定して登録
    $container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth =&gt; 1 );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
    
    # 登録したオブジェクトを得る
    my $mech = $container-&gt;get('WWW::Mechanize');
    
    ## Singletonインタフェース
    my $container = Object::Container-&gt;instance;
    
    # Singletonインタフェースの場合はregister/getはクラスメソッドとして動作する
    Object::Container-&gt;register('WWW::Mechanize');
    my $mech = Object::Container-&gt;get('WWW::Mechanize');
    
    # Singletonインタフェースはget関数を任意の名前でエクスポートできる
    use Object::Container 'container';
    container-&gt;register('WWW::Mechanize');
    my $mech = container-&gt;get('WWW::Mechanize');
    my $mech = container('WWW::Mechanize'); # save as above
    
    # Singletonインタフェースのサブクラス化
    package MyObj;
    use Object::Container '-base';
    
    register 'ua' =&gt; sub { LWP::UserAgent-&gt;new };</code></pre><h2>DESCRIPTION</h2>
<p>Object::Container は Singleton インタフェース、OO インタフェースどちらでもつかえるシンプルなオブジェクトコンテナーを提供するモジュールです。</p>
<p>アプリケーション中で同一のオブジェクトをいろいろな場所で使用したい場合があるかもしれません。 そのような場合に、Class::Singleton などを使用してどこからでもそのオブジェクトを取り出せるように設計することがありますが、この方法だと使用したいクラスをサブクラス化して使用する必要があります。</p>
<p>このモジュールではオブジェクトを複数格納できるコンテナーを提供し、コンテナー自身を Singleton にすることで複数のオブジェクトを簡単にどこからでもアクセスできるようにすることができます。</p>
<p>設計思想は Object::Registrar というモジュールに似ていますが、OOインターフェースを持つ点、登録されたオブジェクトの初期化を実際に必要になるまで行わない (遅延実行）点が異なっています。</p> <h3>OOインターフェースとSingletonインターフェース</h3>
<p>このモジュールは OO インターフェースと Singleton インタフェースの二種類のインターフェースを持ちます。</p>
<p>OOインターフェスは</p>

<pre>    my $container = Object::Container-&gt;new;
</pre>
<p>などのようにコンストラクタを呼び、その返り値のオブジェクトを介してオブジェクトの登録や取得を行います。この場合登録したオブジェクトはコンテナーオブジェクトごとに独立しています。</p>
<p>例えば</p>

<pre>    my $container1 = Object::Container-&gt;new;
    my $container2 = Object::Container-&gt;new;
</pre>
<p>などのように複数のコンテナーを使い分けるような使い方ができます。</p>
<p>Singletonインタフェースは</p>

<pre>    my $container = Object::Container-&gt;instance;
</pre>
<p>というように明示的にコンストラクタをよばす、クラスに割り当てられた唯一のオブジェクトを使用するインターフェースです。</p>
<p>Singletonインタフェースを使用する場合は、register や get 関数などは</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub { WWW::Mechanize-&gt;new( stack_depth =&gt; 1 ) });
</pre>
<p>というようにすべてクラスメソッドとして使用することができます。Singletonインターフェースで複数のコンテナーを使いたい場合はサブクラス化をして</p>

<pre>    MyContainer1-&gt;get('WWW::Mechanize');
    MyContainer2-&gt;get('WWW::Mechanize');
</pre>
<p>のようにします。</p> <h3>SingletonインタフェースとEXPORT関数</h3>
<p>Singletonインタフェースで、いちいち</p>

<pre>    MyContainer-&gt;get('WWW::Mechanize');
</pre>
<p>と書くのがだるい、と言う人のために好きな名前でコンテナをEXPORTできる機能を用意してあります。</p>

<pre>    use MyContainer 'obj';
</pre>
<p>と、use 時にエクスポートしたい関数名を指定します。すると</p>

<pre>    obj-&gt;register( mech =&gt; sub { WWW::Mechanize-&gt;new });
    obj-&gt;get('mech');
    obj('mech');      # shortcut to obj-&gt;get('mech')
</pre>
<p>などと短い書き方でコンテナーにアクセスできるようになります。</p> <h3>Singletonインタフェースとサブクラス化</h3>
<p>Singletonインタフェースのサブクラス内でオブジェクトを登録したいときに</p>

<pre>    __PACKAGE__-&gt;register( mech =&gt; sub { WWW::Mechanize-&gt;new } );
</pre>
<p>と書くのがだるい、と言う人のためにサブクラス化時のインタフェースも用意してあります。</p>
<p>サブクラス化するときに、</p>

<pre>    use base 'Object::Container';
</pre>
<p>とするかわりに</p>

<pre>    use Object::Container '-base';
</pre>
<p>とすると register と言う関数がエクスポートされます。こうすると上記の &quot;__PACKAGE__-&gt;register&quot; のかわりに</p>

<pre>    register mech =&gt; sub { WWW::Mechanize-&gt;new };
</pre>
<p>と書くことができるようになります。</p> <h3>遅延ロードと依存性解決</h3>
<p>registerメソッドで登録されたオブジェクトは、初回の get メソッドを実行したときに初めて初期化されます。</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub { WWW::Mechanize-&gt;new }); # ここで WWW::Mechanize-&gt;new は実行されない
    my $mech = Object::Container-&gt;get('WWW::Mechanize'); # ここで実行される
</pre>
<p>この機能により大量にクラスが登録されていても、必要な物のみ初期化されるためリソースを大量に消費することがないため永続プロセス以外でも手軽に導入できるでしょう。</p>
<p>また Singleton インタフェースは初期化関数と組み合わせることにより、オブジェクト同士の依存性の解決も行うことができます。</p>
<p>たとえば、HTTP::Cookies オブジェクトに依存した LWP::UserAgent を考えます。このような場合、</p>

<pre>    Object::Container-&gt;register('HTTP::Cookies', sub { HTTP::Cookies-&gt;new( file =&gt; '/path/to/cookie.dat' ) });
    Object::Container-&gt;register('LWP::UserAgent', sub {
        my $cookies = Object::Container-&gt;get('HTTP::Cookies');
        LWP::UserAgent-&gt;new( cookie_jar =&gt; $cookies );
    });
</pre>
<p>というように初期化関数のなかで get メソッドをしようすることで依存性の解決が行えます。</p>
<p>上記の場合、</p>

<pre>    my $ua = Object::Container-&gt;get('LWP::UserAgent');
</pre>
<p>した場合に LWP::UserAgent と HTTP::Cookies の両方が初期化されます。</p>
<p>もし、登録と同時に初期化したい場合、以下のようにできます。</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'LWP::UserAgent', preload =&gt; 1 });
</pre>
<p><i>initializer</i> オプションを指定することができます。</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'WWW::Mechanize', initializer =&gt; sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    }, preload =&gt; 1 });
</pre>
<p>これは、以下のように書くのと同じです。</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
    Object::Container-&gt;get('WWW::Mechanize');
</pre>
<p><i>args</i> オプションを指定した場合は:</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'LWP::UserAgent', args =&gt; \@args, preload =&gt; 1 });
</pre>
<p>これは、もうおわかりのように、以下と同じです。</p>

<pre>    Object::Container-&gt;register('LWP::UserAgent', @args);
    Object::Container-&gt;get('LWP::UserAgent');
</pre> <h2>METHODS</h2> <h3>register( $class, @args )</h3> <h3>register( $class_or_name, $initialize_code )</h3>
<p>Object::Container にオブジェクトを登録します。</p>
<p>いちばんシンプルな使い方は</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize');
</pre>
<p>などのようにクラス名のみを登録する方法です。この場合 get した場合に WWW::Mechanize-&gt;new が引数なしで呼ばれます。</p>
<p>new の引数を指定したい場合は</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', @constructor_args);
</pre>
<p>などのように第二引数以降に配列をわたせばそれがそのまま new にわたされます。</p>
<p>new 以外のコンストラクタが必要な場合、他に初期化処理が必要な場合、依存しているモジュールがある場合などは、第二引数にコードリファレンスを渡すことで任意の初期化処理が行えます。</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
</pre>
<p>このコードリファレンスではコンテナに格納するオブジェクトを返す必要があります。</p>
<p>またこのように初期化関数を渡す場合、第一引数ではクラス名を与える必要はなく任意の名前を与えることができます。</p>

<pre>    Object::Container-&gt;register('ua1', sub { LWP::UserAgent-&gt;new });
    Object::Container-&gt;register('ua2', sub { LWP::UserAgent-&gt;new });
</pre>
<p>などと言った使い方も可能です。</p> <h3>get($class_or_name)</h3>
<p>registerメソッドで登録したオブジェクトを取得します。</p>
<p>与える引数はregisterメソッドに与えた第一引数と同じ物を渡します。</p> <h3>ensure_class_loaded($class)</h3>
<p>$class がロードされているか確認し、ロードされていなかった場合そのクラスを use してくれるユーティリティ関数です。</p>
<p>初期化関数に依存性を含ませるような場合でその依存モジュールを遅延ロードしたい場合などに使用すると便利です。</p> <h3>load_all</h3> <h3>load_all_except(@classes_or_names)</h3>
<p>基本的にこのモジュールは必要になるまで（getメソッドが呼ばれるまで）オブジェクトを初期化しませんが、 &quot;Copy-On-Write&quot; や、実行時の速度を重視する場合など、あらかじめオブジェクトを初期化しておきたい場合があるかもしれません。そのような場合には</p>

<pre>    Object::Container-&gt;load_all;
</pre>
<p>とすることで全てのオブジェクトを初期化済みにすることができます。</p>
<p>また、特定のオブジェクトだけは初期化したくないという場合、</p>

<pre>    Object::Container-&gt;load_all_except(qw/Foo Bar/);
</pre>
<p>などとすると初期化したくないオブジェクト以外の全てのオブジェクトを初期化することも出来ます。 上記の場合は Foo と Bar と言うオブジェクト以外の全てのオブジェクトを初期化します。</p> <h2>EXPORT FUNCTIONS ON SUBCLASS INTERFACE</h2>
<pre>    package MyContainer;
    use strict;
    use warnings;
    use Object::Container '-base';
</pre>
<p>とすることで Object::Container を継承し独自のコンテナークラスを定義することが出来ます。</p>
<p>このサブクラス中では以下の関数をしようしてオブジェクト定義をすることができます。</p> <h3>register( $class, @args )</h3> <h3>register( $class_or_name, $initialize_code )</h3>
<pre>    register Foo =&gt; sub {
        my ($self) = @_;
        $self-&gt;ensure_class_loaded('Foo');
        Foo-&gt;new;
    };
</pre>
<p>オブジェクトを登録します。上述したクラス（オブジェクト）メソッドの &quot;register&quot; メソッドとおなじ役割をします。</p> <h3>preload(@classes_or_names)</h3> <h3>preload_all</h3> <h3>preload_all_except</h3>
<p>これらはクラス（オブジェクト）メソッドの &quot;load_all&quot;、&quot;load_all_except&quot; と同じようにつかえる関数で、その名前の通り &quot;preload_all&quot; が &quot;load_all&quot; と、&quot;preload_all_except&quot; が &quot;load_all_except&quot; とそれぞれ対応しています。</p> <h2>SEE ALSO</h2>
<p>Class::Singleton, Object::Registrar.</p> <h2>AUTHOR</h2>
<p>Daisuke Murase &lt;typester@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009 by KAYAC Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
