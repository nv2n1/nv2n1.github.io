---
title: "Zonemaster::Engine::Test::Syntax(3)"
name: "zonemaster-engine-test-syntax"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test-syntax/"
description: "Zonemaster::Engine::Test::Syntax – Module implementing tests focused on validating the syntax of host names and other data"
---

<p>Zonemaster::Engine::Test::Syntax – Module implementing tests focused on validating the syntax of host names and other data</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test::Syntax-&gt;all( $zone );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>all()</b></dt> 
<dd> <pre>    my @logentry_array = all( $zone );
    </pre> <p>Runs the default set of tests for that module, i.e. between three and eight tests depending on the tested zone. If Syntax01 passes, the remaining tests are run.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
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
<dt><b>_name_has_only_legal_characters()</b></dt> 
<dd> <pre>    my $bool = _name_has_only_legal_characters( $name );
    </pre> <p>Checks if a given name contains only allowed characters.</p> <p>Takes a Zonemaster::Engine::DNSName object.</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_label_starts_with_hyphen()</b></dt> 
<dd> <pre>    my $bool = _label_starts_with_hyphen( $name );
    </pre> <p>Checks if a given name starts with an hyphen ('-').</p> <p>Takes a Zonemaster::Engine::DNSName object.</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_label_ends_with_hyphen()</b></dt> 
<dd> <pre>    my $bool = _label_ends_with_hyphen( $name );
    </pre> <p>Checks if a given name ends with an hyphen ('-').</p> <p>Takes a Zonemaster::Engine::DNSName object.</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_label_not_ace_has_double_hyphen_in_position_3_and_4()</b></dt> 
<dd> <pre>    my $bool = _label_not_ace_has_double_hyphen_in_position_3_and_4( $name );
    </pre> <p>Checks if a given name does not contain a double hyphen ('--'), with the exception of 'xn--'.</p> <p>Takes a Zonemaster::Engine::DNSName object.</p> <p>Returns a boolean.</p> </dd> 
<dt><b>_check_name_syntax()</b></dt> 
<dd> <pre>    my @logentry_array = _check_name_syntax( $label_prefix_string, $name );
    </pre> <p>Checks the syntax of a given name. Makes use of &quot;<b>_name_has_only_legal_characters()</b>&quot; and &quot;<b>_label_not_ace_has_double_hyphen_in_position_3_and_4()</b>&quot;. Used as an helper function for Test Cases Syntax04, Syntax07 and Syntax08.</p> <p>Takes a string (label prefix) and either a string (name) or a Zonemaster::Engine::DNSName object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl> <h2>TESTS</h2>
<dl> 
<dt><b>syntax01()</b></dt> 
<dd> <pre>    my @logentry_array = syntax01( $zone );
    </pre> <p>Runs the Syntax01 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax01.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax02()</b></dt> 
<dd> <pre>    my @logentry_array = syntax02( $zone );
    </pre> <p>Runs the Syntax02 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax02.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax03()</b></dt> 
<dd> <pre>    my @logentry_array = syntax03( $zone );
    </pre> <p>Runs the Syntax03 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax03.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax04()</b></dt> 
<dd> <pre>    my @logentry_array = syntax04( $zone );
    </pre> <p>Runs the Syntax04 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax04.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax05()</b></dt> 
<dd> <pre>    my @logentry_array = syntax05( $zone );
    </pre> <p>Runs the Syntax05 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax05.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax06()</b></dt> 
<dd> <pre>    my @logentry_array = syntax06( $zone );
    </pre> <p>Runs the Syntax06 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax06.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax07()</b></dt> 
<dd> <pre>    my @logentry_array = syntax07( $zone );
    </pre> <p>Runs the Syntax07 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax07.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>syntax08()</b></dt> 
<dd> <pre>    my @logentry_array = syntax08( $zone );
    </pre> <p>Runs the Syntax08 Test Case &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/public/specifications/tests/Syntax-TP/syntax08.md&gt;.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
