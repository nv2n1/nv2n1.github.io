---
title: "autovivification(3)"
name: "autovivification"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autovivification/"
description: "autovivification – Lexically disable autovivification."
---

<p>autovivification – Lexically disable autovivification.</p> <h2>VERSION</h2>
<p>Version 0.18</p> <h2>SYNOPSIS</h2>
<pre><code>    no autovivification;
    my $hashref;
    my $a = $hashref-&gt;{key_a};       # $hashref stays undef
    if (exists $hashref-&gt;{option}) { # Still undef
     ...
    }
    delete $hashref-&gt;{old};          # Still undef again
    $hashref-&gt;{new} = $value;        # Vivifies to { new =&gt; $value }</code></pre><h2>DESCRIPTION</h2>
<p>When an undefined variable is dereferenced, it gets silently upgraded to an array or hash reference (depending of the type of the dereferencing). This behaviour is called <i>autovivification</i> and usually does what you mean (e.g. when you store a value) but it may be unnatural or surprising because your variables gets populated behind your back. This is especially true when several levels of dereferencing are involved, in which case all levels are vivified up to the last, or when it happens in intuitively read-only constructs like &quot;exists&quot;.</p>
<p>This pragma lets you disable autovivification for some constructs and optionally throws a warning or an error when it would have happened.</p> <h2>METHODS</h2> <h3>&quot;unimport&quot;</h3>
<pre>    no autovivification; # defaults to qw&lt;fetch exists delete&gt;
    no autovivification qw&lt;fetch store exists delete&gt;;
    no autovivification warn   =&gt; @categories;
    no autovivification strict =&gt; @categories;
</pre>
<p>Magically called when &quot;no autovivification @opts&quot; is encountered. Enables the features given in @opts, which can be :</p>
<ul> <li>'fetch' <p>Turns off autovivification for rvalue dereferencing expressions, such as :</p>  <pre>    $value = $arrayref-&gt;[$idx]
    $value = $hashref-&gt;{$key}
    keys %$hashref
    values %$hashref
    </pre> <p>Starting from perl 5.11, it also covers &quot;keys&quot; and &quot;values&quot; on array references :</p>  <pre>    keys @$arrayref
    values @$arrayref
    </pre> <p>When the expression would have autovivified, &quot;undef&quot; is returned for a plain fetch, while &quot;keys&quot; and &quot;values&quot; return 0 in scalar context and the empty list in list context.</p> </li> <li>'exists' <p>Turns off autovivification for dereferencing expressions that are parts of an &quot;exists&quot;, such as :</p>  <pre>    exists $arrayref-&gt;[$idx]
    exists $hashref-&gt;{$key}
    </pre> <p>'' is returned when the expression would have autovivified.</p> </li> <li>'delete' <p>Turns off autovivification for dereferencing expressions that are parts of a &quot;delete&quot;, such as :</p>  <pre>    delete $arrayref-&gt;[$idx]
    delete $hashref-&gt;{$key}
    </pre> <p>&quot;undef&quot; is returned when the expression would have autovivified.</p> </li> <li>'store' <p>Turns off autovivification for lvalue dereferencing expressions, such as :</p>  <pre>    $arrayref-&gt;[$idx] = $value
    $hashref-&gt;{$key} = $value
    for ($arrayref-&gt;[$idx]) { ... }
    for ($hashref-&gt;{$key}) { ... }
    function($arrayref-&gt;[$idx])
    function($hashref-&gt;{$key})
    </pre> <p>An exception is thrown if vivification is needed to store the value, which means that effectively you can only assign to levels that are already defined. In the example, this would require $arrayref (resp. $hashref) to already be an array (resp. hash) reference.</p> </li> <li>'warn' <p>Emits a warning when an autovivification is avoided for the categories specified in @opts.</p> <p>Note that &quot;no autovivification 'warn'&quot; currently does nothing by itself, in particular it does not make the default categories warn. This behaviour may change in a future version of this pragma.</p> </li> <li>'strict' <p>Throws an exception when an autovivification is avoided for the categories specified in @opts.</p> <p>Note that &quot;no autovivification 'strict'&quot; currently does nothing by itself, in particular it does not make the default categories die. This behaviour may change in a future version of this pragma.</p> </li>
</ul>
<p>Each call to &quot;unimport&quot; <b>adds</b> the specified features to the ones already in use in the current lexical scope.</p>
<p>When @opts is empty, it defaults to &quot;qw&lt;fetch exists delete&gt;&quot;.</p> <h3>&quot;import&quot;</h3>
<pre>    use autovivification; # default Perl behaviour
    use autovivification qw&lt;fetch store exists delete&gt;;
</pre>
<p>Magically called when &quot;use autovivification @opts&quot; is encountered. Disables the features given in @opts, which can be the same as for &quot;unimport&quot;.</p>
<p>Each call to &quot;import&quot; <b>removes</b> the specified features to the ones already in use in the current lexical scope.</p>
<p>When @opts is empty, it defaults to restoring the original Perl autovivification behaviour.</p> <h2>CONSTANTS</h2> <h3>&quot;A_THREADSAFE&quot;</h3>
<p>True if and only if the module could have been built with thread-safety features enabled. This constant only has a meaning when your perl is threaded, otherwise it will always be false.</p> <h3>&quot;A_FORKSAFE&quot;</h3>
<p>True if and only if this module could have been built with fork-safety features enabled. This constant will always be true, except on Windows where it is false for perl 5.10.0 and below.</p> <h2>CAVEATS</h2>
<p>Using this pragma will cause a slight global slowdown of any subsequent compilation phase that happens anywere in your code - even outside of the scope of use of &quot;no autovivification&quot; - which may become noticeable if you rely heavily on numerous calls to &quot;eval STRING&quot;.</p>
<p>The pragma doesn't apply when one dereferences the returned value of an array or hash slice, as in &quot;@array[$id]-&gt;{member}&quot; or &quot;@hash{$key}-&gt;{member}&quot;. This syntax is valid Perl, yet it is discouraged as the slice is here useless since the dereferencing enforces scalar context. If warnings are turned on, Perl will complain about one-element slices.</p>
<p>Autovivifications that happen in code &quot;eval&quot;'d during the global destruction phase of a spawned thread or pseudo-fork (the processes used internally for the &quot;fork&quot; emulation on Windows) are not reported.</p> <h2>DEPENDENCIES</h2>
<p>perl 5.8.3.</p>
<p>A C compiler. This module may happen to build with a C++ compiler as well, but don't rely on it, as no guarantee is made in this regard.</p>
<p>XSLoader (standard since perl 5.6.0).</p> <h2>SEE ALSO</h2>
<p>perlref.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-autovivification at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=autovivification&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc autovivification
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Matt S. Trout asked for it.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2012,2013,2014,2015,2017 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
