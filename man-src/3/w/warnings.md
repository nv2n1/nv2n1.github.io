---
title: "warnings(3)"
name: "warnings"
section: "3"
letter: "w"
url: "/docs/linux/man/3-warnings/"
description: "warnings – Perl pragma to control optional warnings"
---

<p>warnings – Perl pragma to control optional warnings</p> <h2>SYNOPSIS</h2>
<pre><code>    use warnings;
    no warnings;
    # Standard warnings are enabled by use v5.35 or above
    use v5.35;
    use warnings "all";
    no warnings "uninitialized";
    # or equivalent to those last two ...
    use warnings qw(all -uninitialized);
    use warnings::register;
    if (warnings::enabled()) {
        warnings::warn("some warning");
    }
    if (warnings::enabled("void")) {
        warnings::warn("void", "some warning");
    }
    if (warnings::enabled($object)) {
        warnings::warn($object, "some warning");
    }
    warnings::warnif("some warning");
    warnings::warnif("void", "some warning");
    warnings::warnif($object, "some warning");</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;warnings&quot; pragma gives control over which warnings are enabled in which parts of a Perl program. It's a more flexible alternative for both the command line flag <b>-w</b> and the equivalent Perl variable, $^W.</p>
<p>This pragma works just like the &quot;strict&quot; pragma. This means that the scope of the warning pragma is limited to the enclosing block. It also means that the pragma setting will not leak across files (via &quot;use&quot;, &quot;require&quot; or &quot;do&quot;). This allows authors to independently define the degree of warning checks that will be applied to their module.</p>
<p>By default, optional warnings are disabled, so any legacy code that doesn't attempt to control the warnings will work unchanged.</p>
<p>All warnings are enabled in a block by either of these:</p>

<pre>    use warnings;
    use warnings 'all';
</pre>
<p>Similarly all warnings are disabled in a block by either of these:</p>

<pre>    no warnings;
    no warnings 'all';
</pre>
<p>For example, consider the code below:</p>

<pre>    use warnings;
    my @x;
    {
        no warnings;
        my $y = @x[0];
    }
    my $z = @x[0];
</pre>
<p>The code in the enclosing block has warnings enabled, but the inner block has them disabled. In this case that means the assignment to the scalar $z will trip the &quot;Scalar value @x[0] better written as $x[0]&quot; warning, but the assignment to the scalar $y will not.</p>
<p>All warnings are enabled automatically within the scope of a &quot;use v5.35&quot; (or higher) declaration.</p> <h3>Default Warnings and Optional Warnings</h3>
<p>Before the introduction of lexical warnings, Perl had two classes of warnings: mandatory and optional.</p>
<p>As its name suggests, if your code tripped a mandatory warning, you would get a warning whether you wanted it or not. For example, the code below would always produce an &quot;isn't numeric&quot; warning about the &quot;2:&quot;.</p>

<pre>    my $x = &quot;2:&quot; + 3;
</pre>
<p>With the introduction of lexical warnings, mandatory warnings now become <i>default</i> warnings. The difference is that although the previously mandatory warnings are still enabled by default, they can then be subsequently enabled or disabled with the lexical warning pragma. For example, in the code below, an &quot;isn't numeric&quot; warning will only be reported for the $x variable.</p>

<pre>    my $x = &quot;2:&quot; + 3;
    no warnings;
    my $y = &quot;2:&quot; + 3;
</pre>
<p>Note that neither the <b>-w</b> flag or the $^W can be used to disable/enable default warnings. They are still mandatory in this case.</p> <h3>&quot;Negative warnings&quot;</h3>
<p>As a convenience, you can (as of Perl 5.34) pass arguments to the import() method both positively and negatively. Negative warnings are those with a &quot;-&quot; sign prepended to their names; positive warnings are anything else. This lets you turn on some warnings and turn off others in one command. So, assuming that you've already turned on a bunch of warnings but want to tweak them a bit in some block, you can do this:</p>

<pre>    {
        use warnings qw(uninitialized -redefine);
        ...
    }
</pre>
<p>which is equivalent to:</p>

<pre>    {
        use warnings qw(uninitialized);
        no warnings qw(redefine);
        ...
    }
</pre>
<p>The argument list is processed in the order you specify. So, for example, if you don't want to be warned about use of experimental features, except for &quot;somefeature&quot; that you really dislike, you can say this:</p>

<pre>    use warnings qw(all -experimental experimental::somefeature);
</pre>
<p>which is equivalent to:</p>

<pre>    use warnings 'all';
    no warnings  'experimental';
    use warnings 'experimental::somefeature';
</pre>
<p>As experimental features become regular features of Perl, the corresponding warnings are not printed anymore. They also stop being listed in the &quot;Category Hierarchy&quot; below.</p>
<p>It is still possible to request turning on or off these warnings, but doing so has no effect.</p> <h3>What's wrong with <b>-w</b> and $^W</h3>
<p>Although very useful, the big problem with using <b>-w</b> on the command line to enable warnings is that it is all or nothing. Take the typical scenario when you are writing a Perl program. Parts of the code you will write yourself, but it's very likely that you will make use of pre-written Perl modules. If you use the <b>-w</b> flag in this case, you end up enabling warnings in pieces of code that you haven't written.</p>
<p>Similarly, using $^W to either disable or enable blocks of code is fundamentally flawed. For a start, say you want to disable warnings in a block of code. You might expect this to be enough to do the trick:</p>

<pre>     {
         local ($^W) = 0;
         my $x =+ 2;
         my $y; chop $y;
     }
</pre>
<p>When this code is run with the <b>-w</b> flag, a warning will be produced for the $x line: &quot;Reversed += operator&quot;.</p>
<p>The problem is that Perl has both compile-time and run-time warnings. To disable compile-time warnings you need to rewrite the code like this:</p>

<pre>     {
         BEGIN { $^W = 0 }
         my $x =+ 2;
         my $y; chop $y;
     }
</pre>
<p>And note that unlike the first example, this will permanently set $^W since it cannot both run during compile-time and be localized to a run-time block.</p>
<p>The other big problem with $^W is the way you can inadvertently change the warning setting in unexpected places in your code. For example, when the code below is run (without the <b>-w</b> flag), the second call to &quot;doit&quot; will trip a &quot;Use of uninitialized value&quot; warning, whereas the first will not.</p>

<pre>    sub doit
    {
        my $y; chop $y;
    }
    doit();
    {
        local ($^W) = 1;
        doit()
    }
</pre>
<p>This is a side-effect of $^W being dynamically scoped.</p>
<p>Lexical warnings get around these limitations by allowing finer control over where warnings can or can't be tripped.</p> <h3>Controlling Warnings from the Command Line</h3>
<p>There are three Command Line flags that can be used to control when warnings are (or aren't) produced:</p>
<dl> 
<dt><b>-w</b></dt> 
<dd>This is the existing flag. If the lexical warnings pragma is <b>not</b> used in any of your code, or any of the modules that you use, this flag will enable warnings everywhere. See &quot;Backward Compatibility&quot; for details of how this flag interacts with lexical warnings.</dd> 
<dt><b>-W</b></dt> 
<dd>If the <b>-W</b> flag is used on the command line, it will enable all warnings throughout the program regardless of whether warnings were disabled locally using &quot;no warnings&quot; or &quot;$^W =0&quot;. This includes all files that get included via &quot;use&quot;, &quot;require&quot; or &quot;do&quot;. Think of it as the Perl equivalent of the &quot;lint&quot; command.</dd> 
<dt><b>-X</b></dt> 
<dd>Does the exact opposite to the <b>-W</b> flag, i.e. it disables all warnings.</dd>
</dl> <h3>Backward Compatibility</h3>
<p>If you are used to working with a version of Perl prior to the introduction of lexically scoped warnings, or have code that uses both lexical warnings and $^W, this section will describe how they interact.</p>
<p>How Lexical Warnings interact with <b>-w</b>/$^W:</p>
<dl> 
<dt>1.</dt> 
<dd>If none of the three command line flags (<b>-w</b>, <b>-W</b> or <b>-X</b>) that control warnings is used and neither $^W nor the &quot;warnings&quot; pragma are used, then default warnings will be enabled and optional warnings disabled. This means that legacy code that doesn't attempt to control the warnings will work unchanged.</dd> 
<dt>2.</dt> 
<dd>The <b>-w</b> flag just sets the global $^W variable as in 5.005. This means that any legacy code that currently relies on manipulating $^W to control warning behavior will still work as is.</dd> 
<dt>3.</dt> 
<dd>Apart from now being a boolean, the $^W variable operates in exactly the same horrible uncontrolled global way, except that it cannot disable/enable default warnings.</dd> 
<dt>4.</dt> 
<dd>If a piece of code is under the control of the &quot;warnings&quot; pragma, both the $^W variable and the <b>-w</b> flag will be ignored for the scope of the lexical warning.</dd> 
<dt>5.</dt> 
<dd>The only way to override a lexical warnings setting is with the <b>-W</b> or <b>-X</b> command line flags.</dd>
</dl>
<p>The combined effect of 3 &amp; 4 is that it will allow code which uses the &quot;warnings&quot; pragma to control the warning behavior of $^W-type code (using a &quot;local $^W=0&quot;) if it really wants to, but not vice-versa.</p> <h3>Category Hierarchy</h3>
<p>A hierarchy of &quot;categories&quot; have been defined to allow groups of warnings to be enabled/disabled in isolation.</p>
<p>The current hierarchy is:</p>

<pre>    all -+
         |
         +- closure
         |
         +- deprecated ----+
         |                 |
         |                 +- deprecated::delimiter_will_be_paired
         |                 |
         |                 +- deprecated::dot_in_inc
         |                 |
         |                 +- deprecated::goto_construct
         |                 |
         |                 +- deprecated::missing_import_called_with_args
         |                 |
         |                 +- deprecated::subsequent_use_version
         |                 |
         |                 +- deprecated::unicode_property_name
         |                 |
         |                 +- deprecated::version_downgrade
         |
         +- exiting
         |
         +- experimental --+
         |                 |
         |                 +- experimental::args_array_with_signatures
         |                 |
         |                 +- experimental::builtin
         |                 |
         |                 +- experimental::class
         |                 |
         |                 +- experimental::declared_refs
         |                 |
         |                 +- experimental::defer
         |                 |
         |                 +- experimental::extra_paired_delimiters
         |                 |
         |                 +- experimental::keyword_all
         |                 |
         |                 +- experimental::keyword_any
         |                 |
         |                 +- experimental::private_use
         |                 |
         |                 +- experimental::re_strict
         |                 |
         |                 +- experimental::refaliasing
         |                 |
         |                 +- experimental::regex_sets
         |                 |
         |                 +- experimental::try
         |                 |
         |                 +- experimental::uniprop_wildcards
         |                 |
         |                 +- experimental::vlb
         |
         +- glob
         |
         +- imprecision
         |
         +- io ------------+
         |                 |
         |                 +- closed
         |                 |
         |                 +- exec
         |                 |
         |                 +- layer
         |                 |
         |                 +- newline
         |                 |
         |                 +- pipe
         |                 |
         |                 +- syscalls
         |                 |
         |                 +- unopened
         |
         +- locale
         |
         +- misc
         |
         +- missing
         |
         +- numeric
         |
         +- once
         |
         +- overflow
         |
         +- pack
         |
         +- portable
         |
         +- recursion
         |
         +- redefine
         |
         +- redundant
         |
         +- regexp
         |
         +- scalar
         |
         +- severe --------+
         |                 |
         |                 +- debugging
         |                 |
         |                 +- inplace
         |                 |
         |                 +- internal
         |                 |
         |                 +- malloc
         |
         +- shadow
         |
         +- signal
         |
         +- substr
         |
         +- syntax --------+
         |                 |
         |                 +- ambiguous
         |                 |
         |                 +- bareword
         |                 |
         |                 +- digit
         |                 |
         |                 +- illegalproto
         |                 |
         |                 +- parenthesis
         |                 |
         |                 +- precedence
         |                 |
         |                 +- printf
         |                 |
         |                 +- prototype
         |                 |
         |                 +- qw
         |                 |
         |                 +- reserved
         |                 |
         |                 +- semicolon
         |
         +- taint
         |
         +- threads
         |
         +- uninitialized
         |
         +- unpack
         |
         +- untie
         |
         +- utf8 ----------+
         |                 |
         |                 +- non_unicode
         |                 |
         |                 +- nonchar
         |                 |
         |                 +- surrogate
         |
         +- void
</pre>
<p>Just like the &quot;strict&quot; pragma any of these categories can be combined</p>

<pre>    use warnings qw(void redefine);
    no warnings qw(io syntax untie);
</pre>
<p>Also like the &quot;strict&quot; pragma, if there is more than one instance of the &quot;warnings&quot; pragma in a given scope the cumulative effect is additive.</p>

<pre>    use warnings qw(void); # only &quot;void&quot; warnings enabled
    ...
    use warnings qw(io);   # only &quot;void&quot; &amp; &quot;io&quot; warnings enabled
    ...
    no warnings qw(void);  # only &quot;io&quot; warnings enabled
</pre>
<p>To determine which category a specific warning has been assigned to see perldiag.</p>
<p>Note: Before Perl 5.8.0, the lexical warnings category &quot;deprecated&quot; was a sub-category of the &quot;syntax&quot; category. It is now a top-level category in its own right.</p>
<p>Note: Before 5.21.0, the &quot;missing&quot; lexical warnings category was internally defined to be the same as the &quot;uninitialized&quot; category. It is now a top-level category in its own right.</p> <h3>Fatal Warnings</h3>
<p>The presence of the word &quot;FATAL&quot; in the category list will escalate warnings in those categories into fatal errors in that lexical scope.</p>
<p><b>NOTE:</b> FATAL warnings should be used with care, particularly &quot;FATAL =&gt; 'all'&quot;.</p>
<p>Libraries using warnings::warn for custom warning categories generally don't expect warnings::warn to be fatal and can wind up in an unexpected state as a result. For XS modules issuing categorized warnings, such unanticipated exceptions could also expose memory leak bugs.</p>
<p>Moreover, the Perl interpreter itself has had serious bugs involving fatalized warnings. For a summary of resolved and unresolved problems as of January 2015, please see this perl5-porters post &lt;http://www.nntp.perl.org/group/perl.perl5.porters/2015/01/msg225235.html&gt;.</p>
<p>While some developers find fatalizing some warnings to be a useful defensive programming technique, using &quot;FATAL =&gt; 'all'&quot; to fatalize all possible warning categories -- including custom ones -- is particularly risky. Therefore, the use of &quot;FATAL =&gt; 'all'&quot; is discouraged.</p>
<p>The strictures module on CPAN offers one example of a warnings subset that the module's authors believe is relatively safe to fatalize.</p>
<p><b>NOTE:</b> Users of FATAL warnings, especially those using &quot;FATAL =&gt; 'all'&quot;, should be fully aware that they are risking future portability of their programs by doing so. Perl makes absolutely no commitments to not introduce new warnings or warnings categories in the future; indeed, we explicitly reserve the right to do so. Code that may not warn now may warn in a future release of Perl if the Perl5 development team deems it in the best interests of the community to do so. Should code using FATAL warnings break due to the introduction of a new warning we will NOT consider it an incompatible change. Users of FATAL warnings should take special caution during upgrades to check to see if their code triggers any new warnings and should pay particular attention to the fine print of the documentation of the features they use to ensure they do not exploit features that are documented as risky, deprecated, or unspecified, or where the documentation says &quot;so don't do that&quot;, or anything with the same sense and spirit. Use of such features in combination with FATAL warnings is ENTIRELY AT THE USER'S RISK.</p>
<p>The following documentation describes how to use FATAL warnings but the perl5 porters strongly recommend that you understand the risks before doing so, especially for library code intended for use by others, as there is no way for downstream users to change the choice of fatal categories.</p>
<p>In the code below, the use of &quot;time&quot;, &quot;length&quot; and &quot;join&quot; can all produce a &quot;Useless use of xxx in void context&quot; warning.</p>

<pre>    use warnings;
    time;
    {
        use warnings FATAL =&gt; qw(void);
        length &quot;abc&quot;;
    }
    join &quot;&quot;, 1,2,3;
    print &quot;done\n&quot;;
</pre>
<p>When run it produces this output</p>

<pre>    Useless use of time in void context at fatal line 3.
    Useless use of length in void context at fatal line 7.
</pre>
<p>The scope where &quot;length&quot; is used has escalated the &quot;void&quot; warnings category into a fatal error, so the program terminates immediately when it encounters the warning.</p>
<p>To explicitly turn off a &quot;FATAL&quot; warning you just disable the warning it is associated with. So, for example, to disable the &quot;void&quot; warning in the example above, either of these will do the trick:</p>

<pre>    no warnings qw(void);
    no warnings FATAL =&gt; qw(void);
</pre>
<p>If you want to downgrade a warning that has been escalated into a fatal error back to a normal warning, you can use the &quot;NONFATAL&quot; keyword. For example, the code below will promote all warnings into fatal errors, except for those in the &quot;syntax&quot; category.</p>

<pre>    use warnings FATAL =&gt; 'all', NONFATAL =&gt; 'syntax';
</pre>
<p>As of Perl 5.20, instead of &quot;use warnings FATAL =&gt; 'all';&quot; you can use:</p>

<pre>   use v5.20;       # Perl 5.20 or greater is required for the following
   use warnings 'FATAL';  # short form of &quot;use warnings FATAL =&gt; 'all';&quot;
</pre>
<p>However, you should still heed the guidance earlier in this section against using &quot;use warnings FATAL =&gt; 'all';&quot;.</p>
<p>If you want your program to be compatible with versions of Perl before 5.20, you must use &quot;use warnings FATAL =&gt; 'all';&quot; instead. (In previous versions of Perl, the behavior of the statements &quot;use warnings 'FATAL';&quot;, &quot;use warnings 'NONFATAL';&quot; and &quot;no warnings 'FATAL';&quot; was unspecified; they did not behave as if they included the &quot;=&gt; 'all'&quot; portion. As of 5.20, they do.)</p> <h3>Reporting Warnings from a Module</h3>
<p>The &quot;warnings&quot; pragma provides a number of functions that are useful for module authors. These are used when you want to report a module-specific warning to a calling module that has enabled warnings via the &quot;warnings&quot; pragma.</p>
<p>Consider the module &quot;MyMod::Abc&quot; below.</p>

<pre>    package MyMod::Abc;
    use warnings::register;
    sub open {
        my $path = shift;
        if ($path !~ m#^/#) {
            warnings::warn(&quot;changing relative path to /var/abc&quot;)
                if warnings::enabled();
            $path = &quot;/var/abc/$path&quot;;
        }
    }
    1;
</pre>
<p>The call to &quot;warnings::register&quot; will create a new warnings category called &quot;MyMod::Abc&quot;, i.e. the new category name matches the current package name. The &quot;open&quot; function in the module will display a warning message if it gets given a relative path as a parameter. This warning will only be displayed if the code that uses &quot;MyMod::Abc&quot; has actually enabled them with the &quot;warnings&quot; pragma as below - note that a plain &quot;use warnings&quot; enables even warnings that have not yet been registered.</p>

<pre>    use warnings;
    use MyMod::Abc;
    ...
    abc::open(&quot;../fred.txt&quot;);
</pre>
<p>The specific warning can be enabled or disabled, but only after the module has been imported:</p>

<pre>    # no warnings 'MyMod::Abc';     # error, unknown category before
                                    # the module is loaded
    use MyMod::Abc;
    no warnings 'MyMod::Abc';       # ok after the module is loaded
    ...
    abc::open(&quot;../fred.txt&quot;);
</pre>
<p>It is also possible to test whether the pre-defined warnings categories are set in the calling module with the &quot;warnings::enabled&quot; function. Consider this snippet of code:</p>

<pre>    package MyMod::Abc;
    sub open2 {
        if (warnings::enabled(&quot;deprecated&quot;)) {
            warnings::warn(&quot;deprecated&quot;,
                           &quot;open2 is deprecated, use open instead&quot;);
        }
        open(@_);
    }
    sub open
    ...
    1;
</pre>
<p>The function &quot;open2&quot; has been deprecated, so code has been included to display a warning message whenever the calling module has (at least) the &quot;deprecated&quot; warnings category enabled. Something like this, say.</p>

<pre>    use warnings 'deprecated';
    use MyMod::Abc;
    ...
    MyMod::Abc::open2($filename);
</pre>
<p>Either the &quot;warnings::warn&quot; or &quot;warnings::warnif&quot; function should be used to actually display the warnings message. This is because they can make use of the feature that allows warnings to be escalated into fatal errors. So in this case</p>

<pre>    use MyMod::Abc;
    use warnings FATAL =&gt; 'MyMod::Abc';
    ...
    MyMod::Abc::open('../fred.txt');
</pre>
<p>the &quot;warnings::warnif&quot; function will detect this and die after displaying the warning message.</p>
<p>The three warnings functions, &quot;warnings::warn&quot;, &quot;warnings::warnif&quot; and &quot;warnings::enabled&quot; can optionally take an object reference in place of a category name. In this case the functions will use the class name of the object as the warnings category.</p>
<p>Consider this example:</p>

<pre>    package Original;
    no warnings;
    use warnings::register;
    sub new
    {
        my $class = shift;
        bless [], $class;
    }
    sub check
    {
        my $self = shift;
        my $value = shift;
        if ($value % 2 &amp;&amp; warnings::enabled($self))
          { warnings::warn($self, &quot;Odd numbers are unsafe&quot;) }
    }
    sub doit
    {
        my $self = shift;
        my $value = shift;
        $self-&gt;check($value);
        # ...
    }
    1;
    package Derived;
    use warnings::register;
    use Original;
    our @ISA = qw( Original );
    sub new
    {
        my $class = shift;
        bless [], $class;
    }
    1;
</pre>
<p>The code below makes use of both modules, but it only enables warnings from &quot;Derived&quot;.</p>

<pre>    use Original;
    use Derived;
    use warnings 'Derived';
    my $x = Original-&gt;new();
    $x-&gt;doit(1);
    my $y = Derived-&gt;new();
    $x-&gt;doit(1);
</pre>
<p>When this code is run only the &quot;Derived&quot; object, $y, will generate a warning.</p>

<pre>    Odd numbers are unsafe at main.pl line 7
</pre>
<p>Notice also that the warning is reported at the line where the object is first used.</p>
<p>When registering new categories of warning, you can supply more names to warnings::register like this:</p>

<pre>    package MyModule;
    use warnings::register qw(format precision);
    ...
    warnings::warnif('MyModule::format', '...');
</pre> <h2>FUNCTIONS</h2>
<p>Note: The functions with names ending in &quot;_at_level&quot; were added in Perl 5.28.</p>
<dl> 
<dt>use warnings::register</dt> 
<dd>Creates a new warnings category with the same name as the package where the call to the pragma is used.</dd> 
<dt><b>warnings::enabled()</b></dt> 
<dd>Use the warnings category with the same name as the current package. <p>Return TRUE if that warnings category is enabled in the calling module. Otherwise returns FALSE.</p> </dd> 
<dt>warnings::enabled($category)</dt> 
<dd>Return TRUE if the warnings category, $category, is enabled in the calling module. Otherwise returns FALSE.</dd> 
<dt>warnings::enabled($object)</dt> 
<dd>Use the name of the class for the object reference, $object, as the warnings category. <p>Return TRUE if that warnings category is enabled in the first scope where the object is used. Otherwise returns FALSE.</p> </dd> 
<dt>warnings::enabled_at_level($category, $level)</dt> 
<dd>Like &quot;warnings::enabled&quot;, but $level specifies the exact call frame, 0 being the immediate caller.</dd> 
<dt><b>warnings::fatal_enabled()</b></dt> 
<dd>Return TRUE if the warnings category with the same name as the current package has been set to FATAL in the calling module. Otherwise returns FALSE.</dd> 
<dt>warnings::fatal_enabled($category)</dt> 
<dd>Return TRUE if the warnings category $category has been set to FATAL in the calling module. Otherwise returns FALSE.</dd> 
<dt>warnings::fatal_enabled($object)</dt> 
<dd>Use the name of the class for the object reference, $object, as the warnings category. <p>Return TRUE if that warnings category has been set to FATAL in the first scope where the object is used. Otherwise returns FALSE.</p> </dd> 
<dt>warnings::fatal_enabled_at_level($category, $level)</dt> 
<dd>Like &quot;warnings::fatal_enabled&quot;, but $level specifies the exact call frame, 0 being the immediate caller.</dd> 
<dt>warnings::warn($message)</dt> 
<dd>Print $message to STDERR. <p>Use the warnings category with the same name as the current package.</p> <p>If that warnings category has been set to &quot;FATAL&quot; in the calling module then die. Otherwise return.</p> </dd> 
<dt>warnings::warn($category, $message)</dt> 
<dd>Print $message to STDERR. <p>If the warnings category, $category, has been set to &quot;FATAL&quot; in the calling module then die. Otherwise return.</p> </dd> 
<dt>warnings::warn($object, $message)</dt> 
<dd>Print $message to STDERR. <p>Use the name of the class for the object reference, $object, as the warnings category.</p> <p>If that warnings category has been set to &quot;FATAL&quot; in the scope where $object is first used then die. Otherwise return.</p> </dd> 
<dt>warnings::warn_at_level($category, $level, $message)</dt> 
<dd>Like &quot;warnings::warn&quot;, but $level specifies the exact call frame, 0 being the immediate caller.</dd> 
<dt>warnings::warnif($message)</dt> 
<dd>Equivalent to:  <pre>    if (warnings::enabled())
      { warnings::warn($message) }
    </pre> </dd> 
<dt>warnings::warnif($category, $message)</dt> 
<dd>Equivalent to:  <pre>    if (warnings::enabled($category))
      { warnings::warn($category, $message) }
    </pre> </dd> 
<dt>warnings::warnif($object, $message)</dt> 
<dd>Equivalent to:  <pre>    if (warnings::enabled($object))
      { warnings::warn($object, $message) }
    </pre> </dd> 
<dt>warnings::warnif_at_level($category, $level, $message)</dt> 
<dd>Like &quot;warnings::warnif&quot;, but $level specifies the exact call frame, 0 being the immediate caller.</dd> 
<dt>warnings::register_categories(@names)</dt> 
<dd>This registers warning categories for the given names and is primarily for use by the warnings::register pragma.</dd>
</dl>
<p>See also &quot;Pragmatic Modules&quot; in perlmodlib and perldiag.</p>
