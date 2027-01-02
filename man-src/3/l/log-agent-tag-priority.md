---
title: "Log::Agent::Tag::Priority(3)"
name: "log-agent-tag-priority"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag-priority/"
description: "Log::Agent::Tag::Priority – a log priority tag string"
---

<p>Log::Agent::Tag::Priority – a log priority tag string</p> <h2>SYNOPSIS</h2>
<pre><code> Not intended to be used directly
 Inherits from Log::Agent::Tag.</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a log priority tag string.</p> <h2>CREATION ROUTINE PARAMETERS</h2>
<p>The following parameters are defined, in alphabetical order:</p>
<dl> 
<dt>&quot;-display&quot; =&gt; <i>string</i></dt> 
<dd>Specifies the priority/level string to display, with minimal variable substitution. For instance:  <pre> -display =&gt; '[$priority/$level]'
    </pre> <p>The defined variables are documented in the <b>DISPLAY VARIABLES</b> section underneath.</p> </dd> 
<dt>&quot;-level&quot; =&gt; <i>level</i></dt> 
<dd>This parameter is internally added by &quot;Log::Agent&quot; when computing the priority tag, since only it knows the level of the current message.</dd> 
<dt>&quot;-postfix&quot; =&gt; <i>flag</i></dt> 
<dd>Whether tag should be placed after or before the log message. By default, it is prepended to the log message, i.e. this parameter is false.</dd> 
<dt>&quot;-priority&quot; =&gt; <i>prio</i></dt> 
<dd>This parameter is internally added by &quot;Log::Agent&quot; when computing the priority tag, since only it knows the priority of the current message.</dd> 
<dt>&quot;-separator&quot; =&gt; <i>string</i></dt> 
<dd>The separation string between the tag and the log message. A single space by default.</dd>
</dl> <h2>DISPLAY VARIABLES</h2>
<p>The &quot;-display&quot; switch understands a few variables that can be substituted in the supplied string. Both $var and &quot;${var}&quot; forms are supported. Unknown variables are left untouched.</p>
<dl> 
<dt>$priority</dt> 
<dd>The full priority name of the logged message, e.g. &quot;warning&quot; or &quot;error&quot;.</dd> 
<dt>$level</dt> 
<dd>The associated priority level of the logged message, a number. For instance, the level associated to &quot;warning&quot; is 4. See Log::Agent::Priorities for the default name -&gt; level mapping.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Tag</b>(3), <b>Log::Agent::Message</b>(3), <b>Log::Agent::Priorities</b>(3).</p>
