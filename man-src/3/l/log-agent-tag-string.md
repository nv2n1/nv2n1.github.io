---
title: "Log::Agent::Tag::String(3)"
name: "log-agent-tag-string"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag-string/"
description: "Log::Agent::Tag::String – a constant tag string"
---

<p>Log::Agent::Tag::String – a constant tag string</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Tag::String;
 # Inherits from Log::Agent::Tag.
 my $tag = Log::Agent::Tag::String-&gt;make(
     -name      =&gt; "session id",
     -value     =&gt; $session,
     -postfix   =&gt; 1,
     -separator =&gt; " -- ",
 );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a constant tag string.</p> <h2>CREATION ROUTINE PARAMETERS</h2>
<p>The following parameters are defined, in alphabetical order:</p>
<dl> 
<dt>&quot;-name&quot; =&gt; <i>name</i></dt> 
<dd>The name of this tag. Currently unused.</dd> 
<dt>&quot;-postfix&quot; =&gt; <i>flag</i></dt> 
<dd>Whether tag should be placed after or before the log message. By default, it is prepended to the log message, i.e. this parameter is false.</dd> 
<dt>&quot;-separator&quot; =&gt; <i>string</i></dt> 
<dd>The separation string between the tag and the log message. A single space by default.</dd> 
<dt>&quot;-value&quot; =&gt; <i>string</i></dt> 
<dd>The tag's value.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Tag</b>(3), <b>Log::Agent::Message</b>(3).</p>
