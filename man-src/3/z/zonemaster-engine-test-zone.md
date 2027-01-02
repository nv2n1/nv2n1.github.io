---
title: "Zonemaster::Engine::Test::Zone(3)"
name: "zonemaster-engine-test-zone"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-zone/"
description: "Zonemaster::Engine::Test::Zone – Module implementing tests focused on the DNS zone content, such as SOA and MX records"
---

<p>Zonemaster::Engine::Test::Zone – Module implementing tests focused on the DNS zone content, such as SOA and MX records</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Zone-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. between eight and ten tests depending on the tested zone.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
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
<dd> <pre>    my $bool = _ip_disabled_message( $logentry_array_ref, $ns, @query_type_string );
    </pre> <p>Checks if the IP version of a given name server is allowed to be queried. If not, it adds a logging message and returns true. Else, it returns false.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Nameserver object and an array of strings (query type).</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_retrieve_record_from_zone()</b></dt> 
<dd> <pre>    my $packet = _retrieve_record_from_zone( $logentry_array_ref, $zone, $name, $query_type_string );
    </pre> <p>Retrieves resource records of given type for the given name from the response of the first authoritative server of the given zone that has at least one. Used as an helper function for Test Cases Zone02 to Zone07.</p> <p>Takes a reference to an array of Zonemaster::Engine::Logger::Entry objects, a Zonemaster::Engine::Zone object, a Zonemaster::Engine::DNSName object and a string (query type).</p> <p>Returns a Zonemaster::Engine::Packet object, or &quot;undef&quot;.</p> </dd> 
<dt><b>_spf_syntax_ok()</b></dt> 
<dd> <pre>    _spf_syntax_ok( $spf_string );
    </pre> <p>Attempts to run &quot;new_from_string($text, %options)&quot; in Mail::SPF::v1::Record on the provided string.</p> <p>Takes a string (SPF text).</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>zone01()</b></dt> 
<dd> <pre>    my @logentry_array = zone01( $zone );
    </pre> <p>Runs the Zone01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone02()</b></dt> 
<dd> <pre>    my @logentry_array = zone02( $zone );
    </pre> <p>Runs the Zone02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone03()</b></dt> 
<dd> <pre>    my @logentry_array = zone03( $zone );
    </pre> <p>Runs the Zone03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone04()</b></dt> 
<dd> <pre>    my @logentry_array = zone04( $zone );
    </pre> <p>Runs the Zone04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone05()</b></dt> 
<dd> <pre>    my @logentry_array = zone05( $zone );
    </pre> <p>Runs the Zone05 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone05.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone06()</b></dt> 
<dd> <pre>    my @logentry_array = zone06( $zone );
    </pre> <p>Runs the Zone06 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone06.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone07()</b></dt> 
<dd> <pre>    my @logentry_array = zone07( $zone );
    </pre> <p>Runs the Zone07 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone07.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone08()</b></dt> 
<dd> <pre>    my @logentry_array = zone08( $zone );
    </pre> <p>Runs the Zone08 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone08.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone09()</b></dt> 
<dd> <pre>    my @logentry_array = zone09( $zone );
    </pre> <p>Runs the Zone09 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone09.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone10()</b></dt> 
<dd> <pre>    my @logentry_array = zone10( $zone );
    </pre> <p>Runs the Zone10 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone10.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>zone11()</b></dt> 
<dd> <pre>    my @logentry_array = zone11( $zone );
    </pre> <p>Runs the Zone11 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Zone-TP/zone11.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
