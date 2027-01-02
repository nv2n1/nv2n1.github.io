---
title: "Zonemaster::Engine::Test::DNSSEC(3)"
name: "zonemaster-engine-test-dnssec"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-dnssec/"
description: "Zonemaster::Engine::Test::DNSSEC – Module implementing tests focused on DNSSEC"
---

<p>Zonemaster::Engine::Test::DNSSEC – Module implementing tests focused on DNSSEC</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::DNSSEC-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. between one and seventeen tests depending on the tested zone. If DNSSEC07 finds no DNSKEY nor DS RRs, no other test is run. If DNSSEC07 finds a DNSKEY RR, DNSSEC06 is run.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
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
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>dnssec01()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec01( $zone );
    </pre> <p>Runs the DNSSEC01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec02()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec02( $zone );
    </pre> <p>Runs the DNSSEC02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec03()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec03( $zone );
    </pre> <p>Runs the DNSSEC03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec04()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec04( $zone );
    </pre> <p>Runs the DNSSEC04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec05()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec05( $zone );
    </pre> <p>Runs the DNSSEC05 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec05.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec06()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec06( $zone );
    </pre> <p>Runs the DNSSEC06 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec06.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec07()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec07( $zone );
    </pre> <p>Runs the DNSSEC07 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec07.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec08()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec08( $zone );
    </pre> <p>Runs the DNSSEC08 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec08.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec09()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec09( $zone );
    </pre> <p>Runs the DNSSEC09 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec09.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec10()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec10( $zone );
    </pre> <p>Runs the DNSSEC10 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec10.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec11()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec11( $zone );
    </pre> <p>Runs the DNSSEC11 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec11.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec13()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec13( $zone );
    </pre> <p>Runs the DNSSEC13 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec13.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec14()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec14( $zone );
    </pre> <p>Runs the DNSSEC14 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec14.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec15()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec15( $zone );
    </pre> <p>Runs the DNSSEC15 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec15.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec16()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec16( $zone );
    </pre> <p>Runs the DNSSEC16 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec16.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec17()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec17( $zone );
    </pre> <p>Runs the DNSSEC17 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec17.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>dnssec18()</b></dt> 
<dd> <pre>    my @logentry_array = dnssec18( $zone );
    </pre> <p>Runs the DNSSEC18 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/DNSSEC-TP/dnssec18.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
