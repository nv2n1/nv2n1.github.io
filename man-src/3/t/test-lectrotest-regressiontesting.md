---
title: "Test::LectroTest::RegressionTesting(3)"
name: "test-lectrotest-regressiontesting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-regressiontesting/"
description: "Test::LectroTest::RegressionTesting – How to do regression testing (for free!)"
---

<p>Test::LectroTest::RegressionTesting – How to do regression testing (for free!)</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::LectroTest
        regressions =&gt; "regressions.txt";
    # -- OR --
    use Test::LectroTest
        playback_failures =&gt; "regression_suite_for_my_module.txt",
        record_failures   =&gt; "failures_in_the_field.txt";
    # -- OR --
    use Test::LectroTest::Compat
        regressions =&gt; "regressions.txt";
    # -- OR --
    use Test::LectroTest::Compat
        playback_failures =&gt; "regression_suite_for_my_module.txt",
        record_failures   =&gt; "failures_in_the_field.txt";</code></pre><h2>DESCRIPTION</h2>
<p>Say that LectroTest uncovers a bug in your software by finding a random test case that proves one of your properties to be false. If you apply a fix for the bug, how can you be sure that LectroTest will re-test the property using the exact same test case that &quot;broke&quot; it before, just to be certain the bug really is fixed? And how can you be sure that future changes to your code will not reintroduce the same bug without your knowing it?</p>
<p>For situations like these, LectroTest can record failure-causing test cases to a file, and it can play those test cases back as part of its normal testing strategy.</p>
<p>The easiest way to take advantage of this feature is to set the <i>regressions</i> parameter when you &quot;use&quot; Test::LectroTest or Test::LectroTest::Compat:</p>

<pre>    use Test::LectroTest
        regressions =&gt; &quot;regressions.txt&quot;;
</pre>
<p>This tells LectroTest to use the file &quot;regressions.txt&quot; for both recording and playing back failures. If you want to record and play back from separate files, use the <i>record_failures</i> and <i>playback_failures</i> options:</p>

<pre>    use Test::LectroTest::Compat
        playback_failures =&gt; &quot;regression_suite_for_my_module.txt&quot;,
        record_failures   =&gt; &quot;failures_in_the_field.txt&quot;;
</pre>
<p>Here is how it works:</p>
<dl> 
<dt>1.</dt> 
<dd>When testing a property named <i>N</i>, LectroTest will check for a play-back file. If the file exists, LectroTest will search it for test cases associated with <i>N</i>. If any such test cases exist, LectroTest will play them back <i>before</i> and <i>in addition to</i> performing the usual, random testing of the property.</dd> 
<dt>2.</dt> 
<dd>When performing the usual, random testing of a property named <i>N</i>, if a failure occurs (i.e., LectroTest finds a counterexample), LectroTest will record the test case that caused the failure to the recording file, associating the test case with the name <i>N</i>.</dd>
</dl>
<p><b>NOTE:</b> If you pass any of the recording or playback parameters to Test::LectroTest::Compat, you must have version 0.3500 or greater of Test::LectroTest installed. (Module authors, update your modules' build dependencies accordingly.) The Test::LectroTest module itself, however, has always ignored unfamiliar parameters, and thus these options are backward compatible with older versions.</p> <h2>SEE ALSO</h2>
<p>Test::LectroTest gives a quick overview of automatic, specification-based testing with LectroTest. This module accepts failure recording and play-back options.</p>
<p>Test::LectroTest::Compat lets you mix LectroTest with the popular family of Test::Builder-based modules such as Test::Simple and Test::More. This module accepts failure recording and play-back options.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
