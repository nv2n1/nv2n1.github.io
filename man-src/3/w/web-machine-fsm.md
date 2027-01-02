---
title: "Web::Machine::FSM(3)"
name: "web-machine-fsm"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-fsm/"
description: "Web::Machine::FSM – The State Machine runner"
---

<p>Web::Machine::FSM – The State Machine runner</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use Web::Machine::FSM;</code></pre><h2>DESCRIPTION</h2>
<p>This is the heart of the Web::Machine, this is the thing which runs the state machine whose states are contained in the Web::Machine::FSM::States module.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( %params )&quot;</dt> 
<dd>This accepts two %params, the first is a boolean to indicate if you should turn on tracing or not, and the second is optional name of the HTTP header in which to place the tracing information.</dd> 
<dt>&quot;tracing&quot;</dt> 
<dd>Are we tracing or not?</dd> 
<dt>&quot;tracing_header&quot;</dt> 
<dd>Accessor for the HTTP header name to store tracing data in. This default to &quot;X-Web-Machine-Trace&quot;.</dd> 
<dt>&quot;run ( $resource )&quot;</dt> 
<dd>Given a Web::Machine::Resource instance, this will execute the state machine.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Web Machine state diagram &lt;https://github.com/Webmachine/webmachine/wiki/Diagram&gt;</dt> 

</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
