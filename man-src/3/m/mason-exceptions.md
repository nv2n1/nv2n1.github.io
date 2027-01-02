---
title: "Mason::Exceptions(3)"
name: "mason-exceptions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-exceptions/"
description: "Mason::Exceptions – Exception objects thrown by Mason"
---

<p>Mason::Exceptions – Exception objects thrown by Mason</p> <h2>DESCRIPTION</h2>
<p>This module creates the exception classes used by Mason. Mason only throws exception objects to communicate something specific to code catching the exception; otherwise it is content to die with a string.</p> <h2>EXCEPTIONS</h2>
<dl> 
<dt>Mason::Exception::Abort</dt> 
<dd>The &quot;$m-&gt;abort&quot; method was called. <p>Exceptions in this class contain the field &quot;aborted_value&quot;.</p> </dd> 
<dt>Mason::Exception::TopLevelNotFound</dt> 
<dd>The requested top level component passed to <b>exec()</b> could not be found. In a web environment, this could be used to determine that a 404 should be returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
