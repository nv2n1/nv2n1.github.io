---
title: "Text::Xslate::Syntax::Kolon(3)"
name: "text-xslate-syntax-kolon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-syntax-kolon/"
description: "Text::Xslate::Syntax::Kolon – The default template syntax"
---

<p>Text::Xslate::Syntax::Kolon – The default template syntax</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'Kolon', # optional
    );
    print $tx-&gt;render_string(
        'Hello, &lt;: $dialect :&gt; world!',
        { dialect =&gt; 'Kolon' }
    );</code></pre><h2>DESCRIPTION</h2>
<p>Kolon is the default syntax, using &quot;&lt;: ... :&gt;&quot; tags and &quot;: ...&quot; line code. In this syntax all the features in Xslate are available.</p> <h2>SYNTAX</h2> <h3>Variable access</h3>
<p>Variable access:</p>

<pre>    &lt;: $var :&gt;
</pre>
<p>Field access:</p>

<pre>    &lt;: $var.0 :&gt;
    &lt;: $var.field :&gt;
    &lt;: $var.accessor :&gt;
    &lt;: $var[&quot;field&quot;] :&gt;
    &lt;: $var[0] :&gt;
</pre>
<p>Variables may be HASH references, ARRAY references, or objects. Because &quot;$var.field&quot; and $var[&quot;field&quot;] are the same semantics, $obj[&quot;accessor&quot;] syntax may be call object methods.</p> <h3>Literals</h3>
<p>Special:</p>

<pre>    : nil   # as undef, indicating &quot;nothing&quot;
    : true  # as the integer 1
    : false # as the integer 0
</pre>
<p>String:</p>

<pre>    : &quot;foo\n&quot; # the same as perl
    : 'foo\n' # the same as perl
</pre>
<p>Number:</p>

<pre>    : 42
    : 3.14
    : 0xFF   # hex
    : 0777   # octal
    : 0b1010 # binary
</pre>
<p>Array:</p>

<pre>    : for [1, 2, 3] -&gt; $i { ... }
</pre>
<p>Hash:</p>

<pre>    : foo({ foo =&gt; &quot;bar&quot; })
</pre>
<p>Note that &quot;{ ... }&quot; is always parsed as hash literals, so you don't need to use the &lt;+&gt; prefix as Perl sometimes requires:</p>

<pre>    :  {}.kv(); # ok
    : +{}.kv(); # also ok
</pre> <h3>Expressions</h3>
<p>Conditional operator (&quot;?:&quot;):</p>

<pre>    : $var.value == nil ? &quot;nil&quot; : $var.value
</pre>
<p>Relational operators (&quot;== != &lt; &lt;= &gt; &gt;=&quot;):</p>

<pre>    : $var == 10 ? &quot;10&quot;     : &quot;not 10&quot;
    : $var != 10 ? &quot;not 10&quot; : &quot;10&quot;
</pre>
<p>Note that &quot;==&quot; and &quot;!=&quot; are similar to Perl's &quot;eq&quot; and &quot;ne&quot; except that &quot;$var == nil&quot; is true <b>iff</b> <i>$var</i><i></i> is uninitialized, while other relational operators are numerical.</p>
<p>Arithmetic operators (&quot;+ - * / % min max&quot;):</p>

<pre>    : $var * 10_000
    : ($var % 10) == 0
    : 10 min 20 min 30 # 10
    : 10 max 20 max 30 # 30
</pre>
<p>Bitwise operators (&quot;prefix:&lt;+^&gt; +&amp; +| +^&quot;)</p>

<pre>    : 0x1010 +| 0x3200 # bitwise or:  0x3210
    : 0x1010 +&amp; 0x3200 # bitwise and: 0x1000
    : 0x1010 +^ 0x3200 # bitwise xor: 0x0210
    : +^0x1010         # bitwise neg: 0xFFFFEFEF (on 32 bit system)
</pre>
<p>Logical operators (&quot;! &amp;&amp; || // not and or&quot;)</p>

<pre>    : $var &gt;= 0 &amp;&amp; $var &lt;= 10 ? &quot;ok&quot; : &quot;too smaller or too larger&quot;
    : $var // &quot;foo&quot; # as a default value
</pre>
<p>String operators (&quot;~&quot;)</p>

<pre>    : &quot;[&quot; ~ $var ~ &quot;]&quot; # concatenation
</pre>
<p>The operator precedence is very like Perl's:</p>

<pre>    . () []
    prefix:&lt;!&gt; prefix:&lt;+&gt; prefix:&lt;-&gt; prefix:&lt;+^&gt;
    * / % x +&amp;
    + - ~ +| +^
    prefix:&lt;defined&gt;
    &lt; &lt;= &gt; &gt;=
    == !=
    |
    &amp;&amp;
    || // min max
    ?:
    not
    and
    or
</pre> <h3>Constants (or binding)</h3>
<p>You can define lexical constants with &quot;constant&quot;, which requires a bare word, and &quot;my&quot;, which requires a variable name.</p>

<pre>    : constant FOO = 42;
    : my      $foo = 42;
</pre>
<p>These two statements has the same semantics, so you cannot modify $foo.</p>

<pre>    : my $foo = 42; $foo = 3.14; # compile error!
</pre> <h3>Loops</h3>
<p>There are &quot;for&quot; loops that are like Perl's &quot;foreach&quot;.</p>

<pre>    : # iterate over an ARRAY reference
    : for $data -&gt; $item {
        [&lt;: $item.field :&gt;]
    : }
    : # iterate over a HASH reference
    : # You must specify how to iterate it (.keys(), .values() or .kv())
    : for $data.keys() -&gt; $key {
        &lt;: $key :&gt;=&lt;: $data[$key] :&gt;
    : }
</pre>
<p>And the &quot;for&quot; statement can take an &quot;else&quot; block:</p>

<pre>    : for $data -&gt; $item {
        [&lt;: $item.field :&gt;]
    : }
    : else {
        Nothing in data
    : }
</pre>
<p>The &quot;else&quot; block is executed if <i>$data</i><i></i> is an empty array or nil.</p>
<p>You can get the iterator index in &quot;for&quot; statements as &quot;$~ITERATOR_VAR&quot;:</p>

<pre>    : for $data -&gt; $item {
        : if ($~item % 2) == 0 {
            Even (0, 2, 4, ...)
        : }
        : else {
            Odd (1, 3, 5, ...)
        : }
    : }
</pre>
<p>&quot;$~ITERATOR_VAR&quot; is a pseudo object, so you can access its elements via the dot-name syntax.</p>

<pre>    : for $data -&gt; $i {
        : $~i       # 0-origin iterator index (0, 1, 2, ...)
        : $~i.index # the same as $~i
        : $~i.count # the same as $~i + 1
        : if ($~i.index % 2) == 0 {
            even
        : }
        : else {
            odd
        : }
        : $~i.cycle(&quot;even&quot;, &quot;odd&quot;) # =&gt; &quot;even&quot; -&gt; &quot;odd&quot; -&gt; &quot;even&quot; -&gt; &quot;odd&quot; ...
    : }
</pre>
<p>Supported iterator elements are &quot;index :Int&quot;, &quot;count :Int&quot;, &quot;body : ArrayRef&quot;, &quot;size : Int&quot;, &quot;max_index :Int&quot;, &quot;is_first :Bool&quot;, &quot;is_last :Bool&quot;, &quot;peek_next :Any&quot;, &quot;peek_prev :Any&quot;, &quot;cycle(...) :Any&quot;.</p>
<p>&quot;while&quot; loops are also supported in the same semantics as Perl's:</p>

<pre>    : # $obj might be an iteratable object
    : while $dbh.fetch() -&gt; $item {
        [&lt;: $item.field :&gt;]
    : }
</pre>
<p>&quot;while defined expr -&gt; $item&quot; is interpreted as &quot;while defined(my $item = expr)&quot; for convenience.</p>

<pre>    : while defined $dbh.fetch() -&gt; $item {
        [&lt;: $item # $item can be false-but-defined :&gt;]
    : }
</pre>
<p>Loop control statements, namely &quot;next&quot; and &quot;last&quot;, are also supported in both &quot;for&quot; and &quot;while&quot; loops.</p>

<pre>    : for $data -&gt; $item {
        : last if $item == 42
        ...
    : }
</pre> <h3>Conditional statements</h3>
<p>There are &quot;if-else&quot; and &quot;given-when&quot; conditional statements.</p>
<p>&quot;if-else&quot;:</p>

<pre>    : if $var == nil {
        $var is nil.
    : }
    : else if $var != &quot;foo&quot; { # elsif is okay
        $var is not nil nor &quot;foo&quot;.
    : }
    : else {
        $var is &quot;foo&quot;.
    : }
    : if( $var &gt;= 1 &amp;&amp; $var &lt;= 10 ) {
        $var is 1 .. 10
    : }
</pre>
<p>Note that &quot;if&quot; doesn't require parens, so the following code is okay:</p>

<pre>    : if ($var + 10) == 20 { } # OK
</pre>
<p>&quot;given-when&quot;(also known as <b>switch statement</b>):</p>

<pre>    : given $var {
    :   when &quot;foo&quot; {
            it is foo.
    :   }
    :   when [&quot;bar&quot;, &quot;baz&quot; ] {
            it is either bar or baz.
    :   }
    :   default {
            it is not foo nor bar.
        }
    : }
</pre>
<p>You can specify the topic variable.</p>

<pre>    : given $var -&gt; $it {
    :   when &quot;foo&quot; {
            it is foo.
    :   }
    :   when $it == &quot;bar&quot; or $it == &quot;baz&quot; {
            it is either bar or baz.
    :   }
    : }
</pre> <h3>Functions and filters</h3>
<p>You can register functions via &quot;function&quot; or &quot;module&quot; options for &quot;Text::Xslate-&gt;new()&quot;.</p>
<p>Once you have registered functions, you can call them with the &quot;()&quot; operator. &quot;infix:&lt;|&gt;&quot; is also supported as a syntactic sugar to &quot;()&quot;.</p>

<pre>    : f()        # without args
    : f(1, 2, 3) # with args
    : 42 | f     # the same as f(42)
</pre>
<p>Functions are just Perl's subroutines, so you can define dynamic functions (a.k.a. dynamic filters), which is a subroutine that returns another subroutine:</p>

<pre>    # code
    sub mk_indent {
        my($prefix) = @_;
        return sub {
            my($str) = @_;
            $str =~ s/^/$prefix/xmsg;
            return $str;
        }
    }
    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            indent =&gt; \&amp;mk_indent,
        },
    );
    :# template
    : $value | indent(&quot;&gt; &quot;) # Template-Toolkit like
    : indent(&quot;&gt; &quot;)($value)  # This is also valid
</pre>
<p>&quot;example/dynamic_functions.tx&quot; has examples of dynamic functions being used with block, function and filter syntax, and with scalar, hash and array objects.</p>
<p>There are several builtin functions, which you cannot redefine:</p>

<pre>    : $var | mark_raw   # marks it as a raw string
    : $var | raw        # synonym to mark_raw
    : $var | unmark_raw # removes &quot;raw&quot; marker from it
    : $var | html       # does html-escape to it and marks it as raw
    : $var | dump       # dumps it with Data::Dumper
</pre>
<p>Note that you should not use &quot;mark_raw&quot; in templates because it can make security hole easily just like as type casts in C. If you want to generate HTML components dynamically, e.g. by HTML form builders, application code should be responsible to make strings as marked &quot;raw&quot;.</p> <h3>Methods</h3>
<p>When <i>$var</i><i></i> is an object instance, you can call its methods with the dot operator.</p>

<pre>    &lt;: $var.method() :&gt;
    &lt;: $var.method(1, 2, 3) :&gt;
    &lt;: $var.method( foo =&gt; [ 1, 2, 3 ] ) :&gt;
</pre>
<p>There is an autoboxing mechanism that provides primitive types with builtin methods. See Text::Xslate::Manual::Builtin for details.</p>
<p>You can define more primitive methods with the &quot;function&quot; option. See Text::Xslate.</p> <h3>Template inclusion</h3>
<p>Template inclusion is a traditional way to extend templates.</p>

<pre>    : include &quot;foo.tx&quot;;
    : include &quot;foo.tx&quot; { var1 =&gt; value1, var2 =&gt; value2, ... };
    : include &quot;foo.tx&quot; {$vars}; # use $vars as the params
</pre>
<p>if a var exist in the {$vars} and __ROOT__, the one in {$vars} will win.</p>
<p>also, be careful about the order of vars.</p>

<pre>    : include &quot;foo.tx&quot; { var1 =&gt; $id, id =&gt; $var, var2 =&gt; $id }
</pre>
<p>var1 and var2 will be replaced by $id, var2 will be replaced by $var, because the value of id is changed</p>
<p>As &quot;cascade&quot; does, &quot;include&quot; allows barewords:</p>

<pre>    : include foo      # the same as 'foo.tx'
    : include foo::bar # the same as 'foo/bar.tx'
</pre>
<p>Xslate templates may be recursively included, but the including depth is limited to 100.</p> <h3>Template cascading</h3>
<p>Template cascading is another way to extend templates other than &quot;include&quot;.</p>
<p>First, make base templates <i>myapp/base.tx</i>:</p>

<pre>    : block title -&gt; { # with default
        [My Template!]
    : }
    : block body -&gt; { } # without default
</pre>
<p>Then extend from base templates with the &quot;cascade&quot; keyword:</p>

<pre>    : cascade myapp::base
    : cascade myapp::base { var1 =&gt; value1, var2 =&gt; value2, ...}
    : cascade myapp::base with myapp::role1, myapp::role2
    : cascade with myapp::role1, myapp::role2
</pre>
<p>In derived templates, you may extend templates (e.g. <i>myapp/foo.tx</i>) with block modifiers &quot;before&quot;, &quot;around&quot; (or &quot;override&quot;) and &quot;after&quot;.</p>

<pre>    : # cascade &quot;myapp/base.tx&quot; is also okay
    : cascade myapp::base
    : # use default title
    : around body -&gt; {
        My template body!
    : }
</pre>
<p>And, make yet another derived template <i>myapp/bar.tx</i>:</p>

<pre>    : cascade myapp::foo
    : around title -&gt; {
        --------------
        : super
        --------------
    : }
    : before body -&gt; {
        Before body!
    : }
    : after body -&gt; {
        After body!
    : }
</pre>
<p>Then render it as usual.</p>

<pre>    my $tx = Text::Xslate-&gt;new( file =&gt; 'myapp/bar.tx' );
    $tx-&gt;render({});
</pre>
<p>The result is something like this:</p>

<pre>        --------------
        [My Template!]
        --------------
        Before body!
        My template body!
        After body!
</pre>
<p>You can also cascade templates just like Moose's roles:</p>

<pre>    : cascade myapp::base with myapp::role1, myapp::role2
</pre>
<p>You can omit the base template.</p>
<p>Given a file <i>myapp/hello.tx</i>:</p>

<pre>    : around hello -&gt; {
        --------------
        : super
        --------------
    : }
</pre>
<p>Then the main template:</p>

<pre>    : cascade with myapp::hello
    : block hello -&gt; {
        Hello, world!
    : }
</pre>
<p>Output:</p>

<pre>        --------------
        Hello, world!
        --------------
</pre>
<p>In fact, you can omit the base template, and components can include any macros.</p>
<p>Given a file <i>common.tx</i></p>

<pre>    : macro hello -&gt; $lang {
        Hello, &lt;: $lang :&gt; world!
    : }
    : around title -&gt; {
        --------------
        : super
        --------------
    : }
</pre>
<p>The main template:</p>

<pre>    : cascade with common
    : block title -&gt; {
        Hello, world!
    : }
    : hello(&quot;Xslate&quot;)
</pre>
<p>Output:</p>

<pre>        --------------
        Hello, world!
        --------------
    Hello, Xslate world!
</pre>
<p>There is a limitation that you cannot pass variables to the &quot;cascade&quot; keyword, because template cascading is statically processed.</p> <h3>Macro blocks</h3>
<p>Macros are supported, which are called in the same way as functions and return a &quot;raw&quot; string. Macros return what their bodies render, so they cannot return references or objects, including other macros.</p>

<pre>    : macro add -&gt;($x, $y) {
    :   $x + $y;
    : }
    : add(10, 20)
    : macro signature -&gt; {
        This is foo version &lt;: $VERSION :&gt;
    : }
    : signature()
    : macro factorial -&gt; $x {
    :   $x == 0 ? 1 : $x * factorial($x-1)
    : }
    : factorial(1)  # as a function
    : 1 | factorial # as a filter
</pre>
<p>If you want to html-escape the return values of macros, you can use &quot;unmark_raw&quot; to remove &quot;raw-ness&quot; from the values.</p>

<pre>    : macro em -&gt; $s {
    &lt;em&gt;&lt;: $s :&gt;&lt;/em&gt;
    : }
    : em(&quot;foo&quot;)               # renders &quot;&lt;em&gt;foo&lt;/em&gt;&quot;
    : em(&quot;foo&quot;) | unmark_raw  # renders &quot;&amp;lt;em&amp;gt;foo&amp;lt;em&amp;gt;&quot;
</pre>
<p>Because macros are first-class objects, you can bind them to symbols.</p>

<pre>    &lt;: macro foo -&gt; { &quot;foo&quot; }
       macro bar -&gt; { &quot;bar&quot; }
       my $dispatcher = {
           foo =&gt; foo,
           bar =&gt; bar,
       }; -:&gt;
    : $dispatcher{$key}()
</pre>
<p>Anonymous macros are also supported, although they can return only strings. They might be useful for callbacks to high-level functions or methods.</p>

<pre>    &lt;: -&gt; $x, $y { $x + $y }(1, 2) # =&gt; 3 :&gt;
</pre>
<p>The &quot;block&quot; keyword is used to make a group of template code, and you can apply filters to that block with &quot;infix:&lt;|&gt;&quot;. Here is an example to embed HTML source code into templates.</p>
<p>Template:</p>

<pre>    : block source | unmark_raw -&gt; {
        &lt;em&gt;Hello, world!&lt;/em&gt;
    : }
</pre>
<p>Output:</p>

<pre>    &amp;lt;em&amp;gt;Hello, world!&amp;lt;/em&amp;gt;
</pre>
<p>See also &quot;Using FillInForm&quot; in Text::Xslate::Manual::Cookbook for another example to use this block filter syntax.</p>
<p>Note that closures are not supported.</p> <h3>Chomping newlines</h3>
<p>You can add &quot;-&quot; to the immediate start or end of a directive tag to control the newline chomping options to keep the output clean. The starting &quot;-&quot; removes leading newlines and the ending &quot;-&quot; removes trailing ones.</p> <h3>Special keywords</h3>
<p>There are special keywords:</p>
<dl> 
<dt>__FILE__</dt> 
<dd>Indicates the current file name. Equivalent to &quot;Text::Xslate-&gt;current_file&quot;.</dd> 
<dt>__LINE__</dt> 
<dd>Indicates the current line number. Equivalent to &quot;Text::Xslate-&gt;current_line&quot;.</dd> 
<dt>__ROOT__</dt> 
<dd>Means the root of the parameters. Equivalent to &quot;Text::Xslate-&gt;current_vars&quot;.</dd>
</dl> <h3>Comments</h3>
<p>Comments start from &quot;#&quot; to a new line or semicolon.</p>

<pre>    :# this is a comment
    &lt;:
      # this is also a comment
      $foo # $foo is rendered
    :&gt;
    &lt;: $bar # this is ok :&gt;
    &lt;: # this is comment; $baz # $baz is rendered :&gt;
</pre> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
