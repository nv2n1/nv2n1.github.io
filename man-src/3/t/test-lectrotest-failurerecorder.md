---
title: "Test::LectroTest::FailureRecorder(3)"
name: "test-lectrotest-failurerecorder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lectrotest-failurerecorder/"
description: "Test::LectroTest::FailureRecorder – Records/plays failures for regression testing"
---

<p>Test::LectroTest::FailureRecorder – Records/plays failures for regression testing</p> <h2>VERSION</h2>
<p>version 0.5001</p> <h2>SYNOPSIS</h2>
<pre><code> use Test::LectroTest::Recorder;
 my $recorder = Test::LectroTest::Recorder-&gt;new("storage_file.txt");
 my $recorder-&gt;record_failure_for_property(
    "property name",
    $input_hashref_from_counterexample
 );
 my $failures = $recorder-&gt;get_failures_for_property("property name");
 for my $input_hashref (@$failures) {
    # do something with hashref
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple means of recording property-check failures so they can be reused as regression tests. You do not need to use this module yourself because the higher-level LectroTest modules will use it for you when needed. (These docs are mainly for LectroTest developers.)</p>
<p>The basic idea is to record a failure as a pair of the form</p>

<pre> [ &lt;property_name&gt;, &lt;input hash from counterexample&gt; ]
</pre>
<p>and Dump these pairs into a text file, each record terminated by blank line so that the file can be read using paragraph-slurp mode.</p>
<p>The module provides methods to add such pairs to a recorder file and to retrieve the recorded failures by property name. It uses a cache to avoid repetitive reads.</p> <h2>METHODS</h2> <h3>new(<i>storage-file</i>)</h3>
<pre>  my $recorder = Test::LectroTest::Recorder-&gt;new(&quot;/path/to/storage.txt&quot;);
</pre>
<p>Creates a new recorder object and tells it to use <i>storage-file</i> for the reading and writing of failures.</p>
<p>The recorder will not access the storage file until you attempt to get or record a failure. Thus it is OK to specify a storage file that does not yet exist, provided you record failures to it before you attempt to get failures from it.</p> <h3>get_failures_for_property(<i>propname</i>)</h3>
<pre>  my $failures = $recorder-&gt;get_failures_for_property(&quot;property name&quot;);
  for my $input_hashref (@$failures) {
     # do something with hashref
     while (my ($var, $value) = each %$input_hashref) {
         # ...
     }
  }
</pre>
<p>Returns a reference to an array that contains the recorded failures for the property with the name <i>propname</i>. In the event no such failures exist, the array will be empty. Each failure is represented by a hash containing the inputs that caused the failure.</p>
<p>If the recorder's storage file does not exist or cannot be opened for reading, this method dies. Thus, you should call it from within an &quot;eval&quot; block.</p> <h3>record_failure_for_property(<i>propname</i>, <i>input-hashref</i>)</h3>
<pre>  my $recorder-&gt;record_failure_for_property(
     &quot;property name&quot;,
     $input_hashref_from_counterexample
  );
</pre>
<p>Adds a failure record for the property named <i>propname</i>. The record captures the counterexample represented by the <i>input-hashref</i>. The record is immediately appended to the recorder's storage file.</p>
<p>Returns 1 upon success; dies otherwise.</p>
<p>If the recorder's storage file cannot be opened for writing, this method dies. Thus, you should call it from within an &quot;eval&quot; block.</p> <h2>SEE ALSO</h2>
<p>Test::LectroTest::TestRunner explains the internal testing apparatus, which uses the failure recorders to record and play back failures for regression testing.</p> <h2>AUTHOR</h2>
<p>Tom Moertel (tom@moertel.com)</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2004-13 by Thomas G Moertel. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
