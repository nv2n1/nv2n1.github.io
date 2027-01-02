---
title: "Zonemaster::Engine::Logger(3)"
name: "zonemaster-engine-logger"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-logger/"
description: "Zonemaster::Engine::Logger – class that holds Zonemaster::Engine::Logger::Entry objects."
---

<p>Zonemaster::Engine::Logger – class that holds Zonemaster::Engine::Logger::Entry objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $logger = Zonemaster::Engine::Logger-&gt;new;
    $logger-&gt;add( TAG =&gt; {some =&gt; 'arguments'});</code></pre><h2>CONSTRUCTORS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new object.  <pre>    my $logger = Zonemaster::Engine::Logger-&gt;new;
    </pre> </dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>entries</dt> 
<dd>A reference to an array holding Zonemaster::Engine::Logger::Entry objects.</dd> 
<dt>callback($coderef)</dt> 
<dd>If this attribute is set, the given code reference will be called every time a log entry is added. The referenced code will be called with the newly created entry as its single argument. The return value of the called code is ignored. <p>If the called code throws an exception, and the exception is not an object of class Zonemaster::Engine::Exception (or a subclass of it), the exception will be logged as a system message at default level &quot;CRITICAL&quot; and the callback attribute will be cleared.</p> <p>If an exception that is of (sub)class Zonemaster::Engine::Exception is called, the exception will simply be rethrown until it reaches the code that started the test run that logged the message.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add($tag, $argref, $module, $testcase)</dt> 
<dd>Adds an entry with the given tag and arguments to the logger object. <p>$module is optional and will default to $Zonemaster::Engine::Logger::MODULE_NAME if not set.</p> <p>$testcase is optional and will default to $Zonemaster::Engine::Logger::TEST_CASE_NAME if not set.</p> <p>The variables $Zonemaster::Engine::Logger::MODULE_NAME and $Zonemaster::Engine::Logger::TEST_CASE_NAME can be dynamically set to change the default module (&quot;System&quot;) or test case name (&quot;Unspecified&quot;).</p> </dd> 
<dt>json([$level])</dt> 
<dd>Returns a JSON-formatted string with all the stored log entries. If an argument is given and is a known severity level, only messages with at least that level will be included.</dd> 
<dt>get_max_level</dt> 
<dd>Returns the maximum log level from the entire log as the level string.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>start_time_now()</b></dt> 
<dd>Set the logger's start time to the current time.</dd> 
<dt><b>clear_history()</b></dt> 
<dd>Remove all known log entries.</dd> 
<dt><b>reset_config()</b></dt> 
<dd>Clear the test level cached configuration.</dd>
</dl> <h2>SUBROUTINES</h2>
<dl> 
<dt>_check_filter($entry)</dt> 
<dd>Apply the &quot;logfilter&quot; defined rules to the entry. See &quot;logfilter&quot; in Zonemaster::Engine::Profile.</dd>
</dl>
