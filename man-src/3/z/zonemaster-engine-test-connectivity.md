---
title: "Zonemaster::Engine::Test::Connectivity(3)"
name: "zonemaster-engine-test-connectivity"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-connectivity/"
description: "Zonemaster::Engine::Test::Connectivity – Module implementing tests focused on name servers reachability"
---

<p>Zonemaster::Engine::Test::Connectivity – Module implementing tests focused on name servers reachability</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Connectivity-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. four tests.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>metadata()</b></dt> 
<dd> <pre>    my $hash_ref = metadata();
    </pre> <p>Returns a reference to a hash, the keys of which are the names of all Test Cases in the module, and the corresponding values are references to an array containing all the message tags that the Test Case can use in log entries.</p> </dd> 
<dt><b>tag_descriptions()</b></dt> 
<dd> <pre>    my $hash_ref = tag_descriptions();
    </pre> <p>Used by the built-in translation system.</p> <p>Returns a reference to a hash, the keys of which are the message tags and the corresponding values are strings (message ids).</p> </dd> 
<dt><b>version()</b></dt> 
<dd> <pre>    my $string = version();
    </pre> <p>Returns a string containing the version of the current module.</p> </dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>_emit_log()</b></dt> 
<dd> <pre>    my $log_entry = _emit_log( $message_tag_string, $hash_ref );
    </pre> <p>Adds a message to the logger for this module. See &quot;add($tag, $argref, $module, $testcase)&quot; in Zonemaster::Engine::Logger::Entry for more details.</p> <p>Takes a string (message tag) and a reference to a hash (arguments).</p> <p>Returns a Zonemaster::Engine::Logger::Entry object.</p> </dd> 
<dt><b>_ip_disabled_message()</b></dt> 
<dd> <pre>    my $bool = _ip_disabled_message( $logentry_array_ref, $ns, @query_type_array );
    </pre> <p>Checks if the IP version of a given name server is allowed to be queried. If not, it adds a logging message and returns true. Else, it returns false.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Nameserver object and an array of strings (query type).</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_connectivity_loop()</b></dt> 
<dd> <pre>    _connectivity_loop( $testcase_string, $zone_name, $ns_array_ref, $logentry_array_ref );
    </pre> <p>Verifies name servers reachability. Used as an helper function for Test Cases &quot;<b>connectivity01()</b>&quot; in Connectivity01 and &quot;<b>connectivity02()</b>&quot; in Connectivity02.</p> <p>Takes a string (test case identifier), a Zonemaster::Engine::DNSName object, a reference to an array of Zonemaster::Engine::Nameserver objects and a reference to an array of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>connectivity01()</b></dt> 
<dd> <pre>    my @logentry_array = connectivity01( $zone );
    </pre> <p>Runs the Connectivity01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Connectivity-TP/connectivity01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>connectivity02()</b></dt> 
<dd> <pre>    my @logentry_array = connectivity02( $zone );
    </pre> <p>Runs the Connectivity02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Connectivity-TP/connectivity02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>connectivity03()</b></dt> 
<dd> <pre>    my @logentry_array = connectivity03( $zone );
    </pre> <p>Runs the Connectivity03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Connectivity-TP/connectivity03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>connectivity04()</b></dt> 
<dd> <pre>    my @logentry_array = connectivity04( $zone );
    </pre> <p>Runs the Connectivity04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Connectivity-TP/connectivity04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
