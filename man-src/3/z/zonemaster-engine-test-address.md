---
title: "Zonemaster::Engine::Test::Address(3)"
name: "zonemaster-engine-test-address"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-address/"
description: "Zonemaster::Engine::Test::Address – Module implementing tests focused on IP addresses of name servers"
---

<p>Zonemaster::Engine::Test::Address – Module implementing tests focused on IP addresses of name servers</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Address-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. between two and three tests depending on the tested zone. If ADDRESS02 passes, ADDRESS03 is run.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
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
<dt><b>_find_special_address()</b></dt> 
<dd> <pre>    my $hash_ref = _find_special_address( $ip );
    </pre> <p>Verifies if an IP address is a special (private, reserved, ...) one.</p> <p>Takes a Net::IP::XS object.</p> <p>Returns a reference to a hash if true (see &quot;<b>_extract_iana_ip_blocks()</b>&quot; in Zonemaster::Engine::Constants), or &quot;undef&quot; if false.</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>address01()</b></dt> 
<dd> <pre>    my @logentry_array = address01( $zone );
    </pre> <p>Runs the Address01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Address-TP/address01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>address02()</b></dt> 
<dd> <pre>    my @logentry_array = address02( $zone );
    </pre> <p>Runs the Address02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Address-TP/address02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>address03()</b></dt> 
<dd> <pre>    my @logentry_array = address03( $zone );
    </pre> <p>Runs the Address03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Address-TP/address03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
