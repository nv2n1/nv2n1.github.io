---
title: "Test::Pod(3)"
name: "test-pod"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-pod/"
description: "Test::Pod – check for POD errors in files"
---

<p>Test::Pod – check for POD errors in files</p> <h2>VERSION</h2>
<p>Version 1.52</p> <h2>SYNOPSIS</h2>
<p>"Test::Pod" lets you check the validity of a POD file, and report its results in standard "Test::Simple" fashion.</p><pre><code>    use Test::Pod tests =&gt; $num_tests;
    pod_file_ok( $file, "Valid POD file" );</code></pre><p>Module authors can include the following in a t/pod.t file and have "Test::Pod" automatically find and check all POD files in a module distribution:</p><pre><code>    use Test::More;
    eval "use Test::Pod 1.00";
    plan skip_all =&gt; "Test::Pod 1.00 required for testing POD" if $@;
    all_pod_files_ok();</code></pre><p>You can also specify a list of files to check, using the all_pod_files() function supplied:</p><pre><code>    use strict;
    use Test::More;
    eval "use Test::Pod 1.00";
    plan skip_all =&gt; "Test::Pod 1.00 required for testing POD" if $@;
    my @poddirs = qw( blib script );
    all_pod_files_ok( all_pod_files( @poddirs ) );</code></pre><p>Or even (if you're running under Apache::Test):</p><pre><code>    use strict;
    use Test::More;
    eval "use Test::Pod 1.00";
    plan skip_all =&gt; "Test::Pod 1.00 required for testing POD" if $@;
    my @poddirs = qw( blib script );
    use File::Spec::Functions qw( catdir updir );
    all_pod_files_ok(
        all_pod_files( map { catdir updir, $_ } @poddirs )
    );</code></pre><h2>DESCRIPTION</h2>
<p>Check POD files for errors or warnings in a test file, using &quot;Pod::Simple&quot; to do the heavy lifting.</p> <h2>FUNCTIONS</h2> <h3>pod_file_ok( FILENAME[, TESTNAME ] )</h3>
<p>pod_file_ok() will okay the test if the POD parses correctly. Certain conditions are not reported yet, such as a file with no pod in it at all.</p>
<p>When it fails, pod_file_ok() will show any pod checking errors as diagnostics.</p>
<p>The optional second argument TESTNAME is the name of the test. If it is omitted, pod_file_ok() chooses a default test name &quot;POD test for FILENAME&quot;.</p> <h3>all_pod_files_ok( [@entries] )</h3>
<p>Checks all the files under @entries for valid POD. It runs <b>all_pod_files()</b> on directories and assumes everything else to be a file to be tested. It calls the plan() function for you (one test for each file), so you can't have already called &quot;plan&quot;.</p>
<p>If @entries is empty or not passed, the function finds all POD files in files in the <i>blib</i> directory if it exists, or the <i>lib</i> directory if not. A POD file matches the conditions specified below in &quot;all_pod_files&quot;.</p>
<p>If you're testing a module, just make a <i>t/pod.t</i>:</p>

<pre>    use Test::More;
    eval &quot;use Test::Pod 1.00&quot;;
    plan skip_all =&gt; &quot;Test::Pod 1.00 required for testing POD&quot; if $@;
    all_pod_files_ok();
</pre>
<p>Returns true if all pod files are ok, or false if any fail.</p> <h3>all_pod_files( [@dirs] )</h3>
<p>Returns a list of all the POD files in <i>@dirs</i><i></i> and in directories below. If no directories are passed, it defaults to <i>blib</i> if <i>blib</i> exists, or else <i>lib</i> if not. Skips any files in <i>CVS</i>, <i>.svn</i>, <i>.git</i> and similar directories. See %Test::Pod::ignore_dirs for a list of them.</p>
<p>A POD file is:</p>
<ul> <li>Any file that ends in <i>.pl</i>, <i>.PL</i>, <i>.pm</i>, <i>.pod</i>, <i>.psgi</i> or <i>.t</i>.</li> <li>Any file that has a first line with a shebang and &quot;perl&quot; on it.</li> <li>Any file that ends in <i>.bat</i> and has a first line with &quot;--*-Perl-*--&quot; on it.</li>
</ul>
<p>The order of the files returned is machine-dependent. If you want them sorted, you'll have to sort them yourself.</p> <h2>SUPPORT</h2>
<p>This module is managed in an open GitHub repository &lt;http://github.com/perl-pod/test-pod/&gt;. Feel free to fork and contribute, or to clone &lt;git://github.com/perl-pod/test-pod.git&gt; and send patches!</p>
<p>Found a bug? Please post &lt;http://github.com/perl-pod/test-pod/issues&gt; or email &lt;mailto:bug-test-pod@rt.cpan.org&gt; a report!</p> <h2>AUTHORS</h2>
<dl> 
<dt>David E. Wheeler &lt;david@justatheory.com&gt;</dt> 
<dd>Current maintainer.</dd> 
<dt>Andy Lester &quot;&lt;andy at petdance.com&gt;&quot;</dt> 
<dd>Maintainer emeritus.</dd> 
<dt>brian d foy</dt> 
<dd>Original author.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks brian d foy for the original code, and to these folks for contributions:</p>
<ul> <li>Andy Lester</li> <li>David E. Wheeler</li> <li>Paul Miller</li> <li>Peter Edwards</li> <li>Luca Ferrari</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2010, Andy Lester; 2010-2015 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
