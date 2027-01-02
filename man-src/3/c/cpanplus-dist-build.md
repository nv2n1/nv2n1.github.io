---
title: "CPANPLUS::Dist::Build(3)"
name: "cpanplus-dist-build"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-dist-build/"
description: "CPANPLUS::Dist::Build – CPANPLUS plugin to install packages that use Build.PL"
---

<p>CPANPLUS::Dist::Build – CPANPLUS plugin to install packages that use Build.PL</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    my $build = CPANPLUS::Dist-&gt;new(
                                format  =&gt; 'CPANPLUS::Dist::Build',
                                module  =&gt; $modobj,
                            );
    $build-&gt;prepare;    # runs Build.PL
    $build-&gt;create;     # runs build &amp;&amp; build test
    $build-&gt;install;    # runs build install</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Dist::Build&quot; is a distribution class for &quot;Module::Build&quot; related modules. Using this package, you can create, install and uninstall perl modules. It inherits from &quot;CPANPLUS::Dist&quot;.</p>
<p>Normal users won't have to worry about the interface to this module, as it functions transparently as a plug-in to &quot;CPANPLUS&quot; and will just &quot;Do The Right Thing&quot; when it's loaded.</p> <h2>ACCESSORS</h2>
<dl> 
<dt>parent()</dt> 
<dd>Returns the &quot;CPANPLUS::Module&quot; object that parented this object.</dd> 
<dt>status()</dt> 
<dd>Returns the &quot;Object::Accessor&quot; object that keeps the status for this module.</dd>
</dl> <h2>STATUS ACCESSORS</h2>
<p>All accessors can be accessed as follows: <br/> $build-&gt;status-&gt;ACCESSOR</p>
<dl> 
<dt>&quot;build_pl ()&quot;</dt> 
<dd>Location of the Build file. Set to 0 explicitly if something went wrong.</dd> 
<dt>&quot;build ()&quot;</dt> 
<dd>BOOL indicating if the &quot;Build&quot; command was successful.</dd> 
<dt>&quot;test ()&quot;</dt> 
<dd>BOOL indicating if the &quot;Build test&quot; command was successful.</dd> 
<dt>&quot;prepared ()&quot;</dt> 
<dd>BOOL indicating if the &quot;prepare&quot; call exited successfully This gets set after &quot;perl Build.PL&quot;</dd> 
<dt>&quot;distdir ()&quot;</dt> 
<dd>Full path to the directory in which the &quot;prepare&quot; call took place, set after a call to &quot;prepare&quot;.</dd> 
<dt>&quot;created ()&quot;</dt> 
<dd>BOOL indicating if the &quot;create&quot; call exited successfully. This gets set after &quot;Build&quot; and &quot;Build test&quot;.</dd> 
<dt>&quot;installed ()&quot;</dt> 
<dd>BOOL indicating if the module was installed. This gets set after &quot;Build install&quot; exits successfully.</dd> 
<dt>uninstalled ()</dt> 
<dd>BOOL indicating if the module was uninstalled properly.</dd> 
<dt>&quot;_create_args ()&quot;</dt> 
<dd>Storage of the arguments passed to &quot;create&quot; for this object. Used for recursive calls when satisfying prerequisites.</dd> 
<dt>&quot;_install_args ()&quot;</dt> 
<dd>Storage of the arguments passed to &quot;install&quot; for this object. Used for recursive calls when satisfying prerequisites.</dd>
</dl> <h2>METHODS</h2> <h3>$bool = CPANPLUS::Dist::Build-&gt;<b>format_available()</b>;</h3>
<p>Returns a boolean indicating whether or not you can use this package to create and install modules in your environment.</p> <h3>$bool = $dist-&gt;<b>init()</b>;</h3>
<p>Sets up the &quot;CPANPLUS::Dist::Build&quot; object for use. Effectively creates all the needed status accessors.</p>
<p>Called automatically whenever you create a new &quot;CPANPLUS::Dist&quot; object.</p> <h3>$bool = $dist-&gt;prepare([perl =&gt; '/path/to/perl', buildflags =&gt; 'EXTRA=FLAGS', force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>&quot;prepare&quot; prepares a distribution, running &quot;Build.PL&quot; and establishing any prerequisites this distribution has.</p>
<p>The variable &quot;PERL5_CPANPLUS_IS_EXECUTING&quot; will be set to the full path of the &quot;Build.PL&quot; that is being executed. This enables any code inside the &quot;Build.PL&quot; to know that it is being installed via CPANPLUS.</p>
<p>After a successful &quot;prepare&quot; you may call &quot;create&quot; to create the distribution, followed by &quot;install&quot; to actually install it.</p>
<p>Returns true on success and false on failure.</p> <h3>$dist-&gt;create([perl =&gt; '/path/to/perl', buildflags =&gt; 'EXTRA=FLAGS', prereq_target =&gt; TARGET, force =&gt; BOOL, verbose =&gt; BOOL, skiptest =&gt; BOOL])</h3>
<p>&quot;create&quot; preps a distribution for installation. This means it will run &quot;Build&quot; and &quot;Build test&quot;. This will also satisfy any prerequisites the module may have.</p>
<p>If you set &quot;skiptest&quot; to true, it will skip the &quot;Build test&quot; stage. If you set &quot;force&quot; to true, it will go over all the stages of the &quot;Build&quot; process again, ignoring any previously cached results. It will also ignore a bad return value from &quot;Build test&quot; and still allow the operation to return true.</p>
<p>Returns true on success and false on failure.</p>
<p>You may then call &quot;$dist-&gt;install&quot; on the object to actually install it.</p> <h3>$dist-&gt;install([verbose =&gt; BOOL, perl =&gt; /path/to/perl])</h3>
<p>Actually installs the created dist.</p>
<p>Returns true on success and false on failure.</p> <h2>PROMINENCE</h2>
<p>Originally by Jos Boumans &lt;kane@cpan.org&gt;. Brought to working condition by Ken Williams &lt;kwilliams@cpan.org&gt;.</p>
<p>Other hackery and currently maintained by Chris &quot;BinGOs&quot; Williams ( no relation ). &lt;bingos@cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Jos Boumans &lt;kane[at]cpan.org&gt;, Ken Williams &lt;kwilliams@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Jos Boumans, Ken Williams, Chris Williams and David Golden.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
