---
title: "Log::Report::Die(3)"
name: "log-report-die"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-die/"
description: "Log::Report::Die – compatibility routines with Perl's die/croak/confess"
---

<p>Log::Report::Die – compatibility routines with Perl's die/croak/confess</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Die
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # use internally only</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally, to translate output of 'die' and Carp functions into Log::Report::Message objects. Also, it tries to convert other kinds of exception frameworks into our message object.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>die_decode</b>(STRING, %options)</dt> 
<dd>The &quot;STRING&quot; is the content of $@ after an <b>eval()</b> caught a <b>die()</b>. <b>croak()</b>, or <b>confess()</b>. This routine tries to convert this into parameters for <b>Log::Report::report()</b>. This is done in a very smart way, even trying to find the stringifications of $!. <p>Returned are four elements: the error string or object which triggered the death originally (the original $@), and the opts, reason, and plain text message. The opts is a HASH which, amongst other things, may contain a stack trace and location extracted from the death text or object.</p> <p>Translated components will have exception classes &quot;perl&quot;, and &quot;die&quot; or &quot;confess&quot;. On the moment, the &quot;croak&quot; cannot be distiguished from the &quot;confess&quot; (when used in package main) or &quot;die&quot; (otherwise).</p> <p>The returned reason depends on whether the translation of the current $! is found in the &quot;STRING&quot;, and the presence of a stack trace. The following table is used:</p>  <pre>  errstr  stack  =&gt;  reason
    no      no       ERROR   (die) application internal problem
    yes     no       FAULT   (die) external problem, think open()
    no      yes      PANIC   (confess) implementation error
    yes     yes      ALERT   (confess) external problem, caught
 -Option--Default
  on_die  'ERROR'
    </pre> </dd>
</dl> <dl> 
<dt>on_die =&gt; REASON</dt> 

</dl> 
<dl> 
<dt><b>exception_decode</b>($exception, %options)</dt> 
<dd>[1.23] This function attempts to translate object of other exception frameworks into information to create a Log::Report::Exception. It returns the same list of parameters as <b>die_decode()</b> does. <p>Currently supported:</p> </dd>
</dl> <ul> <li>DBIx::Class::Exception</li> <li>XML::LibXML::Error</li>
</ul>  <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
