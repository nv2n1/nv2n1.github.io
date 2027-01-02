---
title: "Net::Z3950::Simple2ZOOM(3)"
name: "net-z3950-simple2zoom"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-z3950-simple2zoom/"
description: "Net::Z3950::Simple2ZOOM – Gateway between Z39.50 and SRU/SRW"
---

<p>Net::Z3950::Simple2ZOOM – Gateway between Z39.50 and SRU/SRW</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::Z3950::Simple2ZOOM;
 $s2z = new Net::Z3950::Simple2ZOOM("somefile.xml");
 $s2z-&gt;launch_server("someServer", @ARGV);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Net::Z3950::Simple2ZOOM&quot; module provides all the application logic of a generic &quot;Swiss Army Gateway&quot; between Z39.50 and SRU. It is used by the &quot;simple2zoom&quot; program, and there is probably no good reason to make any other program to use it. For that reason, this library-level documentation is more than usually terse.</p>
<p>The library has only two public entry points: the new() constructor and the launch_server() method. The synopsis above shows how they are used: a Simple2ZOOM object is created using new(), then the launch_server() method is invoked on it to -- get ready for a big surprise here -- launch the server. (In fact, this synopsis is essentially the whole of the code of the &quot;simple2zoom&quot; program. All the work happens inside the library.)</p> <h2>METHODS</h2> <h3>new($configFile)</h3>
<pre> $s2z = new Net::Z3950::Simple2ZOOM(&quot;somefile.xml&quot;);
</pre>
<p>Creates and returns a new Simple2ZOOM object, configured according to the XML file $configFile that is the only argument. The format of this file is described in &quot;Net::Z3950::Simple2ZOOM::Config&quot;.</p> <h3>launch_server($label, @ARGV)</h3>
<pre> $s2z-&gt;launch_server(&quot;someServer&quot;, @ARGV);
</pre>
<p>Launches the Simple2ZOOM server: this method never returns. The $label string is used in logging, and the @ARGV vector of command-line arguments is interpreted by the YAZ backend server as described at http://www.indexdata.dk/yaz/doc/server.invocation.tkl</p> <h2>SEE ALSO</h2>
<p>The &quot;simple2zoom&quot; program.</p>
<p>The &quot;Net::Z3950::Simple2ZOOM::Config&quot; manual for the configuration-file format.</p>
<p>The &quot;Net::Z3950::SimpleServer&quot; module.</p>
<p>The &quot;ZOOM&quot; module (in the &quot;Net::Z3950::ZOOM&quot; distribution).</p> <h2>AUTHOR</h2>
<p>Sebastian Hammer &lt;quinn@indexdata.com&gt;</p>
<p>Mike Taylor &lt;mike@indexdata.com&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2007 by Index Data.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
