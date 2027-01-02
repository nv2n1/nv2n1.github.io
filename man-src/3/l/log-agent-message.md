---
title: "Log::Agent::Message(3)"
name: "log-agent-message"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-message/"
description: "Log::Agent::Message – a log message"
---

<p>Log::Agent::Message – a log message</p> <h2>SYNOPSIS</h2>
<pre><code> require Log::Agent::Message;
 my $msg = Log::Agent::Message-&gt;make("string");
 $msg-&gt;prepend("string");
 $msg-&gt;append("string");
 my $copy = $msg-&gt;clone;
 print "Message is $msg\n";     # overloaded stringification</code></pre><h2>DESCRIPTION</h2>
<p>The Log::Agent::Message class represents an original log message (a string) to which one may prepend or append other strings, but with the special property that prepended strings aggregate themselves in FIFO order, whilst appended strings aggregate themselves in LIFO order, which is counter-intuitive at first sight.</p>
<p>In plain words, this means that the last routine that prepends something to the message will get its prepended string right next to the original string, regardless of what could have been prepended already. The behaviour is symmetric for appending.</p> <h2>INTERFACE</h2>
<p>The following routines are available:</p>
<dl> 
<dt>append($str)</dt> 
<dd>Append suppled string $str to the original string (given at creation time), at the head of all existing appended strings.</dd> 
<dt>append_last($str)</dt> 
<dd>Append suppled string $str to the original string (given at creation time), at the tail of all existing appended strings.</dd> 
<dt>clone</dt> 
<dd>Clone the message. This is not a shallow clone, because the list of prepended and appended strings is recreated. However it is not a deep clone, because the items held in those lists are merely copied (this would matter only when other objects with overloaded stringification routines were supplied to <b>prepend()</b> and <b>append()</b>, which is not the case today in the basic Log::Agent framework).</dd> 
<dt>make($string)</dt> 
<dd>This is the creation routine.</dd> 
<dt>prepend($str)</dt> 
<dd>Prepend supplied string $str to the original string (given at creation time), at the tail of all existing prepended strings.</dd> 
<dt>prepend_first($str)</dt> 
<dd>Prepend supplied string $str to the original string (given at creation time), at the head of all existing prepended strings.</dd> 
<dt>stringify</dt> 
<dd>This is the overloaded &quot;&quot; operator, which returns the complete string composed of all the prepended strings, the original string, and all the appended strings.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3).</p>
