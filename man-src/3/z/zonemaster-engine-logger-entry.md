---
title: "Zonemaster::Engine::Logger::Entry(3)"
name: "zonemaster-engine-logger-entry"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-logger-entry/"
description: "Zonemaster::Engine::Logger::Entry – module for single log entries"
---

<p>Zonemaster::Engine::Logger::Entry – module for single log entries</p> <h2>SYNOPSIS</h2>
<pre><code>    Zonemaster::Engine-&gt;logger-&gt;add( TAG =&gt; { some =&gt; 'arguments' });</code></pre><p>There should never be a need to create a log entry object in isolation. They should always be associated with and created via a logger object.</p><h2>CLASS METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Construct a new object.</dd> 
<dt>levels</dt> 
<dd>Returns a hash where the keys are log levels as strings and the corresponding values their numeric value.</dd> 
<dt><b>start_time_now()</b></dt> 
<dd>Set the logger's start time to the current time.</dd> 
<dt><b>reset_config()</b></dt> 
<dd>Clear the test level cached configuration.</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>module</dt> 
<dd>The name of the module associated to the entry, or &quot;System&quot;.</dd> 
<dt>testcase</dt> 
<dd>The name of the test case which generated the entry, or &quot;Unspecified&quot;.</dd> 
<dt>tag</dt> 
<dd>The tag that was set when the entry was created.</dd> 
<dt>args</dt> 
<dd>The argument hash reference that was provided when the entry was created.</dd> 
<dt>timestamp</dt> 
<dd>The time after the current program started running when this entry was created. This is a floating-point value with the precision provided by Time::HiRes.</dd> 
<dt>level</dt> 
<dd>The log level associated to this log entry.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>string</dt> 
<dd>Simple method to generate a string representation of the log entry. Overloaded to the stringification operator.</dd> 
<dt>argstr</dt> 
<dd>Returns the string representation of the message arguments.</dd> 
<dt>printable_args</dt> 
<dd>Used to transform data from an internal/JSON representation to a &quot;user friendly&quot; representation one.</dd> 
<dt>numeric_level</dt> 
<dd>Returns the log level of the entry in numeric form.</dd>
</dl>
