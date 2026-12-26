---

title: "perlexperiment(1)"
name: "perlexperiment"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlexperiment/"
description: "perlexperiment – A listing of experimental features in Perl"
---

<p>perlexperiment – A listing of experimental features in Perl</p> <h2>DESCRIPTION</h2>
<p>This document lists the current and past experimental features in the perl core. Although all of these are documented with their appropriate topics, this succinct listing gives you an overview and basic facts about their status.</p>
<p>So far we've merely tried to find and list the experimental features and infer their inception, versions, etc. There's a lot of speculation here.</p> <h3>Current experiments</h3>
<dl> 
<dt>Pluggable keywords</dt> 
<dd>Introduced in Perl 5.11.2 <p>See &quot;PL_keyword_plugin&quot; in perlapi for the mechanism.</p> <p>The ticket for this experiment is [perl #13199] &lt;https://github.com/Perl/perl5/issues/13199&gt;.</p> </dd> 
<dt>Aliasing via reference</dt> 
<dd>Introduced in Perl 5.22.0 <p>Using this feature triggers warnings in the category &quot;experimental::refaliasing&quot;.</p> <p>The ticket for this experiment is [perl #14150] &lt;https://github.com/Perl/perl5/issues/14150&gt;.</p> <p>See also: &quot;Assigning to References&quot; in perlref</p> </dd> 
<dt>use re 'strict';</dt> 
<dd>Introduced in Perl 5.22.0 <p>Using this feature triggers warnings in the category &quot;experimental::re_strict&quot;.</p> <p>The ticket for this experiment is [perl #18755] &lt;https://github.com/Perl/perl5/issues/18755&gt;</p> <p>See &quot;'strict' mode&quot; in re</p> </dd> 
<dt>Declaring a reference to a variable</dt> 
<dd>Introduced in Perl 5.26.0 <p>Using this feature triggers warnings in the category &quot;experimental::declared_refs&quot;.</p> <p>The ticket for this experiment is [perl #15458] &lt;https://github.com/Perl/perl5/issues/15458&gt;.</p> <p>See also: &quot;Declaring a Reference to a Variable&quot; in perlref</p> </dd> 
<dt>There is an &quot;installhtml&quot; target in the Makefile.</dt> 
<dd>The ticket for this experiment is [perl #12726] &lt;https://github.com/Perl/perl5/issues/12726&gt;.</dd> 
<dt>(Limited) Variable-length look-behind</dt> 
<dd>Introduced in Perl 5.30.0. <p>Variability of up to 255 characters is handled.</p> <p>Using this feature triggers warnings in the category &quot;experimental::vlb&quot;.</p> <p>The ticket for this experiment is [perl #18756] &lt;https://github.com/Perl/perl5/issues/18756&gt;.</p> <p>See also: &quot;(*positive_lookbehind:<i>pattern</i>)&quot; in perlre and &quot;(*negative_lookbehind:<i>pattern</i>)&quot; in perlre</p> </dd> 
<dt>Unicode private use character hooks</dt> 
<dd>Introduced in Perl 5.30.0. <p>This feature is part of an interface intended for internal and experimental use by the perl5 developers. You are unlikely to encounter it in the wild.</p> <p>Using this feature triggers warnings in the category &quot;experimental::private_use&quot;.</p> <p>The ticket for this experiment is [perl #18758] &lt;https://github.com/Perl/perl5/issues/18758&gt;.</p> </dd> 
<dt>Unicode property wildcards</dt> 
<dd>Introduced in Perl 5.30.0. <p>This feature allows regular expression matching against Unicode character properties to be expressed more concisely.</p> <p>Using this feature triggers warnings in the category &quot;experimental::uniprop_wildcards&quot;.</p> <p>The ticket for this experiment is [perl #18759] &lt;https://github.com/Perl/perl5/issues/18759&gt;.</p> </dd> 
<dt>try/catch control structure</dt> 
<dd>Introduced in Perl 5.34.0. <p>Using the optional &quot;finally&quot; block part of this feature triggers warnings in the category &quot;experimental::try&quot;.</p> <p>The ticket for this experiment is [perl #18760] &lt;https://github.com/Perl/perl5/issues/18760&gt;</p> </dd> 
<dt>Use of @_ within subroutine signatures</dt> 
<dd>Introduced in Perl 5.36.0 as part of a reduction in the scope of experimental subroutine signatures. <p>Using the default arguments array (@_) within a subroutine that uses signatures will emit a warning in the category &quot;experimental::args_array_with_signatures&quot;. This includes @_ directly, elements of it such as $_[$index], or situations where the default arguments array is accessed implicitly such as &quot;shift&quot; or &quot;pop&quot; without arguments.</p> </dd> 
<dt>The builtin namespace</dt> 
<dd>Introduced in Perl 5.36.0. <p>Using certain functions of this feature triggers warnings in the category &quot;experimental::builtin&quot;.</p> <p>In Perl 5.36.0, a new namespace, &quot;builtin&quot;, was created for new core functions that will not be present in every namespace, but will be available for importing. The namespace itself was considered experimental until Perl 5.39.2. Some specific functions within it remain experimental.</p> <p>The ticket for this experiment is [perl #19764] &lt;https://github.com/Perl/perl5/issues/19764&gt;.</p> </dd> 
<dt>The defer block modifier</dt> 
<dd>Introduced in Perl 5.36.0 <p>Using this feature triggers warnings in the category &quot;experimental::defer&quot;.</p> <p>This feature adds a new kind of block, a &quot;defer&quot; block, which will not be executed until the containing block is being exited.</p> <p>The ticket for this experiment is [perl #17949] &lt;https://github.com/Perl/perl5/issues/17949&gt;.</p> </dd> 
<dt>Extra paired delimiters for quote-like operators</dt> 
<dd>Introduced in Perl 5.36.0 <p>Using this feature triggers warnings in the category &quot;experimental::extra_paired_delimiters&quot;.</p> <p>This feature allows for many non-ASCII pairs of mirroring delimiters, for example:</p>  <pre>    my @array = qw« tinker tailor soldier spy »;
    </pre> <p>The ticket for this experiment is [perl #19765] &lt;https://github.com/Perl/perl5/issues/19765&gt;.</p> </dd> 
<dt>&quot;any&quot; and &quot;all&quot; list processing operators</dt> 
<dd>Introduced in Perl 5.41.7. <p>Using these features triggers warnings in the categories &quot;experimental::any&quot; or &quot;experiment::all&quot;.</p> <p>This adds new list processing operators named &quot;any&quot; and &quot;all&quot;, each as their own named feature.</p> <p>The ticket for this experiment is [perl #22794] &lt;https://github.com/Perl/perl5/issues/22794&gt;.</p> </dd>
</dl> <h3>Accepted features</h3>
<p>These features were so wildly successful and played so well with others that we decided to remove their experimental status and admit them as full, stable features in the world of Perl, lavishing all the benefits and luxuries thereof. They are also awarded +5 Stability and +3 Charisma.</p>
<dl> 
<dt>64-bit support</dt> 
<dd>Introduced in Perl 5.005</dd> 
<dt>die accepts a reference</dt> 
<dd>Introduced in Perl 5.005</dd> 
<dt>DB module</dt> 
<dd>Introduced in Perl 5.6.0 <p>See also perldebug, perldebtut</p> </dd> 
<dt>Weak references</dt> 
<dd>Introduced in Perl 5.6.0</dd> 
<dt>Internal file glob</dt> 
<dd>Introduced in Perl 5.6.0</dd> 
<dt><b>fork()</b> emulation</dt> 
<dd>Introduced in Perl 5.6.1 <p>See also perlfork</p> </dd> 
<dt>-Dusemultiplicity -Duseithreads</dt> 
<dd>Introduced in Perl 5.6.0 <p>Accepted in Perl 5.8.0</p> </dd> 
<dt>Support for long doubles</dt> 
<dd>Introduced in Perl 5.6.0 <p>Accepted in Perl 5.8.1</p> </dd> 
<dt>The &quot;\N&quot; regex character class</dt> 
<dd>The &quot;\N&quot; character class, not to be confused with the named character sequence &quot;\N{NAME}&quot;, denotes any non-newline character in a regular expression. <p>Introduced in Perl 5.12</p> <p>Exact version of acceptance unclear, but no later than Perl 5.18.</p> </dd> 
<dt>&quot;(?{code})&quot; and &quot;(??{ code })&quot;</dt> 
<dd>Introduced in Perl 5.6.0 <p>Accepted in Perl 5.20.0</p> <p>See also perlre</p> </dd> 
<dt>Linux abstract Unix domain sockets</dt> 
<dd>Introduced in Perl 5.9.2 <p>Accepted before Perl 5.20.0. The Socket library is now primarily maintained on CPAN, rather than in the perl core.</p> <p>See also Socket</p> </dd> 
<dt>Lvalue subroutines</dt> 
<dd>Introduced in Perl 5.6.0 <p>Accepted in Perl 5.20.0</p> <p>See also perlsub</p> </dd> 
<dt>Backtracking control verbs</dt> 
<dd>&quot;(*ACCEPT)&quot; <p>Introduced in Perl 5.10</p> <p>Accepted in Perl 5.20.0</p> </dd> 
<dt>The &quot;:pop&quot; IO pseudolayer</dt> 
<dd>See also &quot;PERLIO&quot; in perlrun <p>Accepted in Perl 5.20.0</p> </dd> 
<dt>&quot;\s&quot; in regexp matches vertical tab</dt> 
<dd>Accepted in Perl 5.22.0</dd> 
<dt>Postfix dereference syntax</dt> 
<dd>Introduced in Perl 5.20.0 <p>Accepted in Perl 5.24.0</p> </dd> 
<dt>Lexical subroutines</dt> 
<dd>Introduced in Perl 5.18.0 <p>Accepted in Perl 5.26.0</p> </dd> 
<dt>String- and number-specific bitwise operators</dt> 
<dd>Introduced in Perl 5.22.0 <p>Accepted in Perl 5.28.0</p> </dd> 
<dt>Alphabetic assertions</dt> 
<dd>Introduced in Perl 5.28.0 <p>Accepted in Perl 5.32.0</p> </dd> 
<dt>Script runs</dt> 
<dd>Introduced in Perl 5.28.0 <p>Accepted in Perl 5.32.0</p> </dd> 
<dt>The infix &quot;isa&quot; operator</dt> 
<dd>Introduced in Perl 5.32.0 <p>Accepted in Perl 5.36.0</p> </dd> 
<dt>Subroutine signatures</dt> 
<dd>Introduced in Perl 5.20.0 <p>Accepted in Perl 5.36.0</p> </dd> 
<dt>Regular Expression Set Operations</dt> 
<dd>Introduced in Perl 5.18 <p>Accepted in Perl 5.36</p> <p>See : &quot;Extended Bracketed Character Classes&quot; in perlrecharclass</p> </dd> 
<dt>try/catch control structure</dt> 
<dd>Introduced in Perl 5.34.0. <p>Accepted in Perl 5.40 when not using the optional &quot;finally&quot; block.</p> </dd> 
<dt>The &quot;const&quot; attribute</dt> 
<dd>Introduced in Perl 5.22.0 <p>Accepted in Perl 5.40</p> <p>See also: &quot;Constant Functions&quot; in perlsub</p> </dd> 
<dt>for loop with multiple iteration variables</dt> 
<dd>Introduced in Perl 5.36.0. <p>Accepted in Perl 5.40.</p> <p>This feature enables a parenthesized list of iteration variables for &quot;for&quot; rather than a single variable.</p> </dd>
</dl> <h3>Removed features</h3>
<p>These features are no longer considered experimental and their functionality has disappeared. It's your own fault if you wrote production programs using these features after we explicitly told you not to (see perlpolicy).</p>
<dl> 
<dt>5.005-style threading</dt> 
<dd>Introduced in Perl 5.005 <p>Removed in Perl 5.10</p> </dd> 
<dt>perlcc</dt> 
<dd>Introduced in Perl 5.005 <p>Moved from Perl 5.9.0 to CPAN</p> </dd> 
<dt>The pseudo-hash data type</dt> 
<dd>Introduced in Perl 5.6.0 <p>Removed in Perl 5.9.0</p> </dd> 
<dt>GetOpt::Long Options can now take multiple values at once (experimental)</dt> 
<dd>&quot;Getopt::Long&quot; upgraded to version 2.35 <p>Removed in Perl 5.8.8</p> </dd> 
<dt>Assertions</dt> 
<dd>The &quot;-A&quot; command line switch <p>Introduced in Perl 5.9.0</p> <p>Removed in Perl 5.9.5</p> </dd> 
<dt>Test::Harness::Straps</dt> 
<dd>Moved from Perl 5.10.1 to CPAN</dd> 
<dt>&quot;legacy&quot;</dt> 
<dd>The experimental &quot;legacy&quot; pragma was swallowed by the &quot;feature&quot; pragma. <p>Introduced in Perl 5.11.2</p> <p>Removed in Perl 5.11.3</p> </dd> 
<dt>Lexical $_</dt> 
<dd>Using this feature triggered warnings in the category &quot;experimental::lexical_topic&quot;. <p>Introduced in Perl 5.10.0</p> <p>Removed in Perl 5.24.0</p> </dd> 
<dt>Array and hash container functions accept references</dt> 
<dd>Using this feature triggered warnings in the category &quot;experimental::autoderef&quot;. <p>Superseded by &quot;Postfix dereference syntax&quot;.</p> <p>Introduced in Perl 5.14.0</p> <p>Removed in Perl 5.24.0</p> </dd> 
<dt>&quot;our&quot; can have an experimental optional attribute &quot;unique&quot;</dt> 
<dd>Introduced in Perl 5.8.0 <p>Deprecated in Perl 5.10.0</p> <p>Removed in Perl 5.28.0</p> </dd> 
<dt>The &quot;:win32&quot; IO pseudolayer</dt> 
<dd>Introduced in Perl 5.8.0 (or before) <p>Removed in Perl 5.36.0</p> </dd>
</dl> <h3>Features abandoned in place</h3>
<p>These are experiments that are considered failures, but due to mass use have been left in place.</p>
<p>The switch and smartmatch features are likely to be the only ones which will ever fall into this category. They were introduced before we had a well-defined experimental feature process.</p>
<p>These are unlikely to be updated with behavioural changes.</p>
<dl> 
<dt>Smart match (&quot;~~&quot;)</dt> 
<dd>Introduced in Perl 5.10.0 <p>Modified in Perl 5.10.1, 5.12.0</p> <p>Deprecated in 5.38.0</p> <p>Scheduled for removal in 5.42.0, but this was reversed.</p> <p>Enabled by default, and in all feature bundles up to 5.40, disabled by default in feature bundle 5.42, but can be enabled with use feature &quot;smartmatch&quot;.</p> <p>The ticket for this experiment is [perl #13173] &lt;https://github.com/Perl/perl5/issues/13173&gt;.</p> </dd> 
<dt>Switch (given/when)</dt> 
<dd>Introduced in Perl 5.10.0 <p>Deprecated in 5.38.0</p> <p>Scheduled for removal in 5.42.0, but this was reversed.</p> <p>Enabled by feature bundles 5.10 through 5.34, but can be enabled with &quot;use feature &quot;switch&quot;&quot;.</p> <p>The ticket for this experiment is [perl #13173] &lt;https://github.com/Perl/perl5/issues/13173&gt;.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For a complete list of features check feature.</p> <h2>AUTHORS</h2>
<p>brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;</p>
<p>Sébastien Aperghis-Tramoni &quot;&lt;saper@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>LICENSE</h2>
<p>You can use and redistribute this document under the same terms as Perl itself.</p>
