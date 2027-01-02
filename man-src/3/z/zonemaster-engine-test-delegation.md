---
title: "Zonemaster::Engine::Test::Delegation(3)"
name: "zonemaster-engine-test-delegation"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-delegation/"
description: "Zonemaster::Engine::Test::Delegation – Module implementing tests focused on zone delegation"
---

<p>Zonemaster::Engine::Test::Delegation – Module implementing tests focused on zone delegation</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Delegation-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. seven tests.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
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
    </pre> <p>Checks if the IP version of a given name server is allowed to be queried. If not, it adds a logging message and returns true. Else, it returns false.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Nameserver object and an array of strings (query type).</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_max_length_name_for()</b></dt> 
<dd> <pre>    my $name_string = _max_length_name_for( $name );
    </pre> <p>Makes up a name of maximum length in the given domain name. Used as an helper function for Test Case Delegation03.</p> <p>Takes a Zonemaster::Engine::DNSName object.</p> <p>Returns a string.</p> </dd> 
<dt><b>_find_dup_ns()</b></dt> 
<dd> <pre>    my @logentry_array = _find_dup_ns( %hash );
    </pre> <p>Checks if given name servers have distinct IP addresses. Used as an helper function for Test Case Delegation02.</p> <p>Takes a hash - the keys of which are &quot;duplicate_tag&quot;, &quot;distinct_tag&quot; and &quot;ns_list&quot;, and their corresponding values are a string, a string and a reference to an array of Zonemaster::Engine::Nameserver objects, respectively.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>delegation01()</b></dt> 
<dd> <pre>    my @logentry_array = delegation01( $zone );
    </pre> <p>Runs the Delegation01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation02()</b></dt> 
<dd> <pre>    my @logentry_array = delegation02( $zone );
    </pre> <p>Runs the Delegation02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation03()</b></dt> 
<dd> <pre>    my @logentry_array = delegation03( $zone );
    </pre> <p>Runs the Delegation03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation04()</b></dt> 
<dd> <pre>    my @logentry_array = delegation04( $zone );
    </pre> <p>Runs the Delegation04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation05()</b></dt> 
<dd> <pre>    my @logentry_array = delegation05( $zone );
    </pre> <p>Runs the Delegation05 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation05.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation06()</b></dt> 
<dd> <pre>    my @logentry_array = delegation06( $zone );
    </pre> <p>Runs the Delegation06 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation06.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>delegation07()</b></dt> 
<dd> <pre>    my @logentry_array = delegation07( $zone );
    </pre> <p>Runs the Delegation07 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Delegation-TP/delegation07.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
