---
title: "Zonemaster::Engine::Test::Consistency(3)"
name: "zonemaster-engine-test-consistency"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-consistency/"
description: "Zonemaster::Engine::Test::Consistency – Module implementing tests focused on name servers responses consistency"
---

<p>Zonemaster::Engine::Test::Consistency – Module implementing tests focused on name servers responses consistency</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Consistency-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. six tests.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>metadata()</b></dt> 
<dd> <pre>    my $hash_ref = metadata();
    </pre> <p>Returns a reference to a hash, the keys of which are the names of all Test Cases in the module, and the corresponding values are references to an array containing all the message tags that the Test Case can use in log entries.</p> </dd> 
<dt><b>tag_descriptions()</b></dt> 
<dd> <pre>    my $hash_ref = tag_descriptions();
    </pre> <p>Used by the built-in translation system.</p> <p>Returns a reference to a hash, the keys of which are the message tags and the corresponding values are strings (message ids).</p> </dd> 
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
<dt><b>_get_addr_rrs()</b></dt> 
<dd> <pre>    my ( $logentry, @rrs_array ) = _get_addr_rrs( $ns, $zone_name, $query_type_string );
    </pre> <p>Queries a given name server for resource records of the given type. Used as an helper function for Test Case Consistency05.</p> <p>Takes a Zonemaster::Engine::Nameserver object, a Zonemaster::Engine::DNSName object and a string (query type).</p> <p>Returns a Zonemaster::Engine::Logger::entry object (which could be &quot;undef&quot;) and an optional list of Zonemaster::LDNS::RR objects.</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>consistency01()</b></dt> 
<dd> <pre>    my @logentry_array = consistency01( $zone );
    </pre> <p>Runs the Consistency01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>consistency02()</b></dt> 
<dd> <pre>    my @logentry_array = consistency02( $zone );
    </pre> <p>Runs the Consistency02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>consistency03()</b></dt> 
<dd> <pre>    my @logentry_array = consistency03( $zone );
    </pre> <p>Runs the Consistency03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>consistency04()</b></dt> 
<dd> <pre>    my @logentry_array = consistency04( $zone );
    </pre> <p>Runs the Consistency04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>consistency05()</b></dt> 
<dd> <pre>    my @logentry_array = consistency05( $zone );
    </pre> <p>Runs the Consistency05 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency05.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>consistency06()</b></dt> 
<dd> <pre>    my @logentry_array = consistency06( $zone );
    </pre> <p>Runs the Consistency06 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Consistency-TP/consistency06.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
