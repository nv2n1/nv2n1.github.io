---
title: "Log::Agent::Driver::Fork(3)"
name: "log-agent-driver-fork"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-fork/"
description: "Log::Agent::Driver::Fork – dummy driver for forking output to multiple drivers"
---

<p>Log::Agent::Driver::Fork – dummy driver for forking output to multiple drivers</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;
 require Log::Agent::Driver::Fork;
 require Log::Agent::Driver::Foo;
 require Log::Agent::Driver::Bar;
 my $driver = Log::Agent::Driver::Fork-&gt;make(
     Log::Agent::Driver::Foo-&gt;make( ... ),
     Log::Agent::Driver::Bar-&gt;make( ... )
 );
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>This driver merely acts a multiplexer for <b>logxxx()</b> calls, duplicating them and distributing them to other drivers.</p>
<p>The only routine of interest here is the creation routine:</p>
<dl> 
<dt>make(@drivers)</dt> 
<dd>Create a Log::Agent::Driver::Fork driver that duplicates <b>logxxx()</b> calls and distributes them to the drivers in @drivers. The arguments must be the return value of the <b>make()</b> call for the client drivers.</dd>
</dl> <h2>NOTES</h2>
<p>Many thanks go to Daniel Lundin and Jason May who proposed this module independently. Eventually, <b>logconfig()</b> will support multiple drivers directly. But, for now, this solution requires no change to the existing interface.</p> <h2>AUTHOR</h2>
<p>Mark Rogaski &lt;mrogaski@pobox.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002 Mark Rogaski; all rights reserved.</p>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b>Log::Agent</b>(3).</p>
