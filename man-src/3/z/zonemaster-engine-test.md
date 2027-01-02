---
title: "Zonemaster::Engine::Test(3)"
name: "zonemaster-engine-test"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-test/"
description: "Zonemaster::Engine::Test – Module implementing methods to find, load and execute all Test modules"
---

<p>Zonemaster::Engine::Test – Module implementing methods to find, load and execute all Test modules</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::Test-&gt;run_all_for($zone);
    my @results = Zonemaster::Engine::Test-&gt;run_module('DNSSEC', $zone);
    my @results = Zonemaster::Engine::Test-&gt;run_one('DNSSEC', 'dnssec01', $zone);</code></pre><h2>TEST MODULES</h2>
<p>Test modules are defined as modules with names starting with &quot;Zonemaster::Engine::Test::&quot;. They are expected to provide at least the following class methods:</p>
<dl> 
<dt><b>all()</b></dt> 
<dd>This will be given a Zonemaster::Engine::Zone object as its only argument, and, after running the Test Cases for that Test module, is expected to return a list of Zonemaster::Engine::Logger::Entry objects. This is the entry point used by the &quot;<b>run_all_for()</b>&quot; and &quot;<b>run_module()</b>&quot; methods of this class.</dd> 
<dt><b>version()</b></dt> 
<dd>This must return the version of the Test module.</dd> 
<dt><b>metadata()</b></dt> 
<dd>This must return a reference to a hash, the keys of which are the names of all Test Cases in the module, and the corresponding values are references to an array containing all the message tags that the Test Case can use in log entries.</dd> 
<dt><b>tag_descriptions()</b></dt> 
<dd>This must return a reference to a hash, the keys of which are the message tags and the corresponding values are strings (message IDs) corresponding to user-friendly English translations of those message tags. Keep in mind that the message ids will be used as keys to look up translations into other languages, so think twice before editing them.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><b>_log_versions()</b></dt> 
<dd> <pre>    _log_versions();
    </pre> <p>Adds logging messages regarding the current version of some modules, specifically for Zonemaster::Engine and other dependency modules (e.g. Zonemaster::LDNS).</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>modules()</b></dt> 
<dd> <pre>    my @modules_array = modules();
    </pre> <p>Returns a list of strings containing the names of all available Test modules, based on the content of the <b>share/modules.txt</b> file.</p> </dd> 
<dt><b>run_all_for()</b></dt> 
<dd> <pre>    my @logentry_array = run_all_for( $zone );
    </pre> <p>Runs the default set of tests of all Test modules found for the given zone.</p> <p>Test modules are looked up and loaded from the <b>share/modules.txt</b> file, and executed in the order in which they appear in the file. The default set of tests (Test Cases) is specified in the &quot;<b>all()</b>&quot; method of each Test module. They can be individually disabled by the profile.</p> <p>A test module may implement a can_continue() method to indicate lack of an extremely minimal level of function for the zone (e.g., it must have a parent domain, and it must have at least one functional name server). If lack of such minimal function is indicated, the testing harness is aborted. See &quot;<b>can_continue()</b>&quot; in Zonemaster::Engine::Test::Basic for an example.</p> <p>Takes a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>run_module()</b></dt> 
<dd> <pre>    my @logentry_array = run_module( $module, $zone );
    </pre> <p>Runs the default set of tests of the given Test module for the given zone.</p> <p>The Test module must be in the list of actively loaded modules (that is, a module defined in the <b>share/modules.txt</b> file). The default set of tests (Test Cases) is specified in the &quot;<b>all()</b>&quot; method of each Test module. They can be individually disabled by the profile.</p> <p>Takes a string (module name) and a Zonemaster::Engine::Zone object.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd> 
<dt><b>run_one()</b></dt> 
<dd> <pre>    my @logentry_array = run_one( $module, $test_case, $zone );
    </pre> <p>Runs the given Test Case of the given Test module for the given zone.</p> <p>The Test module must be in the list of actively loaded modules (that is, a module defined in the <b>share/modules.txt</b> file), and the Test Case must be listed both in the metadata of the Test module exports and in the profile.</p> <p>Takes a string (module name), a string (test case name) and an array of Zonemaster::Engine::Zone objects.</p> <p>Returns a list of Zonemaster::Engine::Logger::Entry objects.</p> </dd>
</dl>
