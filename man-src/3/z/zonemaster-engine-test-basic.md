---
title: "Zonemaster::Engine::Test::Basic(3)"
name: "zonemaster-engine-test-basic"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-basic/"
description: "Zonemaster::Engine::Test::Basic – Module implementing tests focused on basic zone functionality"
---

<p>Zonemaster::Engine::Test::Basic – Module implementing tests focused on basic zone functionality</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Basic-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentries = Zonamester::Engine::Test::Basic-&gt;all( $zone );
    </pre> <p>Runs the test cases in the Basic test module. A test is skipped if it is not included in &quot;test_cases&quot; in Zonemaster::Engine::Profile or if a previous test case has found a condition that renders it superfluous.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>can_continue()</b></dt> 
<dd> <pre>    my $bool = can_continue( $zone, @logentry_array );
    </pre> <p>Determines if further evaluation of the given zone is possible based on the results from the Basic Test Cases.</p> <p>Takes a Zonemaster::Engine::Zone object and an array of Zonemaster::Engine::Logger::Entry objects.</p> <p>Returns a boolean.</p> </dd> 
<dt><b>metadata()</b></dt> 
<dd> <pre>    my $hash_ref = metadata();
    </pre> <p>Returns a reference to a hash, the keys of which are the names of all Test Cases in the module, and the corresponding values are references to an array containing all the message tags that the Test Case can use in log entries.</p> </dd> 
<dt><b>tag_descriptions()</b></dt> 
<dd> <pre>    my $hash_ref = tag_descriptions();
    </pre> <p>Used by the built-in translation system.</p> <p>Returns a reference to a hash, the keys of which are the message tags and the corresponding values are strings (message IDs).</p> </dd> 
<dt><b>version()</b></dt> 
<dd> <pre>    my $version_string = version();
    </pre> <p>Returns a string containing the version of the current module.</p> </dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>_emit_log()</b></dt> 
<dd> <pre>    my $log_entry = _emit_log( $message_tag_string, $hash_ref );
    </pre> <p>Adds a message to the logger for this module. See &quot;add($tag, $argref, $module, $testcase)&quot; in Zonemaster::Engine::Logger::Entry for more details.</p> <p>Takes a string (message tag) and a reference to a hash (arguments).</p> <p>Returns a Zonemaster::Engine::Logger::Entry object.</p> </dd> 
<dt><b>_ip_disabled_message()</b></dt> 
<dd> <pre>    my $bool = _ip_disabled_message( $logentry_array_ref, $ns, @query_type_array );
    </pre> <p>Checks if the IP version of a given name server is allowed to be queried. If not, it adds a logging message and returns true. Else, it returns false. Used in Test Cases in combination with <b>_ip_enabled_message()</b>.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Nameserver object and an array of strings (query type).</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_ip_enabled_message()</b></dt> 
<dd> <pre>    _ip_enabled_message( $array_ref, $ns, @query_type_array );
    </pre> <p>Adds a logging message if the IP version of a given name server is allowed to be queried. Used in Test Cases in combination with <b>_ip_disabled_message()</b>.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Nameserver object and an array of strings (query type).</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>basic01()</b></dt> 
<dd> <pre>    my @logentry_array = basic01( $zone );
    </pre> <p>Runs the Basic01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Basic-TP/basic01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>basic02()</b></dt> 
<dd> <pre>    my @logentry_array = basic02( $zone );
    </pre> <p>Runs the Basic02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Basic-TP/basic02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>basic03()</b></dt> 
<dd> <pre>    my @logentry_array = basic03( $zone );
    </pre> <p>Runs the Basic03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Basic-TP/basic03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
