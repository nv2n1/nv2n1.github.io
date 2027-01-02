---
title: "Log::Agent::Tag::Callback(3)"
name: "log-agent-tag-callback"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag-callback/"
description: "Log::Agent::Tag::Callback – a dynamic tag string"
---

<p>Log::Agent::Tag::Callback – a dynamic tag string</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Tag::Callback;
 # Inherits from Log::Agent::Tag.
 my $tag = Log::Agent::Tag::Callback-&gt;make(
     -name      =&gt; "session id",
     -callback  =&gt; Callback-&gt;new($obj, 'method', @args),
     -postfix   =&gt; 1,
     -separator =&gt; " -- ",
 );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a dynamic tag string, whose value is determined by invoking a pre-determined callback, which is described by a &quot;Callback&quot; object.</p>
<p>You need to make your application depend on the &quot;Callback&quot; module from CPAN if you make use of this tagging feature, since &quot;Log::Agent&quot; does not depend on it, on purpose (it does not really use it, it only offers an interface to plug it in). At least version 1.02 must be used.</p> <h2>CREATION ROUTINE PARAMETERS</h2>
<p>The following parameters are defined, in alphabetical order:</p>
<dl> 
<dt>&quot;-callback&quot; =&gt; &quot;Callback&quot; <i>object</i></dt> 
<dd>The callback to invoke to determine the value of the tag. The call is protected via a <i>busy</i> flag, in case there is an unwanted recursion due to a call to one of the logging routines whilst within the callback. <p>If the callback is busy, the tag emitted is:</p>  <pre>    callback &quot;user&quot; busy
    </pre> <p>assuming &quot;user&quot; is the name you supplied via &quot;-name&quot; for this tag.</p> </dd> 
<dt>&quot;-name&quot; =&gt; <i>name</i></dt> 
<dd>The name of this tag. Used to flag a callback as <i>busy</i> in case there is an unwanted recursion into the callback routine.</dd> 
<dt>&quot;-postfix&quot; =&gt; <i>flag</i></dt> 
<dd>Whether tag should be placed after or before the log message. By default, it is prepended to the log message, i.e. this parameter is false.</dd> 
<dt>&quot;-separator&quot; =&gt; <i>string</i></dt> 
<dd>The separation string between the tag and the log message. A single space by default.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-callback/">Callback</a></b>(3), <b>Log::Agent::Tag</b>(3), <b>Log::Agent::Message</b>(3).</p>
