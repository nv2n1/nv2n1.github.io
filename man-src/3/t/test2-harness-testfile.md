---
title: "Test2::Harness::TestFile(3)"
name: "test2-harness-testfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-testfile/"
description: "Test2::Harness::TestFile – Abstraction of a test file and its meta-data."
---

<p>Test2::Harness::TestFile – Abstraction of a test file and its meta-data.</p> <h2>DESCRIPTION</h2>
<p>When Test2::Harness finds test files to run each one gets an instance of this class to represent it. This class will scan test files to find important meta data (binary vs script, inline harness directives, etc). The meta-data this class can find helps yath decide when and how to run the test.</p>
<p>If you write a custom Test2::Harness::Finder or use some Test2::Harness::Plugin callbacks you may have to use, or even construct instances of this class.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::TestFile;
    my $tf = Test2::Harness::TestFile-&gt;new(file =&gt; "path/to/file.t");
    # For an example 1, 1 works, but normally they are job_name and run_id.
    my $meta_data = $tf-&gt;queue_item(1, 1);</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>$filename = $tf-&gt;file</dt> 
<dd>Set during object construction, and cannot be changed.</dd> 
<dt>$bool = $tf-&gt;is_binary</dt> 
<dd>Automatically set during construction, cannot be changed or set manually.</dd> 
<dt>$bool = $tf-&gt;non_perl</dt> 
<dd>Automatically set during construction, cannot be changed or set manually.</dd> 
<dt>$string = $tf-&gt;comment</dt> 
 
<dt>$tf-&gt;set_comment($string)</dt> 
<dd>Defaults to '#' can be set during construction, or changed if needed. <p>This is used to tell yath what character(s) are used to denote a comment. This is necessary for finding harness directives. In perl the '#' character is used, and that is the default value. This is here to support non-perl tests.</p> </dd> 
<dt>$class = $tf-&gt;job_class</dt> 
 
<dt>$tf-&gt;set_job_class($class)</dt> 
<dd>Default it undef (let the runner pick). You can change this if you want the test to run with a custom job subclass.</dd> 
<dt>$arrayref = $tf-&gt;queue_args</dt> 
 
<dt>$tf-&gt;set_queue_args(\@ARGS)</dt> 
<dd>Key/Value pairs to append to the <b>queue_item()</b> data.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$cat = $tf-&gt;<b>check_category()</b></dt> 
 
<dt>$tf-&gt;set_category($cat)</dt> 
<dd>This is how you find the category for a file. You can use set_category() to assign/override a category.</dd> 
<dt>$dur = $tf-&gt;<b>check_duration()</b></dt> 
 
<dt>$tf-&gt;set_duration($dur)</dt> 
<dd>Get the duration of the test file ('LONG', 'MEDIUM', 'SHORT'). You can override with set_duration().</dd> 
<dt>$stage = $tf-&gt;<b>check_stage()</b></dt> 
 
<dt>$tf-&gt;set_stage($stage)</dt> 
<dd>Get the preload stage the test file thinks it should be run in. You can override with set_stage().</dd> 
<dt>$bool = $tf-&gt;check_feature($name)</dt> 
<dd>This checks for the &quot;# HARNESS-NO-NAME&quot; or &quot;# HARNESS-USE-NAME&quot; or &quot;# HARNESS-YES-NAME&quot; directives. &quot;NO&quot; will result in a false boolean. &quot;YES&quot; and &quot;USE&quot; will result in a ture boolean. If no directive is found then &quot;undef&quot; will be returned.</dd> 
<dt>$arrayref = $tf-&gt;<b>conflicts_list()</b></dt> 
<dd>Get a list of conflict markers.</dd> 
<dt>$seconds = $tf-&gt;<b>event_timeout()</b></dt> 
<dd>If they test specifies an event timeout this will return it.</dd> 
<dt>%headers = $tf-&gt;<b>headers()</b></dt> 
<dd>This returns the header data from the test file.</dd> 
<dt>$bool = $tf-&gt;<b>is_executable()</b></dt> 
<dd>Check if the test file is executable or not.</dd> 
<dt>$data = $tf-&gt;meta($key)</dt> 
<dd>Get the meta-data for the specific key.</dd> 
<dt>$seconds = $tf-&gt;<b>post_exit_timeout()</b></dt> 
<dd>If the test file has a custom post-exit timeout, this will return it.</dd> 
<dt>$hashref = $tf-&gt;queue_item($job_name, $run_id)</dt> 
<dd>This returns the data used to add the test file to the runner queue.</dd> 
<dt>$int = $tf-&gt;<b>rank()</b></dt> 
<dd>Returns an integer value used to sort tests into an efficient run order.</dd> 
<dt>$path = $tf-&gt;<b>relative()</b></dt> 
<dd>Relative path to the test file.</dd> 
<dt>$tf-&gt;<b>scan()</b></dt> 
<dd>Scan the file and populate the header data. Return nothing, takes no arguments. Automatically run by things that require the scan data. Results are cached.</dd> 
<dt>$tf-&gt;set_smoke($bool)</dt> 
<dd>Set smoke status. Smoke tests go to the front of the line when tests are sorted.</dd> 
<dt>$hashref = $tf-&gt;<b>shbang()</b></dt> 
<dd>Get data gathered from parsing the tests shbang line.</dd> 
<dt>$arrayref = $tf-&gt;<b>switches()</b></dt> 
<dd>A list of switches passed to perl, usually from the shbang line.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
