---
title: "Test::Differences(3)"
name: "test-differences"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-differences/"
description: "Test::Differences – Test strings and data structures and show differences if not ok"
---

<p>Test::Differences – Test strings and data structures and show differences if not ok</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test;    ## Or use Test::More
   use Test::Differences;
   eq_or_diff $got,  "a\nb\nc\n",   "testing strings";
   eq_or_diff \@got, [qw( a b c )], "testing arrays";
   ## Passing options:
   eq_or_diff $got, $expected, $name, { context =&gt; 300 };  ## options
   ## Using with DBI-like data structures
   use DBI;
   ... open connection &amp; prepare statement and @expected_... here...
   eq_or_diff $sth-&gt;fetchall_arrayref, \@expected_arrays  "testing DBI arrays";
   eq_or_diff $sth-&gt;fetchall_hashref,  \@expected_hashes, "testing DBI hashes";
   ## To force textual or data line numbering (text lines are numbered 1..):
   eq_or_diff_text ...;
   eq_or_diff_data ...;</code></pre><h2>EXPORT</h2>
<p>This module exports three test functions and four diff-style functions:</p>
<dl> 
<dt>•</dt> 
<dd>Test functions</dd>
</dl> <ul> <li>&quot;eq_or_diff&quot;</li> <li>&quot;eq_or_diff_data&quot;</li> <li>&quot;eq_or_diff_text&quot;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Diff style functions</dd>
</dl> <ul> <li>&quot;table_diff&quot; (the default)</li> <li>&quot;unified_diff&quot;</li> <li>&quot;oldstyle_diff&quot;</li> <li>&quot;context_diff&quot;</li>
</ul>  <h2>DESCRIPTION</h2>
<p>When the code you're testing returns multiple lines, records or data structures and they're just plain wrong, an equivalent to the Unix &quot;diff&quot; utility may be just what's needed. Here's output from an example test script that checks two text documents and then two (trivial) data structures:</p>

<pre> t/99example....1..3
 not ok 1 - differences in text
 #     Failed test ((eval 2) at line 14)
 #     +---+----------------+----------------+
 #     | Ln|Got             |Expected        |
 #     +---+----------------+----------------+
 #     |  1|this is line 1  |this is line 1  |
 #     *  2|this is line 2  |this is line b  *
 #     |  3|this is line 3  |this is line 3  |
 #     +---+----------------+----------------+
 not ok 2 - differences in whitespace
 #     Failed test ((eval 2) at line 20)
 #     +---+------------------+------------------+
 #     | Ln|Got               |Expected          |
 #     +---+------------------+------------------+
 #     |  1|        indented  |        indented  |
 #     *  2|        indented  |\tindented        *
 #     |  3|        indented  |        indented  |
 #     +---+------------------+------------------+
 not ok 3
 #     Failed test ((eval 2) at line 22)
 #     +----+-------------------------------------+----------------------------+
 #     | Elt|Got                                  |Expected                    |
 #     +----+-------------------------------------+----------------------------+
 #     *   0|bless( [                             |[                           *
 #     *   1|  'Move along, nothing to see here'  |  'Dry, humorless message'  *
 #     *   2|], 'Test::Builder' )                 |]                           *
 #     +----+-------------------------------------+----------------------------+
 # Looks like you failed 3 tests of 3.
</pre>
<p>eq_or_diff_...() compares two strings or (limited) data structures and either emits an ok indication or a side-by-side diff. Test::Differences is designed to be used with Test.pm and with Test::Simple, Test::More, and other Test::Builder based testing modules. As the SYNOPSIS shows, another testing module must be used as the basis for your test suite.</p> <h2>OPTIONS</h2>
<p>The options to &quot;eq_or_diff&quot; give some fine-grained control over the output.</p>
<ul> <li>&quot;context&quot; <p>This allows you to control the amount of context shown:</p>  <pre>   eq_or_diff $got, $expected, $name, { context =&gt; 50000 };
    </pre> <p>will show you lots and lots of context. Normally, <b>eq_or_diff()</b> uses some heuristics to determine whether to show 3 lines of context (like a normal unified diff) or 25 lines.</p> </li> <li>&quot;data_type&quot; <p>&quot;text&quot; or &quot;data&quot;. This normally defaults to &quot;data&quot;. If, however, neither of $got or $expected is a reference then it defaults to &quot;text&quot;. You can also force one or the other by calling &quot;eq_or_diff_text&quot; or &quot;eq_or_diff_data&quot;.</p> <p>The difference is that in text mode lines are numbered from 1, but in data mode from 0 (and are refered to as 'elements' (Elt) instead of lines):</p>  <pre>    # +---+-------+----------+
    # | Ln|Got    |Expected  |
    # +---+-------+----------+
    # *  1|'foo'  |'bar'     *
    # +---+-------+----------+
    # +----+---------+----+----------+
    # | Elt|Got      | Elt|Expected  |
    # +----+---------+----+----------+
    # *   0|[        *   0|'bar'     *
    # *   1|  'foo'  *    |          |
    # *   2|]        *    |          |
    # +----+---------+----+----------+
    </pre> <p>The difference is purely cosmetic, it makes no difference to how comparisons are performed.</p> </li> <li>&quot;Sortkeys&quot; <p>If passed, whatever value is added is used as the argument for Data::Dumper Sortkeys option. See the Data::Dumper docs to understand how you can control the Sortkeys behavior.</p> </li> <li>&quot;filename_a&quot; and &quot;filename_b&quot; <p>The column headers to use in the output. They default to 'Got' and 'Expected'.</p> </li>
</ul> <h2>DIFF STYLES</h2>
<p>For extremely long strings, a table diff can wrap on your screen and be hard to read. If you are comfortable with different diff formats, you can switch to a format more suitable for your data. These are the four formats supported by the Text::Diff module and are set with the following functions:</p>
<ul> <li>&quot;table_diff&quot; (the default)</li> <li>&quot;unified_diff&quot;</li> <li>&quot;oldstyle_diff&quot;</li> <li>&quot;context_diff&quot;</li>
</ul>
<p>You can run the following to understand the different diff output styles:</p>

<pre> use Test::More 'no_plan';
 use Test::Differences;
 my $long_string = join '' =&gt; 1..40;
 TODO: {
     local $TODO = 'Testing diff styles';
     # this is the default and does not need to explicitly set unless you need
     # to reset it back from another diff type
     table_diff;
     eq_or_diff $long_string, &quot;-$long_string&quot;, 'table diff';
     unified_diff;
     eq_or_diff $long_string, &quot;-$long_string&quot;, 'unified diff';
     context_diff;
     eq_or_diff $long_string, &quot;-$long_string&quot;, 'context diff';
     oldstyle_diff;
     eq_or_diff $long_string, &quot;-$long_string&quot;, 'oldstyle diff';
 }
</pre> <h2>UNICODE</h2>
<p>Generally you'll find that the following test output is disappointing.</p>

<pre>    use Test::Differences;
    use utf8;
    my $want = { 'Traditional Chinese' =&gt; '中國' };
    my $have = { 'Traditional Chinese' =&gt; '中国' };
    eq_or_diff $have, $want, 'Unicode, baby';
</pre>
<p>Here's what you get:</p>

<pre>    #   Failed test 'Unicode, baby'
    #   at t/unicode.t line 12.
    # +----+-----------------------+-----------------------+
    # | Elt|Got                    |Expected               |
    # +----+-----------------------+-----------------------+
    # |   0|'Traditional Chinese'  |'Traditional Chinese'  |
    # *   1|'\x{4e2d}\x{56fd}'     |'\x{4e2d}\x{570b}'     *
    # +----+-----------------------+-----------------------+
    # Looks like you failed 1 test of 1.
    Dubious, test returned 1 (wstat 256, 0x100)
    Failed 1/1 subtests
</pre>
<p>A patch to fix this would be *most* welcome.</p> <h2>Unknown::Values</h2>
<p>Unknown::Values is a module which provides values which will never compare as being the same as anything else, not even the same as itself.</p>
<p>If code looks too hard at one of these values (and Test::Differences looks very hard indeed) that is a fatal error. This means that while we can detect the presence of these beasties, and tell you that they compare different, for Complicated Internals Reasons we can't show you much context. Sorry.</p>
<p>NB that the support for these is experimental and relies on an undocumented unstable interface in Unknown::Values. If that fails then Test::Differences will <i>probably</i> just die when it sees them instead of telling you that the comparison failed.</p> <h2>LIMITATIONS</h2> <h3>&quot;Test&quot; or &quot;Test::More&quot;</h3>
<p>This module &quot;mixes in&quot; with Test.pm or any of the test libraries based on Test::Builder (Test::Simple, Test::More, etc). It does this by peeking to see whether Test.pm or Test/Builder.pm is in %INC, so if you are not using one of those, it will print a warning and play dumb by not emitting test numbers (or incrementing them). If you are using one of these, it should interoperate nicely.</p> <h3>Exporting</h3>
<p>Exports all 3 functions by default (and by design). Use</p>

<pre>    use Test::Differences ();
</pre>
<p>to suppress this behavior if you don't like the namespace pollution.</p>
<p>This module will not override functions like <b>ok()</b>, <b>is()</b>, <b>is_deeply()</b>, etc. If it did, then you could &quot;eval &quot;use Test::Differences qw( is_deeply );&quot;&quot; to get automatic upgrading to diffing behaviors without the &quot;sub my_ok&quot; shown above. Test::Differences intentionally does not provide this behavior because this would mean that Test::Differences would need to emulate every popular test module out there, which would require far more coding and maintenance that I'm willing to do. Use the eval and my_ok deployment shown above if you want some level of automation.</p> <h3>Booleans</h3>
<p>Historically, true and false (whether resulting from logical-not &quot;!&quot; or from equality checks like &quot;==&quot;) were represented in perl as numeric 1 for true and the empty string '' for false. In perl 5.36.0 they became real Boolean values which for backward compatibility also have their old numeric/string values. In 5.38 (and in dev releases from 5.37.2 onwards) Data::Dumper belatedly learned about this, and so Test::Differences (which uses Data::Dumper under the bonnet) can also tell the difference.</p>
<p>This means that `eq_or_diff(1, !!1)` will behave differently depending on whether you are using perl 5.38 or later (in which case it will say they are different) or 5.36 or earlier (which will say they are the same).</p> <h3>Unicode</h3>
<p>Perls before 5.6.0 don't support characters &gt; 255 at all, and 5.6.0 seems broken. This means that you might get odd results using perl5.6.0 with unicode strings.</p> <h3>&quot;Data::Dumper&quot; and older Perls.</h3>
<p>Relies on Data::Dumper (for now), which, prior to perl5.8, will not always report hashes in the same order.  $Data::Dumper::Sortkeys  <i>is</i> set to 1, so on more recent versions of Data::Dumper, this should not occur. Check CPAN to see if it's been peeled out of the main perl distribution and backported. Reported by Ilya Martynov &lt;ilya@martynov.org&gt;, although the Sortkeys &quot;future perfect&quot; workaround has been set in anticipation of a new Data::Dumper for a while. Note that the two hashes should report the same here:</p>

<pre>    not ok 5
    #     Failed test (t/ctrl/05-home.t at line 51)
    # +----+------------------------+----+------------------------+
    # | Elt|Got                     | Elt|Expected                |
    # +----+------------------------+----+------------------------+
    # |   0|{                       |   0|{                       |
    # |   1|  'password' =&gt; '',     |   1|  'password' =&gt; '',     |
    # *   2|  'method' =&gt; 'login',  *    |                        |
    # |   3|  'ctrl' =&gt; 'home',     |   2|  'ctrl' =&gt; 'home',     |
    # |    |                        *   3|  'method' =&gt; 'login',  *
    # |   4|  'email' =&gt; 'test'     |   4|  'email' =&gt; 'test'     |
    # |   5|}                       |   5|}                       |
    # +----+------------------------+----+------------------------+
</pre>
<p>Data::Dumper also overlooks the difference between</p>

<pre>    $a[0] = \$a[1];
    $a[1] = \$a[0];   # $a[0] = \$a[1]
</pre>
<p>and</p>

<pre>    $x = \$y;
    $y = \$x;
    @a = ( $x, $y );  # $a[0] = \$y, not \$a[1]
</pre>
<p>The former involves two scalars, the latter 4: $x, $y, and @a[0,1]. This was carefully explained to me in words of two syllables or less by Yves Orton &lt;demerphq@hotmail.com&gt;. The plan to address this is to allow you to select Data::Denter or some other module of your choice as an option.</p> <h3>Code-refs</h3>
<p>Test::Differences turns on $Data::Dumper::Deparse, so any code-refs in your data structures will be turned into text before they are examined, using B::Deparse. The precise text generated for a sub-ref might not be what you expect as it is generated from the compiled version of the code, but it should at least be consistent and spot differences correctly.</p>
<p>You can turn this behaviour off by setting $Test::Differences::NoDeparse.</p> <h2>AUTHORS</h2>
<pre>    Barrie Slaymaker &lt;barries@slaysys.com&gt; - original author
    Curtis &quot;Ovid&quot; Poe &lt;ovid@cpan.org&gt;
    David Cantrell &lt;david@cantrell.org.uk&gt;
</pre> <h2>LICENSE</h2>
<p>Copyright Barrie Slaymaker, Curtis &quot;Ovid&quot; Poe, and David Cantrell.</p>
<p>All Rights Reserved.</p>
<p>You may use, distribute and modify this software under the terms of the GNU public license, any version, or the Artistic license.</p>
