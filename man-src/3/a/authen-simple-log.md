---
title: "Authen::Simple::Log(3)"
name: "authen-simple-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-log/"
description: "Authen::Simple::Log – Simple log class"
---

<p>Authen::Simple::Log – Simple log class</p> <h2>SYNOPSIS</h2>
<pre><code>    $log = Authen::Simple::Log-&gt;new;
    $log-&gt;error($message);
    $log-&gt;warn($message);</code></pre><h2>DESCRIPTION</h2>
<p>Default log class for Authen::Simple</p> <h2>METHODS</h2>
<ul> <li>new <p>Constructor, takes no parameters.</p> </li> <li>debug (@) <p>Does nothing.</p> </li> <li>error (@) <p>Logs a error message to &quot;STDERR&quot;.</p> </li> <li>info (@) <p>Does nothing.</p> </li> <li>warn (@) <p>Logs a warning message to &quot;STDERR&quot; if $^W is true.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Authen::Simple</p>
<p>Authen::Simple::Adapter</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
