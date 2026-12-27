---
title: "feature(3)"
name: "feature"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feature/"
description: "feature – Perl pragma to enable new features"
---

<p>feature – Perl pragma to enable new features</p> <h2>SYNOPSIS</h2>
<pre><code>    use feature qw(fc say);
    # Without the "use feature" above, this code would not be able to find
    # the built-ins "say" or "fc":
    say "The case-folded version of $x is: " . fc $x;
    # set features to match the :5.36 bundle, which may turn off or on
    # multiple features (see "FEATURE BUNDLES" below)
    use feature ':5.36';
    # implicitly loads :5.36 feature bundle
    use v5.36;</code></pre><h2>DESCRIPTION</h2>
<p>It is usually impossible to add new syntax to Perl without breaking some existing programs. This pragma provides a way to minimize that risk. New syntactic constructs, or new semantic meanings to older constructs, can be enabled by &quot;use feature 'foo'&quot;, and will be parsed only when the appropriate feature pragma is in scope. (Nevertheless, the &quot;CORE::&quot; prefix provides access to all Perl keywords, regardless of this pragma.)</p> <h3>Lexical effect</h3>
<p>Like other pragmas (&quot;use strict&quot;, for example), features have a lexical effect. &quot;use feature qw(foo)&quot; will only make the feature &quot;foo&quot; available from that point to the end of the enclosing block.</p>

<pre>    {
        use feature 'say';
        say &quot;say is available here&quot;;
    }
    print &quot;But not here.\n&quot;;
</pre> <h3>&quot;no feature&quot;</h3>
<p>Features can also be turned off by using &quot;no feature &quot;foo&quot;&quot;. This too has lexical effect.</p>

<pre>    use feature 'say';
    say &quot;say is available here&quot;;
    {
        no feature 'say';
        print &quot;But not here.\n&quot;;
    }
    say &quot;Yet it is here.&quot;;
</pre>
<p>&quot;no feature&quot; with no features specified will reset to the default group. To disable <i>all</i> features (an unusual request!) use &quot;no feature ':all'&quot;.</p> <h2>AVAILABLE FEATURES</h2>
<p>Read &quot;FEATURE BUNDLES&quot; for the feature cheat sheet summary.</p> <h3>The 'say' feature</h3>
<p>&quot;use feature 'say'&quot; tells the compiler to enable the Raku-inspired &quot;say&quot; function.</p>
<p>See &quot;say&quot; in perlfunc for details.</p>
<p>This feature is available starting with Perl 5.10.</p> <h3>The 'state' feature</h3>
<p>&quot;use feature 'state'&quot; tells the compiler to enable &quot;state&quot; variables.</p>
<p>See &quot;Persistent Private Variables&quot; in perlsub for details.</p>
<p>This feature is available starting with Perl 5.10.</p> <h3>The 'smartmatch' feature</h3>
<p>&quot;use feature 'smartmatch'&quot; tells the compiler to enable the smartmatch operator &quot;~~&quot;. It is enabled by default, but can be turned off to disallow the &quot;~~&quot; operator.</p>
<p>This feature is disabled by default in the 5.42 feature bundle onwards:</p>

<pre>  $x ~~ $y; # fine
  use v5.42;
  $x ~~ $y; # error
</pre>
<p>This has no effect on the implicit smartmatches done by &quot;when&quot;.</p>
<p>See &quot;Smartmatch Operator&quot; in perlop for details.</p> <h3>The 'switch' feature</h3>
<p>&quot;use feature 'switch'&quot; tells the compiler to enable the Raku given/when construct.</p>
<p>See &quot;Switch Statements&quot; in perlsyn for details.</p>
<p>This feature is available starting with Perl 5.10. It is enabled by feature bundles 5.10 through 5.34, and disabled from the 5.36 feature bundle onwards.</p> <h3>The 'unicode_strings' feature</h3>
<p>&quot;use feature 'unicode_strings'&quot; tells the compiler to use Unicode rules in all string operations executed within its scope (unless they are also within the scope of either &quot;use locale&quot; or &quot;use bytes&quot;). The same applies to all regular expressions compiled within the scope, even if executed outside it. It does not change the internal representation of strings, but only how they are interpreted.</p>
<p>&quot;no feature 'unicode_strings'&quot; tells the compiler to use the traditional Perl rules wherein the native character set rules is used unless it is clear to Perl that Unicode is desired. This can lead to some surprises when the behavior suddenly changes. (See &quot;The &quot;Unicode Bug&quot;&quot; in perlunicode for details.) For this reason, if you are potentially using Unicode in your program, the &quot;use feature 'unicode_strings'&quot; subpragma is <b>strongly</b> recommended.</p>
<p>This feature is available starting with Perl 5.12; was almost fully implemented in Perl 5.14; and extended in Perl 5.16 to cover &quot;quotemeta&quot;; was extended further in Perl 5.26 to cover the range operator; and was extended again in Perl 5.28 to cover special-cased whitespace splitting.</p> <h3>The 'unicode_eval' and 'evalbytes' features</h3>
<p>Together, these two features are intended to replace the legacy string &quot;eval&quot; function, which behaves problematically in some instances. They are available starting with Perl 5.16, and are enabled by default by a &quot;use 5.16&quot; or higher declaration.</p>
<p>&quot;unicode_eval&quot; changes the behavior of plain string &quot;eval&quot; to work more consistently, especially in the Unicode world. Certain (mis)behaviors couldn't be changed without breaking some things that had come to rely on them, so the feature can be enabled and disabled. Details are at &quot;Under the &quot;unicode_eval&quot; feature&quot; in perlfunc.</p>
<p>&quot;evalbytes&quot; is like string &quot;eval&quot;, but it treats its argument as a byte string. Details are at &quot;evalbytes EXPR&quot; in perlfunc. Without a &quot;use feature 'evalbytes'&quot; nor a &quot;use v5.16&quot; (or higher) declaration in the current scope, you can still access it by instead writing &quot;CORE::evalbytes&quot;.</p> <h3>The 'current_sub' feature</h3>
<p>This provides the &quot;__SUB__&quot; token that returns a reference to the current subroutine or &quot;undef&quot; outside of a subroutine.</p>
<p>This feature is available starting with Perl 5.16.</p> <h3>The 'array_base' feature</h3>
<p>This feature supported the legacy $[ variable. See &quot;$[&quot; in perlvar. It was on by default but disabled under &quot;use v5.16&quot; (see &quot;IMPLICIT LOADING&quot;, below) and unavailable since perl 5.30.</p>
<p>This feature is available under this name starting with Perl 5.16. In previous versions, it was simply on all the time, and this pragma knew nothing about it.</p> <h3>The 'fc' feature</h3>
<p>&quot;use feature 'fc'&quot; tells the compiler to enable the &quot;fc&quot; function, which implements Unicode casefolding.</p>
<p>See &quot;fc&quot; in perlfunc for details.</p>
<p>This feature is available from Perl 5.16 onwards.</p> <h3>The 'lexical_subs' feature</h3>
<p>In Perl versions prior to 5.26, this feature enabled declaration of subroutines via &quot;my sub foo&quot;, &quot;state sub foo&quot; and &quot;our sub foo&quot; syntax. See &quot;Lexical Subroutines&quot; in perlsub for details.</p>
<p>This feature is available from Perl 5.18 onwards. From Perl 5.18 to 5.24, it was classed as experimental, and Perl emitted a warning for its usage, except when explicitly disabled:</p>

<pre>  no warnings &quot;experimental::lexical_subs&quot;;
</pre>
<p>As of Perl 5.26, use of this feature no longer triggers a warning, though the &quot;experimental::lexical_subs&quot; warning category still exists (for compatibility with code that disables it). In addition, this syntax is not only no longer experimental, but it is enabled for all Perl code, regardless of what feature declarations are in scope.</p> <h3>The 'postderef' and 'postderef_qq' features</h3>
<p>The 'postderef_qq' feature extends the applicability of postfix dereference syntax so that postfix array dereference, postfix scalar dereference, and postfix array highest index access are available in double-quotish interpolations. For example, it makes the following two statements equivalent:</p>

<pre>  my $s = &quot;[@{ $h-&gt;{a} }]&quot;;
  my $s = &quot;[$h-&gt;{a}-&gt;@*]&quot;;
</pre>
<p>This feature is available from Perl 5.20 onwards. In Perl 5.20 and 5.22, it was classed as experimental, and Perl emitted a warning for its usage, except when explicitly disabled:</p>

<pre>  no warnings &quot;experimental::postderef&quot;;
</pre>
<p>As of Perl 5.24, use of this feature no longer triggers a warning, though the &quot;experimental::postderef&quot; warning category still exists (for compatibility with code that disables it).</p>
<p>The 'postderef' feature was used in Perl 5.20 and Perl 5.22 to enable postfix dereference syntax outside double-quotish interpolations. In those versions, using it triggered the &quot;experimental::postderef&quot; warning in the same way as the 'postderef_qq' feature did. As of Perl 5.24, this syntax is not only no longer experimental, but it is enabled for all Perl code, regardless of what feature declarations are in scope.</p> <h3>The 'signatures' feature</h3>
<p>This enables syntax for declaring subroutine arguments as lexical variables. For example, for this subroutine:</p>

<pre>    sub foo ($left, $right) {
        return $left + $right;
    }
</pre>
<p>Calling &quot;foo(3, 7)&quot; will assign 3 into $left and 7 into $right.</p>
<p>See &quot;Signatures&quot; in perlsub for details.</p>
<p>This feature is available from Perl 5.20 onwards. From Perl 5.20 to 5.34, it was classed as experimental, and Perl emitted a warning for its usage, except when explicitly disabled:</p>

<pre>  no warnings &quot;experimental::signatures&quot;;
</pre>
<p>As of Perl 5.36, use of this feature no longer triggers a warning, though the &quot;experimental::signatures&quot; warning category still exists (for compatibility with code that disables it). This feature is now considered stable, and is enabled automatically by &quot;use v5.36&quot; (or higher).</p> <h3>The 'refaliasing' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::refaliasing&quot;;
</pre>
<p>This enables aliasing via assignment to references:</p>

<pre>    \$a = \$b; # $a and $b now point to the same scalar
    \@a = \@b; #                     to the same array
    \%a = \%b;
    \&amp;a = \&amp;b;
    foreach \%hash (@array_of_hash_refs) {
        ...
    }
</pre>
<p>See &quot;Assigning to References&quot; in perlref for details.</p>
<p>This feature is available from Perl 5.22 onwards.</p> <h3>The 'bitwise' feature</h3>
<p>This makes the four standard bitwise operators (&quot;&amp; | ^ ~&quot;) treat their operands consistently as numbers, and introduces four new dotted operators (&quot;&amp;. |. ^. ~.&quot;) that treat their operands consistently as strings. The same applies to the assignment variants (&quot;&amp;= |= ^= &amp;.= |.= ^.=&quot;).</p>
<p>See &quot;Bitwise String Operators&quot; in perlop for details.</p>
<p>This feature is available from Perl 5.22 onwards. Starting in Perl 5.28, &quot;use v5.28&quot; will enable the feature. Before 5.28, it was still experimental and would emit a warning in the &quot;experimental::bitwise&quot; category.</p> <h3>The 'declared_refs' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::declared_refs&quot;;
</pre>
<p>This allows a reference to a variable to be declared with &quot;my&quot;, &quot;state&quot;, or &quot;our&quot;, or localized with &quot;local&quot;. It is intended mainly for use in conjunction with the &quot;refaliasing&quot; feature. See &quot;Declaring a Reference to a Variable&quot; in perlref for examples.</p>
<p>This feature is available from Perl 5.26 onwards.</p> <h3>The 'isa' feature</h3>
<p>This allows the use of the &quot;isa&quot; infix operator, which tests whether the scalar given by the left operand is an object of the class given by the right operand. See &quot;Class Instance Operator&quot; in perlop for more details.</p>
<p>This feature is available from Perl 5.32 onwards. From Perl 5.32 to 5.34, it was classed as experimental, and Perl emitted a warning for its usage, except when explicitly disabled:</p>

<pre>    no warnings &quot;experimental::isa&quot;;
</pre>
<p>As of Perl 5.36, use of this feature no longer triggers a warning (though the &quot;experimental::isa&quot; warning category still exists for compatibility with code that disables it). This feature is now considered stable, and is enabled automatically by &quot;use v5.36&quot; (or higher).</p> <h3>The 'indirect' feature</h3>
<p>This feature allows the use of indirect object syntax for method calls, e.g. &quot;new Foo 1, 2;&quot;. It is enabled by default, but can be turned off to disallow indirect object syntax.</p>
<p>This feature is available under this name from Perl 5.32 onwards. In previous versions, it was simply on all the time. To disallow (or warn on) indirect object syntax on older Perls, see the indirect CPAN module. It is disabled from the 5.36 feature bundle onwards.</p> <h3>The 'multidimensional' feature</h3>
<p>This feature enables multidimensional array emulation, a perl 4 (or earlier) feature that was used to emulate multidimensional arrays with hashes. This works by converting code like $foo{$x, $y} into $foo{join($;, $x, $y)}. It is enabled by default, but can be turned off to disable multidimensional array emulation.</p>
<p>When this feature is disabled the syntax that is normally replaced will report a compilation error.</p>
<p>This feature is available under this name from Perl 5.34 onwards. In previous versions, it was simply on all the time. It is disabled from the 5.36 feature bundle onwards.</p>
<p>You can use the multidimensional module on CPAN to disable multidimensional array emulation for older versions of Perl.</p> <h3>The 'bareword_filehandles' feature</h3>
<p>This feature enables bareword filehandles for builtin functions operations, a generally discouraged practice. It is enabled by default, but can be turned off to disable bareword filehandles, except for the exceptions listed below.</p>
<p>The perl built-in filehandles &quot;STDIN&quot;, &quot;STDOUT&quot;, &quot;STDERR&quot;, &quot;DATA&quot;, &quot;ARGV&quot;, &quot;ARGVOUT&quot; and the special &quot;_&quot; are always enabled.</p>
<p>This feature is available under this name from Perl 5.34 onwards. In previous versions it was simply on all the time. It is disabled from the 5.38 feature bundle onwards.</p>
<p>You can use the bareword::filehandles module on CPAN to disable bareword filehandles for older versions of perl.</p> <h3>The 'try' feature</h3>
<p><b>WARNING</b>: This feature is still partly experimental, and the implementation may change or be removed in future versions of Perl.</p>
<p>This feature enables the &quot;try&quot; and &quot;catch&quot; syntax, which allows exception handling, where exceptions thrown from the body of the block introduced with &quot;try&quot; are caught by executing the body of the &quot;catch&quot; block.</p>
<p>This feature is available starting in Perl 5.34. Before Perl 5.40 it was classed as experimental, and Perl emitted a warning for its usage, except when explicitly disabled:</p>

<pre>    no warnings &quot;experimental::try&quot;;
</pre>
<p>As of Perl 5.40, use of this feature without a &quot;finally&quot; block no longer triggers a warning. The optional &quot;finally&quot; block is still considered experimental and emits a warning, except when explicitly disabled as above.</p>
<p>For more information, see &quot;Try Catch Exception Handling&quot; in perlsyn.</p> <h3>The 'defer' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::defer&quot;;
</pre>
<p>This feature enables the &quot;defer&quot; block syntax, which allows a block of code to be deferred until when the flow of control leaves the block which contained it. For more details, see &quot;defer&quot; in perlsyn.</p>
<p>This feature is available starting in Perl 5.36.</p> <h3>The 'extra_paired_delimiters' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::extra_paired_delimiters&quot;;
</pre>
<p>This feature enables the use of more paired string delimiters than the traditional four, &quot;&lt;  &gt;&quot;, &quot;( )&quot;, &quot;{ }&quot;, and &quot;[ ]&quot;. When this feature is on, for example, you can say &quot;qr«pat»&quot;.</p>
<p>As with any usage of non-ASCII delimiters in a UTF-8-encoded source file, you will want to ensure the parser will decode the source code from UTF-8 bytes with a declaration such as &quot;use utf8&quot;.</p>
<p>This feature is available starting in Perl 5.36.</p>
<p>For a full list of the available characters, see &quot;List of Extra Paired Delimiters&quot; in perlop.</p> <h3>The 'module_true' feature</h3>
<p>This feature removes the need to return a true value at the end of a module loaded with &quot;require&quot; or &quot;use&quot;. Any errors during compilation will cause failures, but reaching the end of the module when this feature is in effect will prevent &quot;perl&quot; from throwing an exception that the module &quot;did not return a true value&quot;.</p> <h3>The 'class' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::class&quot;;
</pre>
<p>This feature enables the &quot;class&quot; block syntax and other associated keywords which implement the &quot;new&quot; object system, previously codenamed &quot;Corinna&quot;.</p> <h3>The 'apostrophe_as_package_separator' feature</h3>
<p>This feature enables use &quot;'&quot; (apostrophe) as an alternative to using &quot;::&quot; as a separate in package and other global names.</p>
<p>This is enabled by default, but disabled from the 5.42 feature bundle onwards. In previous versions it was enabled all the time.</p>
<p>This only disables &quot;'&quot; in symbols in your source code, the internal conversion from &quot;'&quot; to &quot;::&quot;, including for symbolic references, is always enabled.</p> <h3>The 'keyword_any' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::keyword_any&quot;;
</pre>
<p>This feature enables the &quot;any&quot; operator keyword. This allow testing whether any of the values in a list satisfy a given condition, with short-circuiting behaviour as soon as it finds one.</p> <h3>The 'keyword_all' feature</h3>
<p><b>WARNING</b>: This feature is still experimental and the implementation may change or be removed in future versions of Perl. For this reason, Perl will warn when you use the feature, unless you have explicitly disabled the warning:</p>

<pre>    no warnings &quot;experimental::keyword_all&quot;;
</pre>
<p>This feature enables the &quot;all&quot; operator keyword. This allow testing whether all of the values in a list satisfy a given condition, with short-circuiting behaviour as soon as it finds one that does not.</p> <h2>FEATURE BUNDLES</h2>
<p>It's possible to load multiple features together, using a <i>feature bundle</i>. The name of a feature bundle is prefixed with a colon, to distinguish it from an actual feature.</p>

<pre>  use feature &quot;:5.10&quot;;
</pre>
<p>The following feature bundles are available:</p>

<pre>  bundle    features included
  --------- -----------------
  :default  indirect multidimensional
            bareword_filehandles
            apostrophe_as_package_separator smartmatch
  :5.10     apostrophe_as_package_separator
            bareword_filehandles indirect
            multidimensional say smartmatch state switch
  :5.12     apostrophe_as_package_separator
            bareword_filehandles indirect
            multidimensional say smartmatch state switch
            unicode_strings
  :5.14     apostrophe_as_package_separator
            bareword_filehandles indirect
            multidimensional say smartmatch state switch
            unicode_strings
  :5.16     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional say smartmatch
            state switch unicode_eval unicode_strings
  :5.18     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional say smartmatch
            state switch unicode_eval unicode_strings
  :5.20     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional say smartmatch
            state switch unicode_eval unicode_strings
  :5.22     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional say smartmatch
            state switch unicode_eval unicode_strings
  :5.24     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional postderef_qq
            say smartmatch state switch unicode_eval
            unicode_strings
  :5.26     apostrophe_as_package_separator
            bareword_filehandles current_sub evalbytes
            fc indirect multidimensional postderef_qq
            say smartmatch state switch unicode_eval
            unicode_strings
  :5.28     apostrophe_as_package_separator
            bareword_filehandles bitwise current_sub
            evalbytes fc indirect multidimensional
            postderef_qq say smartmatch state switch
            unicode_eval unicode_strings
  :5.30     apostrophe_as_package_separator
            bareword_filehandles bitwise current_sub
            evalbytes fc indirect multidimensional
            postderef_qq say smartmatch state switch
            unicode_eval unicode_strings
  :5.32     apostrophe_as_package_separator
            bareword_filehandles bitwise current_sub
            evalbytes fc indirect multidimensional
            postderef_qq say smartmatch state switch
            unicode_eval unicode_strings
  :5.34     apostrophe_as_package_separator
            bareword_filehandles bitwise current_sub
            evalbytes fc indirect multidimensional
            postderef_qq say smartmatch state switch
            unicode_eval unicode_strings
  :5.36     apostrophe_as_package_separator
            bareword_filehandles bitwise current_sub
            evalbytes fc isa postderef_qq say signatures
            smartmatch state unicode_eval
            unicode_strings
  :5.38     apostrophe_as_package_separator bitwise
            current_sub evalbytes fc isa module_true
            postderef_qq say signatures smartmatch state
            unicode_eval unicode_strings
  :5.40     apostrophe_as_package_separator bitwise
            current_sub evalbytes fc isa module_true
            postderef_qq say signatures smartmatch state
            try unicode_eval unicode_strings
  :5.42     bitwise current_sub evalbytes fc isa
            module_true postderef_qq say signatures
            state try unicode_eval unicode_strings
</pre>
<p>The &quot;:default&quot; bundle represents the feature set that is enabled before any &quot;use feature&quot; or &quot;no feature&quot; declaration.</p>
<p>Specifying sub-versions such as the 0 in 5.14.0 in feature bundles has no effect. Feature bundles are guaranteed to be the same for all sub-versions.</p>

<pre>  use feature &quot;:5.14.0&quot;;    # same as &quot;:5.14&quot;
  use feature &quot;:5.14.1&quot;;    # same as &quot;:5.14&quot;
</pre>
<p>You can also do:</p>

<pre>  use feature &quot;:all&quot;;
</pre>
<p>or</p>

<pre>  no feature &quot;:all&quot;;
</pre>
<p>but the first may enable features in a later version of Perl that change the meaning of your code, and the second may disable mechanisms that are part of Perl's current behavior that have been turned into features, just as &quot;indirect&quot; and &quot;bareword_filehandles&quot; were.</p> <h2>IMPLICIT LOADING</h2>
<p>Instead of loading feature bundles by name, it is easier to let Perl do implicit loading of a feature bundle for you.</p>
<p>There are two ways to load the &quot;feature&quot; pragma implicitly:</p>
<ul> <li>By using the &quot;-E&quot; switch on the Perl command-line instead of &quot;-e&quot;. That will enable the feature bundle for that version of Perl in the main compilation unit (that is, the one-liner that follows &quot;-E&quot;).</li> <li>By explicitly requiring a minimum Perl version number for your program, with the &quot;use VERSION&quot; construct. That is,  <pre>    use v5.36.0;
    </pre> <p>will do an implicit</p>  <pre>    no feature ':all';
    use feature ':5.36';
    </pre> <p>and so on. Note how the trailing sub-version is automatically stripped from the version.</p> <p>But to avoid portability warnings (see &quot;use&quot; in perlfunc), you may prefer:</p>  <pre>    use 5.036;
    </pre> <p>with the same effect.</p> <p>If the required version is older than Perl 5.10, the &quot;:default&quot; feature bundle is automatically loaded instead.</p> <p>Unlike &quot;use feature &quot;:5.12&quot;&quot;, saying &quot;use v5.12&quot; (or any higher version) also does the equivalent of &quot;use strict&quot;; see &quot;use&quot; in perlfunc for details.</p> </li>
</ul> <h2>CHECKING FEATURES</h2>
<p>&quot;feature&quot; provides some simple APIs to check which features are enabled.</p>
<p>These functions cannot be imported and must be called by their fully qualified names. If you don't otherwise need to set a feature you will need to ensure &quot;feature&quot; is loaded with:</p>

<pre>  use feature ();
</pre>
<dl> 
<dt>feature_enabled($feature)</dt> 
 
<dt>feature_enabled($feature, $depth)</dt> 
<dd> <pre>  package MyStandardEnforcer;
  use feature ();
  use Carp &quot;croak&quot;;
  sub import {
    croak &quot;disable indirect!&quot; if feature::feature_enabled(&quot;indirect&quot;);
  }
    </pre> <p>Test whether a named feature is enabled at a given level in the call stack, returning a true value if it is. $depth defaults to 1, which checks the scope that called the scope calling <b>feature::feature_enabled()</b>.</p> <p>croaks for an unknown feature name.</p> </dd> 
<dt><b>features_enabled()</b></dt> 
 
<dt>features_enabled($depth)</dt> 
<dd> <pre>  package ReportEnabledFeatures;
  use feature &quot;say&quot;;
  sub import {
    say STDERR join &quot; &quot;, feature::features_enabled();
  }
    </pre> <p>Returns a list of the features enabled at a given level in the call stack. $depth defaults to 1, which checks the scope that called the scope calling <b>feature::features_enabled()</b>.</p> </dd> 
<dt><b>feature_bundle()</b></dt> 
 
<dt>feature_bundle($depth)</dt> 
<dd>Returns the feature bundle, if any, selected at a given level in the call stack. $depth defaults to 1, which checks the scope that called the scope calling <b>feature::feature_bundle()</b>. <p>Returns an undefined value if no feature bundle is selected in the scope.</p> <p>The bundle name returned will be for the earliest bundle matching the selected bundle, so:</p>  <pre>  use feature ();
  use v5.12;
  BEGIN { print feature::feature_bundle(0); }
    </pre> <p>will print 5.11.</p> <p>This returns internal state, at this point &quot;use v5.12;&quot; sets the feature bundle, but &quot; use feature &quot;:5.12&quot;; &quot; does not set the feature bundle. This may change in a future release of perl.</p> </dd>
</dl>
