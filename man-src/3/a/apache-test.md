---
title: "Apache::Test(3)"
name: "apache-test"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-test/"
description: "Apache::Test – Test.pm wrapper with helpers for testing Apache"
---

<p>Apache::Test – Test.pm wrapper with helpers for testing Apache</p> <h2>SYNOPSIS</h2>
<pre><code>    use Apache::Test;</code></pre><h2>DESCRIPTION</h2>
<p><b>Apache::Test</b> is a wrapper around the standard &quot;Test.pm&quot; with helpers for testing an Apache server.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>plan</dt> 
<dd>This function is a wrapper around &quot;Test::plan&quot;:  <pre>    plan tests =&gt; 3;
    </pre> <p>just like using Test.pm, plan 3 tests.</p> <p>If the first argument is an object, such as an &quot;Apache::RequestRec&quot; object, &quot;STDOUT&quot; will be tied to it. The &quot;Test.pm&quot; global state will also be refreshed by calling &quot;Apache::Test::test_pm_refresh&quot;. For example:</p>  <pre>    plan $r, tests =&gt; 7;
    </pre> <p>ties STDOUT to the request object $r.</p> <p>If there is a last argument that doesn't belong to &quot;Test::plan&quot; (which expects a balanced hash), it's used to decide whether to continue with the test or to skip it all-together. This last argument can be:</p> </dd>
</dl> <ul> <li>a &quot;SCALAR&quot; <p>the test is skipped if the scalar has a false value. For example:</p>  <pre>  plan tests =&gt; 5, 0;
    </pre> <p>But this won't hint the reason for skipping therefore it's better to use <b>need()</b>:</p>  <pre>  plan tests =&gt; 5,
      need 'LWP',
           { &quot;not Win32&quot; =&gt; sub { $^O eq 'MSWin32'} };
    </pre> <p>see need() for more info.</p> </li> <li>an &quot;ARRAY&quot; reference <p><b>need_module()</b> is called for each value in this array. The test is skipped if <b>need_module()</b> returns false (which happens when at least one C or Perl module from the list cannot be found).</p> <p>Watch out for case insensitive file systems or duplicate modules with the same name. I.E. If you mean mod_env.c <br/> need_module('mod_env.c') Not <br/> need_module('env')</p> </li> <li>a &quot;CODE&quot; reference <p>the tests will be skipped if the function returns a false value. For example:</p>  <pre>    plan tests =&gt; 5, need_lwp;
    </pre> <p>the test will be skipped if LWP is not available</p> </li>
</ul> <p>All other arguments are passed through to <i>Test::plan</i> as is.</p> <dl> 
<dt>ok</dt> 
<dd>Same as <i>Test::ok</i>, see <i>Test.pm</i> documentation.</dd> 
<dt>sok</dt> 
<dd>Allows one to skip a sub-test, controlled from the command line. The argument to <b>sok()</b> is a CODE reference or a BLOCK whose return value will be passed to <b>ok()</b>. By default behaves like <b>ok()</b>. If all sub-tests of the same test are written using <b>sok()</b>, and a test is executed as:  <pre>  % ./t/TEST -v skip_subtest 1 3
    </pre> <p>only sub-tests 1 and 3 will be run, the rest will be skipped.</p> </dd> 
<dt>skip</dt> 
<dd>Same as <i>Test::skip</i>, see <i>Test.pm</i> documentation.</dd> 
<dt>test_pm_refresh</dt> 
<dd>Normally called by <i>Apache::Test::plan</i>, this function will refresh the global state maintained by <i>Test.pm</i>, allowing &quot;plan&quot; and friends to be called more than once per-process. This function is not exported.</dd>
</dl>
<p>Functions that can be used as a last argument to the extended <b>plan()</b>. Note that for each &quot;need_*&quot; function there is a &quot;have_*&quot; equivalent that performs the exact same function except that it is designed to be used outside of plan(). &quot;need_*&quot; functions have the side effect of generating skip messages, if the test is skipped. &quot;have_*&quot; functions don't have this side effect. In other words, use need_apache() with plan() to decide whether a test will run, but have_apache() within test logic to adjust expectations based on older or newer server versions.</p>
<dl> 
<dt>need_http11</dt> 
<dd> <pre>  plan tests =&gt; 5, need_http11;
    </pre> <p>Require HTTP/1.1 support.</p> </dd> 
<dt>need_ssl</dt> 
<dd> <pre>  plan tests =&gt; 5, need_ssl;
    </pre> <p>Require SSL support.</p> <p>Not exported by default.</p> </dd> 
<dt>need_lwp</dt> 
<dd> <pre>  plan tests =&gt; 5, need_lwp;
    </pre> <p>Require LWP support.</p> </dd> 
<dt>need_cgi</dt> 
<dd> <pre>  plan tests =&gt; 5, need_cgi;
    </pre> <p>Requires mod_cgi or mod_cgid to be installed.</p> </dd> 
<dt>need_cache_disk</dt> 
<dd> <pre>  plan tests =&gt; 5, need_cache_disk
    </pre> <p>Requires mod_cache_disk or mod_disk_cache to be installed.</p> </dd> 
<dt>need_php</dt> 
<dd> <pre>  plan tests =&gt; 5, need_php;
    </pre> <p>Requires a PHP module to be installed (version 4 or 5).</p> </dd> 
<dt>need_php4</dt> 
<dd> <pre>  plan tests =&gt; 5, need_php4;
    </pre> <p>Requires a PHP version 4 module to be installed.</p> </dd> 
<dt>need_imagemap</dt> 
<dd> <pre>  plan tests =&gt; 5, need_imagemap;
    </pre> <p>Requires a mod_imagemap or mod_imap be installed</p> </dd> 
<dt>need_apache</dt> 
<dd> <pre>  plan tests =&gt; 5, need_apache 2;
    </pre> <p>Requires Apache 2nd generation httpd-2.x.xx</p>  <pre>  plan tests =&gt; 5, need_apache 1;
    </pre> <p>Requires Apache 1st generation (apache-1.3.xx)</p> <p>See also need_min_apache_version().</p> </dd> 
<dt>need_min_apache_version</dt> 
<dd>Used to require a minimum version of Apache. <p>For example:</p>  <pre>  plan tests =&gt; 5, need_min_apache_version(&quot;2.0.40&quot;);
    </pre> <p>requires Apache 2.0.40 or higher.</p> </dd> 
<dt>need_apache_version</dt> 
<dd>Used to require a specific version of Apache. <p>For example:</p>  <pre>  plan tests =&gt; 5, need_apache_version(&quot;2.0.40&quot;);
    </pre> <p>requires Apache 2.0.40.</p> </dd> 
<dt>need_min_apache_fix</dt> 
<dd>Used to require a particular micro version from corresponding minor release <p>For example:</p>  <pre>  plan tests =&gt; 5, need_min_apache_fix(&quot;2.0.40&quot;, &quot;2.2.30&quot;, &quot;2.4.18&quot;);
    </pre> <p>requires Apache 2.0.40 or higher.</p> </dd> 
<dt>need_apache_mpm</dt> 
<dd>Used to require a specific Apache Multi-Processing Module. <p>For example:</p>  <pre>  plan tests =&gt; 5, need_apache_mpm('prefork');
    </pre> <p>requires the prefork MPM.</p> </dd> 
<dt>need_perl</dt> 
<dd> <pre>  plan tests =&gt; 5, need_perl 'iolayers';
  plan tests =&gt; 5, need_perl 'ithreads';
    </pre> <p>Requires a perl extension to be present, or perl compiled with certain capabilities.</p> <p>The first example tests whether &quot;PerlIO&quot; is available, the second whether:</p>  <pre>  $Config{useithread} eq 'define';
    </pre> </dd> 
<dt>need_min_perl_version</dt> 
<dd>Used to require a minimum version of Perl. <p>For example:</p>  <pre>  plan tests =&gt; 5, need_min_perl_version(&quot;5.008001&quot;);
    </pre> <p>requires Perl 5.8.1 or higher.</p> </dd> 
<dt>need_fork</dt> 
<dd>Requires the perl built-in function &quot;fork&quot; to be implemented.</dd> 
<dt>need_module</dt> 
<dd> <pre>  plan tests =&gt; 5, need_module 'CGI';
  plan tests =&gt; 5, need_module qw(CGI Find::File);
  plan tests =&gt; 5, need_module ['CGI', 'Find::File', 'cgid'];
    </pre> <p>Requires Apache C and Perl modules. The function accept a list of arguments or a reference to a list.</p> <p>In case of C modules, depending on how the module name was passed it may pass through the following completions:</p> </dd>
</dl> <dl> 
<dt>1 need_module 'proxy_http.c'</dt> 
<dd>If there is the <i>.c</i> extension, the module name will be looked up as is, i.e. <i>'proxy_http.c'</i>.</dd> 
<dt>2 need_module 'mod_cgi'</dt> 
<dd>The <i>.c</i> extension will be appended before the lookup, turning it into <i>'mod_cgi.c'</i>.</dd> 
<dt>3 need_module 'cgi'</dt> 
<dd>The <i>.c</i> extension and <i>mod_</i> prefix will be added before the lookup, turning it into <i>'mod_cgi.c'</i>.</dd>
</dl> 
<dl> 
<dt>need_min_module_version</dt> 
<dd>Used to require a minimum version of a module <p>For example:</p>  <pre>  plan tests =&gt; 5, need_min_module_version(CGI =&gt; 2.81);
    </pre> <p>requires &quot;CGI.pm&quot; version 2.81 or higher.</p> <p>Currently works only for perl modules.</p> </dd> 
<dt>need</dt> 
<dd> <pre>  plan tests =&gt; 5,
      need 'LWP',
           { &quot;perl &gt;= 5.8.0 and w/ithreads is required&quot; =&gt;
             ($Config{useperlio} &amp;&amp; $] &gt;= 5.008) },
           { &quot;not Win32&quot;                 =&gt; sub { $^O eq 'MSWin32' },
             &quot;foo is disabled&quot;           =&gt; \&amp;is_foo_enabled,
           },
           'cgid';
    </pre> <p><b>need()</b> is more generic function which can impose multiple requirements at once. All requirements must be satisfied.</p> <p><b>need()</b>'s argument is a list of things to test. The list can include scalars, which are passed to <b>need_module()</b>, and hash references. If hash references are used, the keys, are strings, containing a reason for a failure to satisfy this particular entry, the values are the condition, which are satisfaction if they return true. If the value is 0 or 1, it used to decide whether the requirements very satisfied, so you can mix special &quot;need_*()&quot; functions that return 0 or 1. For example:</p>  <pre>  plan tests =&gt; 1, need 'Compress::Zlib', 'deflate',
      need_min_apache_version(&quot;2.0.49&quot;);
    </pre> <p>If the scalar value is a string, different from 0 or 1, it's passed to <b><i>need_module()</i></b><i></i>. If the value is a code reference, it gets executed at the time of check and its return value is used to check the condition. If the condition check fails, the provided (in a key) reason is used to tell user why the test was skipped.</p> <p>In the presented example, we require the presence of the &quot;LWP&quot; Perl module, &quot;mod_cgid&quot;, that we run under perl &gt;= 5.7.3 on Win32.</p> <p>It's possible to put more than one requirement into a single hash reference, but be careful that the keys will be different.</p> <p>It's also important to mention to avoid using:</p>  <pre>  plan tests =&gt; 1, requirement1 &amp;&amp; requirement2;
    </pre> <p>technique. While test-wise that technique is equivalent to:</p>  <pre>  plan tests =&gt; 1, need requirement1, requirement2;
    </pre> <p>since the test will be skipped, unless all the rules are satisfied, it's not equivalent for the end users. The second technique, deploying need() and a list of requirements, always runs all the requirement checks and reports all the missing requirements. In the case of the first technique, if the first requirement fails, the second is not run, and the missing requirement is not reported. So let's say all the requirements are missing Apache modules, and a user wants to satisfy all of these and run the test suite again. If all the unsatisfied requirements are reported at once, she will need to rebuild Apache once. If only one requirement is reported at a time, she will have to rebuild Apache as many times as there are elements in the &quot;&amp;&amp;&quot; statement.</p> <p>Also see <b>plan()</b>.</p> </dd> 
<dt>under_construction</dt> 
<dd> <pre>  plan tests =&gt; 5, under_construction;
    </pre> <p>skip all tests, noting that the tests are under construction</p> </dd> 
<dt>skip_reason</dt> 
<dd> <pre>  plan tests =&gt; 5, skip_reason('my custom reason');
    </pre> <p>skip all tests. the reason you specify will be given at runtime. if no reason is given a default reason will be used.</p> </dd>
</dl> <h2>Additional Configuration Variables</h2> <dl> 
<dt>basic_config</dt> 
<dd> <pre>  my $basic_cfg = Apache::Test::basic_config();
  $basic_cfg-&gt;write_perlscript($file, $content);
    </pre> <p>basic_config() is similar to config(), but doesn't contain any httpd-specific information and should be used for operations that don't require any httpd-specific knowledge.</p> </dd> 
<dt>config</dt> 
<dd> <pre>  my $cfg = Apache::Test::config();
  my $server_rev = $cfg-&gt;{server}-&gt;{rev};
  ...
    </pre> <p>config() gives an access to the configuration object.</p> </dd> 
<dt>vars</dt> 
<dd> <pre>  my $serverroot = Apache::Test::vars-&gt;{serverroot};
  my $serverroot = Apache::Test::vars('serverroot');
  my($top_dir, $t_dir) = Apache::Test::vars(qw(top_dir t_dir));
    </pre> <p>vars() gives an access to the configuration variables, otherwise accessible as:</p>  <pre>  $vars = Apache::Test::config()-&gt;{vars};
    </pre> <p>If no arguments are passed, the reference to the variables hash is returned. If one or more arguments are passed the corresponding values are returned.</p> </dd>
</dl>  <h2>Test::More Integration</h2>
<p>There are a few caveats if you want to use <i>Apache::Test</i> with <i>Test::More</i> instead of the default <i>Test</i> backend. The first is that <i>Test::More</i> requires you to use its own plan() function and not the one that ships with <i>Apache::Test</i>. <i>Test::More</i> also defines ok() and skip() functions that are different, and simply &quot;use&quot;ing both modules in your test script will lead to redefined warnings for these subroutines.</p>
<p>To assist <i>Test::More</i> users we have created a special <i>Apache::Test</i> import tag, &quot;:withtestmore&quot;, which will export all of the standard <i>Apache::Test</i> symbols into your namespace except the ones that collide with <i>Test::More</i>.</p>

<pre>    use Apache::Test qw(:withtestmore);
    use Test::More;
    plan tests =&gt; 1;           # Test::More::plan()
    ok ('yes', 'testing ok');  # Test::More::ok()
</pre>
<p>Now, while this works fine for standard client-side tests (such as &quot;t/basic.t&quot;), the more advanced features of <i>Apache::Test</i> require using <i>Test::More</i> as the sole driver behind the scenes.</p>
<p>Should you choose to use <i>Test::More</i> as the backend for server-based tests (such as &quot;t/response/TestMe/basic.pm&quot;) you will need to use the &quot;-withtestmore&quot; action tag:</p>

<pre>    use Apache::Test qw(-withtestmore);
    sub handler {
        my $r = shift;
        plan $r, tests =&gt; 1;           # Test::More::plan() with
                                       # Apache::Test features
        ok ('yes', 'testing ok');      # Test::More::ok()
    }
</pre>
<p>&quot;-withtestmore&quot; tells <i>Apache::Test</i> to use <i>Test::More</i> instead of <i>Test.pm</i> behind the scenes. Note that you are not required to &quot;use Test::More&quot; yourself with the &quot;-withtestmore&quot; option and that the &quot;use Test::More tests =&gt; 1&quot; syntax may have unexpected results.</p>
<p>Note that <i>Test::More</i> version 0.49, available within the <i>Test::Simple</i> 0.49 distribution on CPAN, or greater is required to use this feature.</p>
<p>Because <i>Apache:Test</i> was initially developed using <i>Test</i> as the framework driver, complete <i>Test::More</i> integration is considered experimental at this time - it is supported as best as possible but is not guaranteed to be as stable as the default <i>Test</i> interface at this time.</p> <h2>Apache::TestToString Class</h2>
<p>The <i>Apache::TestToString</i> class is used to capture <i>Test.pm</i> output into a string. Example:</p>

<pre>    Apache::TestToString-&gt;start;
    plan tests =&gt; 4;
    ok $data eq 'foo';
    ...
    # $tests will contain the Test.pm output: 1..4\nok 1\n...
    my $tests = Apache::TestToString-&gt;finish;
</pre> <h2>SEE ALSO</h2>
<p>The Apache-Test tutorial: &lt;http://perl.apache.org/docs/general/testing/testing.html&gt;.</p>
<p>Apache::TestRequest subclasses LWP::UserAgent and exports a number of useful functions for sending request to the Apache test server. You can then test the results of those requests.</p>
<p>Use Apache::TestMM in your <i>Makefile.PL</i> to set up your distribution for testing.</p> <h2>AUTHOR</h2>
<p>Doug MacEachern with contributions from Geoffrey Young, Philippe M. Chiasson, Stas Bekman and others.</p>
<p>Questions can be asked at the test-dev &lt;at&gt; httpd.apache.org list For more information see: http://httpd.apache.org/test/.</p>
