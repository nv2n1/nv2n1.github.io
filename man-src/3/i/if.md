---
title: "if(3)"
name: "if"
section: "3"
letter: "i"
url: "/docs/linux/man/3-if/"
description: "if – \"use\" a Perl module if a condition holds"
---

<p>if – &quot;use&quot; a Perl module if a condition holds</p> <h2>SYNOPSIS</h2>
<pre><code>    use if CONDITION, "MODULE", ARGUMENTS;
    no  if CONDITION, "MODULE", ARGUMENTS;</code></pre><h2>DESCRIPTION</h2> <h3>&quot;use if&quot;</h3>
<p>The &quot;if&quot; module is used to conditionally load another module. The construct:</p>

<pre>    use if CONDITION, &quot;MODULE&quot;, ARGUMENTS;
</pre>
<p>... will load &quot;MODULE&quot; only if &quot;CONDITION&quot; evaluates to true; it has no effect if &quot;CONDITION&quot; evaluates to false. (The module name, assuming it contains at least one &quot;::&quot;, must be quoted when 'use strict &quot;subs&quot;;' is in effect.) If the CONDITION does evaluate to true, then the above line has the same effect as:</p>

<pre>    use MODULE ARGUMENTS;
</pre>
<p>For example, the <i>Unicode::UCD</i> module's <i>charinfo</i> function will use two functions from <i>Unicode::Normalize</i> only if a certain condition is met:</p>

<pre>    use if defined &amp;DynaLoader::boot_DynaLoader,
        &quot;Unicode::Normalize&quot; =&gt; qw(getCombinClass NFD);
</pre>
<p>Suppose you wanted &quot;ARGUMENTS&quot; to be an empty list, <i>i.e.</i>, to have the effect of:</p>

<pre>    use MODULE ();
</pre>
<p>You can't do this with the &quot;if&quot; pragma; however, you can achieve exactly this effect, at compile time, with:</p>

<pre>    BEGIN { require MODULE if CONDITION }
</pre> <h3>&quot;no if&quot;</h3>
<p>The &quot;no if&quot; construct is mainly used to deactivate categories of warnings when those categories would produce superfluous output under specified versions of <i>perl</i>.</p>
<p>For example, the &quot;redundant&quot; category of warnings was introduced in Perl-5.22. This warning flags certain instances of superfluous arguments to &quot;printf&quot; and &quot;sprintf&quot;. But if your code was running warnings-free on earlier versions of <i>perl</i> and you don't care about &quot;redundant&quot; warnings in more recent versions, you can call:</p>

<pre>    use warnings;
    no if $] &gt;= 5.022, q|warnings|, qw(redundant);
    my $test    = { fmt  =&gt; &quot;%s&quot;, args =&gt; [ qw( x y ) ] };
    my $result  = sprintf $test-&gt;{fmt}, @{$test-&gt;{args}};
</pre>
<p>The &quot;no if&quot; construct assumes that a module or pragma has correctly implemented an unimport() method -- but most modules and pragmata have not. That explains why the &quot;no if&quot; construct is of limited applicability.</p> <h2>BUGS</h2>
<p>The current implementation does not allow specification of the required version of the module.</p> <h2>SEE ALSO</h2>
<p>Module::Requires can be used to conditionally load one or more modules, with constraints based on the version of the module. Unlike &quot;if&quot; though, Module::Requires is not a core module.</p>
<p>Module::Load::Conditional provides a number of functions you can use to query what modules are available, and then load one or more of them at runtime.</p>
<p>The provide module from CPAN can be used to select one of several possible modules to load based on the version of Perl that is running.</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevich &lt;mailto:ilyaz@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2002 by Ilya Zakharevich.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
