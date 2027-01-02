---
title: "Test::Warn(3)"
name: "test-warn"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-warn/"
description: "Test::Warn – Perl extension to test methods for warnings"
---

<p>Test::Warn – Perl extension to test methods for warnings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Warn;
  warning_is    {foo(-dri =&gt; "/")} "Unknown Parameter 'dri'", "dri != dir gives warning";
  warnings_are  {bar(1,1)} ["Width very small", "Height very small"];
  warning_is    {add(2,2)} undef, "No warnings for calc 2+2"; # or
  warnings_are  {add(2,2)} [],    "No warnings for calc 2+2"; # whichever reads better :-)
  warning_like  {foo(-dri =&gt; "/")} qr/unknown param/i, "an unknown parameter test";
  warnings_like {bar(1,1)} [qr/width.*small/i, qr/height.*small/i];
  warning_is    {foo()} {carped =&gt; "didn't find the right parameters"};
  warnings_like {foo()} [qr/undefined/,qr/undefined/,{carped =&gt; qr/no result/i}];
  warning_like {foo(undef)}                 'uninitialized';
  warning_like {bar(file =&gt; '/etc/passwd')} 'io';
  warning_like {eval q/"$x"; $x;/}
               [qw/void uninitialized/],
               "some warnings at compile time";
  warnings_exist {...} [qr/expected warning/], "Expected warning is thrown";</code></pre><h2>DESCRIPTION</h2>
<p>A good style of Perl programming calls for a lot of diverse regression tests.</p>
<p>This module provides a few convenience methods for testing warning based-code.</p>
<p>If you are not already familiar with the Test::More manpage now would be the time to go take a look.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt><b>warning_is</b> <i>BLOCK STRING, TEST_NAME</i></dt> 
<dd>Tests that BLOCK gives the specified warning exactly once. <p>The test fails if the BLOCK warns more than once or does not warn at all. If the string is undef, then the test succeeds if the BLOCK doesn't give any warning.</p> <p>Another way to say that there are no warnings in the block is:</p>  <pre>  warnings_are {foo()} [], &quot;no warnings&quot;
    </pre> <p>If you want to test for a warning given by Carp you have to write something like:</p>  <pre>  warning_is {carp &quot;msg&quot;} {carped =&gt; 'msg'}, &quot;Test for a carped warning&quot;;
    </pre> <p>The test will fail if a &quot;normal&quot; warning is found instead of a &quot;carped&quot; one.</p> <p>Note: &quot;warn &quot;foo&quot;&quot; would print something like &quot;foo at -e line 1&quot;. This method ignores everything after the &quot;at&quot;. Thus to match this warning you would have to call &quot;warning_is {warn &quot;foo&quot;} &quot;foo&quot;, &quot;Foo succeeded&quot;&quot;. If you need to test for a warning at an exact line, try something like:</p>  <pre>  warning_like {warn &quot;foo&quot;} qr/at XYZ.dat line 5/
    </pre> <p>Warn messages with a trailing newline (like &quot;warn &quot;foo\n&quot;&quot;) don't produce the &quot;at -e line 1&quot; message by Perl. Up to Test::Warn 0.30 such warning weren't supported by &quot;warning_is {warn &quot;foo\n&quot;} &quot;foo\n&quot;&quot;. Starting with version 0.31 they are supported, but also marked as experimental.</p> <p>&quot;warning_is()&quot; and &quot;warnings_are()&quot; are only aliases to the same method. So you also could write &quot;warning_is {foo()} [], &quot;no warning&quot;&quot; or something similar.</p> <p>I decided to give two methods the same name to improve readability.</p> <p>A true value is returned if the test succeeds, false otherwise.</p> <p>The test name is optional, but recommended.</p> </dd> 
<dt><b>warnings_are</b> <i>BLOCK ARRAYREF, TEST_NAME</i></dt> 
<dd>Tests to see that BLOCK gives exactly the specified warnings. The test fails if the warnings from BLOCK are not exactly the ones in ARRAYREF. If the ARRAYREF is equal to &quot;[]&quot;, then the test succeeds if the BLOCK doesn't give any warning. <p>Please read also the notes to &quot;warning_is()&quot; as these methods are only aliases.</p> <p>If you want more than one test for carped warnings, try this:</p>  <pre>  warnings_are {carp &quot;c1&quot;; carp &quot;c2&quot;} {carped =&gt; ['c1','c2'];
    </pre> <p>or</p>  <pre>  warnings_are {foo()} [&quot;Warning 1&quot;, {carped =&gt; [&quot;Carp 1&quot;, &quot;Carp 2&quot;]}, &quot;Warning 2&quot;];
    </pre> <p>Note that &quot;{carped =&gt; ...}&quot; must always be a hash ref.</p> </dd> 
<dt><b>warning_like</b> <i>BLOCK REGEXP, TEST_NAME</i></dt> 
<dd>Tests that BLOCK gives exactly one warning and it can be matched by the given regexp. <p>If the string is undef, then the tests succeeds if the BLOCK doesn't give any warning.</p> <p>The REGEXP is matched against the whole warning line, which in general has the form &quot;WARNING at __FILE__ line __LINE__&quot;. So you can check for a warning in the file &quot;Foo.pm&quot; on line 5 with:</p>  <pre>  warning_like {bar()} qr/at Foo.pm line 5/, &quot;Testname&quot;
    </pre> <p>I don't know whether it makes sense to do such a test :-(</p> <p>However, you should be prepared as a matching with 'at', 'file', '\d' or similar will always pass.</p> <p>Consider &quot;qr/^foo/&quot; if you want to test for warning &quot;foo something&quot; in file <i>foo.pl</i>.</p> <p>You can also write the regexp in a string as &quot;/.../&quot; instead of using the &quot;qr/.../&quot; syntax.</p> <p>Note that the slashes are important in the string, as strings without slashes are reserved for warning categories (to match warning categories as can be seen in the perllexwarn man page).</p> <p>Similar to &quot;warning_is()&quot; and &quot;warnings_are()&quot; you can test for warnings via &quot;carp&quot; with:</p>  <pre>  warning_like {bar()} {carped =&gt; qr/bar called too early/i};
    </pre> <p>Similar to &quot;warning_is()&quot; and &quot;warnings_are()&quot;,</p> <p>&quot;warning_like()&quot; and &quot;warnings_like()&quot; are only aliases to the same methods.</p> <p>A true value is returned if the test succeeds, false otherwise.</p> <p>The test name is optional, but recommended.</p> </dd> 
<dt><b>warning_like</b> <i>BLOCK STRING, TEST_NAME</i></dt> 
<dd>Tests whether a BLOCK gives exactly one warning of the passed category. <p>The categories are grouped in a tree, like it is expressed in perllexwarn. Also see &quot;BUGS AND LIMITATIONS&quot;.</p> <p>Thanks to the grouping in a tree, it's possible to test simply for an 'io' warning, instead of testing for a 'closed|exec|layer|newline|pipe|unopened' warning.</p> <p>Note, that warnings occurring at compile time can only be caught in an eval block. So</p>  <pre>  warning_like {eval q/&quot;$x&quot;; $x;/}
                [qw/void uninitialized/],
                &quot;some warnings at compile time&quot;;
    </pre> <p>will work, while it wouldn't work without the eval.</p> <p>Note, that it isn't possible yet, to test for own categories, created with warnings::register.</p> </dd> 
<dt><b>warnings_like</b> <i>BLOCK ARRAYREF, TEST_NAME</i></dt> 
<dd>Tests to see that BLOCK gives exactly the number of the specified warnings, in the defined order. <p>Please read also the notes to &quot;warning_like()&quot; as these methods are only aliases.</p> <p>Similar to &quot;warnings_are()&quot;, you can test for multiple warnings via &quot;carp&quot; and for warning categories, too:</p>  <pre>  warnings_like {foo()}
                [qr/bar warning/,
                 qr/bar warning/,
                 {carped =&gt; qr/bar warning/i},
                 'io'
                ],
                &quot;I hope you'll never have to write a test for so many warnings :-)&quot;;
    </pre> </dd> 
<dt><b>warnings_exist</b> <i>BLOCK STRING|ARRAYREF, TEST_NAME</i></dt> 
<dd>Same as warning_like, but will &quot;warn()&quot; all warnings that do not match the supplied regex/category, instead of registering an error. Use this test when you just want to make sure that specific warnings were generated, and couldn't care less if other warnings happened in the same block of code.  <pre>  warnings_exist {...} [qr/expected warning/], &quot;Expected warning is thrown&quot;;
  warnings_exist {...} ['uninitialized'], &quot;Expected warning is thrown&quot;;
    </pre> </dd>
</dl> <h3>EXPORT</h3>
<p>&quot;warning_is&quot;, &quot;warnings_are&quot;, &quot;warning_like&quot;, &quot;warnings_like&quot;, &quot;warnings_exist&quot; by default.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Category check is done as &quot;qr/category_name/&quot;. In some case this works, like for category 'uninitialized'. For 'utf8' it does not work. Perl does not have a list of warnings, so it is not possible to generate one for &quot;Test::Warn&quot;.</p>
<p>If you want to add a warning to a category, send a pull request. Modifications should be done to %warnings_in_category. You should look into perl source to check how warning is looking exactly.</p>
<p>Please note that warnings with newlines inside are very awkward. The only sensible way to handle them is to use the &quot;warning_like&quot; or &quot;warnings_like&quot; methods. The background is that there is no really safe way to distinguish between warnings with newlines and a stacktrace.</p>
<p>If a method has its own warn handler, overwriting $SIG{__WARN__}, my test warning methods won't get these warnings.</p>
<p>The &quot;warning_like BLOCK CATEGORY, TEST_NAME&quot; method isn't fully tested. Please take note if you use this this calling style, and report any bugs you find.</p> <h3>XS warnings</h3>
<p>As described in https://rt.cpan.org/Ticket/Display.html?id=42070&amp;results=3c71d1b101a730e185691657f3b02f21 or https://github.com/hanfried/test-warn/issues/1 XS warnings might not be caught.</p> <h2>SEE ALSO</h2>
<p>Have a look to the similar Test::Exception module. Test::Trap</p> <h2>THANKS</h2>
<p>Many thanks to Adrian Howard, chromatic and Michael G. Schwern, who have given me a lot of ideas.</p> <h2>AUTHOR</h2>
<p>Janek Schleicher, &lt;bigj AT kamelfreund.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002 by Janek Schleicher</p>
<p>Copyright 2007-2014 by Alexandr Ciornii, &lt;http://chorny.net/&gt;</p>
<p>Copyright 2015-2018 by Janek Schleicher</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
