---
title: "TAP::Formatter::JUnit::Session(3)"
name: "tap-formatter-junit-session"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-junit-session/"
description: "TAP::Formatter::JUnit::Session – Harness output delegate for JUnit output"
---

<p>TAP::Formatter::JUnit::Session – Harness output delegate for JUnit output</p> <h2>DESCRIPTION</h2>
<p>&quot;TAP::Formatter::JUnit::Session&quot; provides JUnit output formatting for &quot;TAP::Harness&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>_initialize($arg_for)</dt> 
<dd>Over-ridden private initializer, so we can accept a new &quot;passing_todo_ok&quot; argument at instantiation time.</dd> 
<dt>result($result)</dt> 
<dd>Called by the harness for each line of TAP it receives. <p>Internally, all of the TAP is added to a queue until we hit the start of the &quot;next&quot; test (at which point we flush the queue. This allows us to capture any error output or diagnostic info that comes after a test failure.</p> </dd> 
<dt><b>close_test()</b></dt> 
<dd>Called to close the test session. <p>Flushes the queue if we've got anything left in it, dumps the JUnit to disk (if necessary), and adds the XML for this test suite to our formatter.</p> </dd> 
<dt>dump_junit_xml($testsuite)</dt> 
<dd>Dumps the JUnit for the given XML $testsuite, to the directory specified by &quot;PERL_TEST_HARNESS_DUMP_TAP&quot;.</dd> 
<dt>add_testcase($case)</dt> 
<dd>Adds an XML test $case to the list of testcases we've run in this session.</dd> 
<dt><b>xml()</b></dt> 
<dd>Returns a new &quot;XML::Generator&quot; to generate XML output. This is simply a shortcut to &quot;$self-&gt;formatter-&gt;xml()&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;cpan@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010, Graham TerMarsch. All Rights Reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>TAP::Formatter::JUnit.</p>
