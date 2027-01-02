---
title: "Log::Agent::Tag(3)"
name: "log-agent-tag"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-tag/"
description: "Log::Agent::Tag – formats caller information"
---

<p>Log::Agent::Tag – formats caller information</p> <h2>SYNOPSIS</h2>
<pre><code> Intended to be inherited from</code></pre><h2>DESCRIPTION</h2>
<p>This class is meant to be inherited by all the classes implementing a log message tag.</p>
<p>A message tag is a little string that is either appended or prepended to all log messages.</p>
<p>For instance, and oversimplifying a bit, a tag meant to be prepended will be inserted in front of the current log message, separated by <i>separator</i>, which defaults to a single space:</p>

<pre>   +------------+-----------+---------------------------------+
   | tag string | separator |      current log message        |
   +------------+-----------+---------------------------------+
</pre>
<p>This operation is called <i>tag insertion</i>. The whole string then becomes the <i>current log message</i>, and can be the target of another tag insertion.</p>
<p>The reality is a little bit more complex, to allow successive tags to be prepended or appended in the order they are specified, and not in reverse order as they would be if naively implemented. See Log::Agent::Message for the exact semantics of <b>append()</b> and <b>prepend()</b> operations.</p> <h2>FEATURES</h2>
<p>This section documents the interface provided to heirs, in case you wish to implement your own tag class.</p>
<dl> 
<dt>_init(<i>name</i>, <i>postfix</i>, <i>separator</i>)</dt> 
<dd>Initialization routine that should be called by all heirs during creation to initialize the common attributes.</dd> 
<dt>postfix</dt> 
<dd>When true, the tag is meant to be appended to the log message. Otherwise, it is prepended.</dd> 
<dt>name</dt> 
<dd>The name of this tag. It is meant to provide by-name access to tags, check whether a given tag is recorded, etc... The names &quot;caller&quot; and &quot;priority&quot; are architecturally defined to refer to &quot;Log::Agent::Tag::Caller&quot; and &quot;Log::Agent::Tag::Priority&quot; objects. <p><b>NOTE</b>: Currently unused by any client code.</p> </dd> 
<dt>separator</dt> 
<dd>The sperating string inserted between the tag and the log message. It defaults to &quot; &quot; if not specified, i.e. left to &quot;undef&quot; when calling <b>_init()</b>.</dd> 
<dt><b>string()</b></dt> 
<dd>A <b>deferred</b> routine, to be implemented by heirs. <p>Returns the tag string only, without the separator, since its exact placement depends on the value of the &quot;postfix&quot; attribute.</p> </dd> 
<dt>insert(<i>message</i>)</dt> 
<dd>Insert this tag within the &quot;Log::Agent::Message&quot; <i>message</i>, according to the tag specifications (placement, separator). Calls <b>string()</b> to produce the tag string. <p>This routine is <b>frozen</b> and should not be redefined by heirs.</p> </dd>
</dl> <h2>STANDARD TAGGING CLASSES</h2>
<p>Tagging classes define via their &quot;string()&quot; routine what is the string to be used as a tag. The insertion of the tag within the log message is done via a frozen routine from the &quot;Log::Agent::Tag&quot; ancestor.</p>
<p>The following classes are provided by &quot;Log::Agent&quot;:</p>
<dl> 
<dt>&quot;Log::Agent::Tag::Callback&quot;</dt> 
<dd>The &quot;string()&quot; routine invokes a user-supplied callback, given as a &quot;Callback&quot; object. You need the Callback module from CPAN if you wish to use this class.</dd> 
<dt>&quot;Log::Agent::Tag::Caller&quot;</dt> 
<dd>Used internally to compute the caller and format it according to user specifications.</dd> 
<dt>&quot;Log::Agent::Tag::Priority&quot;</dt> 
<dd>Used internally to format message priorities and add them to the log messages.</dd> 
<dt>&quot;Log::Agent::Tag::String&quot;</dt> 
<dd>Defines a constant tagging string that should be added in all the log messages, e.g. a web session ID.</dd>
</dl> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Message</b>(3).</p>
