---
title: "Test::Pod::Coverage(3)"
name: "test-pod-coverage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-pod-coverage/"
description: "Test::Pod::Coverage – Check for pod coverage in your distribution."
---

<p>Test::Pod::Coverage – Check for pod coverage in your distribution.</p> <h2>VERSION</h2>
<p>Version 1.10</p> <h2>SYNOPSIS</h2>
<p>In one of your dist's test files (eg "t/pod-coverage.t"):</p><pre><code>    use Test::Pod::Coverage tests=&gt;1;
    pod_coverage_ok( "Foo::Bar", "Foo::Bar is covered" );</code></pre><h2>DESCRIPTION</h2>
<p>Test::Pod::Coverage is used to create a test for your distribution, to ensure that all relevant files in your distribution are appropriately documented in pod.</p>
<p>Can also be called with Pod::Coverage parms.</p>

<pre>    use Test::Pod::Coverage tests=&gt;1;
    pod_coverage_ok(
        &quot;Foo::Bar&quot;,
        { also_private =&gt; [ qr/^[A-Z_]+$/ ], },
        &quot;Foo::Bar, with all-caps functions as privates&quot;,
    );
</pre>
<p>The Pod::Coverage parms are also useful for subclasses that don't re-document the parent class's methods. Here's an example from Mail::SRS.</p>

<pre>    pod_coverage_ok( &quot;Mail::SRS&quot; ); # No exceptions
    # Define the three overridden methods.
    my $trustme = { trustme =&gt; [qr/^(new|parse|compile)$/] };
    pod_coverage_ok( &quot;Mail::SRS::DB&quot;, $trustme );
    pod_coverage_ok( &quot;Mail::SRS::Guarded&quot;, $trustme );
    pod_coverage_ok( &quot;Mail::SRS::Reversable&quot;, $trustme );
    pod_coverage_ok( &quot;Mail::SRS::Shortcut&quot;, $trustme );
</pre>
<p>Alternately, you could use Pod::Coverage::CountParents, which always allows a subclass to reimplement its parents' methods without redocumenting them. For example:</p>

<pre>    my $trustparents = { coverage_class =&gt; 'Pod::Coverage::CountParents' };
    pod_coverage_ok( &quot;IO::Handle::Frayed&quot;, $trustparents );
</pre>
<p>(The &quot;coverage_class&quot; parameter is not passed to the coverage class with other parameters.)</p>
<p>If you want POD coverage for your module, but don't want to make Test::Pod::Coverage a prerequisite for installing, create the following as your <i>t/pod-coverage.t</i> file:</p>

<pre>    use Test::More;
    eval &quot;use Test::Pod::Coverage&quot;;
    plan skip_all =&gt; &quot;Test::Pod::Coverage required for testing pod coverage&quot; if $@;
    plan tests =&gt; 1;
    pod_coverage_ok( &quot;Pod::Master::Html&quot;);
</pre>
<p>Finally, Module authors can include the following in a <i>t/pod-coverage.t</i> file and have &quot;Test::Pod::Coverage&quot; automatically find and check all modules in the module distribution:</p>

<pre>    use Test::More;
    eval &quot;use Test::Pod::Coverage 1.00&quot;;
    plan skip_all =&gt; &quot;Test::Pod::Coverage 1.00 required for testing POD coverage&quot; if $@;
    all_pod_coverage_ok();
</pre> <h2>FUNCTIONS</h2>
<p>All functions listed below are exported to the calling namespace.</p> <h3>all_pod_coverage_ok( [$parms, ] $msg )</h3>
<p>Checks that the POD code in all modules in the distro have proper POD coverage.</p>
<p>If the <i></i><i>$parms</i><i></i> hashref if passed in, they're passed into the &quot;Pod::Coverage&quot; object that the function uses. Check the Pod::Coverage manual for what those can be.</p>
<p>The exception is the &quot;coverage_class&quot; parameter, which specifies a class to use for coverage testing. It defaults to &quot;Pod::Coverage&quot;.</p> <h3>pod_coverage_ok( $module, [$parms, ] $msg )</h3>
<p>Checks that the POD code in <i></i><i>$module</i><i></i> has proper POD coverage.</p>
<p>If the <i></i><i>$parms</i><i></i> hashref if passed in, they're passed into the &quot;Pod::Coverage&quot; object that the function uses. Check the Pod::Coverage manual for what those can be.</p>
<p>The exception is the &quot;coverage_class&quot; parameter, which specifies a class to use for coverage testing. It defaults to &quot;Pod::Coverage&quot;.</p> <h3>all_modules( [@dirs] )</h3>
<p>Returns a list of all modules in <i></i><i>$dir</i><i></i> and in directories below. If no directories are passed, it defaults to <i>blib</i> if <i>blib</i> exists, or <i>lib</i> if not.</p>
<p>Note that the modules are as &quot;Foo::Bar&quot;, not &quot;Foo/Bar.pm&quot;.</p>
<p>The order of the files returned is machine-dependent. If you want them sorted, you'll have to sort them yourself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-pod-coverage at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Pod-Coverage&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Pod::Coverage
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Pod-Coverage&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Pod-Coverage&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Pod-Coverage&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Pod-Coverage&gt;</p> </li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Test-Pod-Coverage&gt;</p> <h2>AUTHOR</h2>
<p>Written by Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Ricardo Signes for patches, and Richard Clamp for writing Pod::Coverage.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006, Andy Lester, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
<p>See http://dev.perl.org/licenses/ for more information</p>
