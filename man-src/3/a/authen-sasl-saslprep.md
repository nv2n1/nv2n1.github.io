---
title: "Authen::SASL::SASLprep(3)"
name: "authen-sasl-saslprep"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-saslprep/"
description: "Authen::SASL::SASLprep – A Stringprep Profile for User Names and Passwords (RFC 4013)"
---

<p>Authen::SASL::SASLprep – A Stringprep Profile for User Names and Passwords (RFC 4013)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL::SASLprep;
  $output_query = saslprep $input;
  $output_stored = saslprep $stored;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the <i>SASLprep</i> specification, which describes how to prepare Unicode strings representing user names and passwords for comparison. SASLprep is a profile of the stringprep algorithm.</p> <h2>FUNCTIONS</h2>
<p>This module implements a single function, &quot;saslprep&quot;, which is exported by default.</p>
<dl> 
<dt><b>saslprep($input, [$stored]</b></dt> 
<dd>Processes $input according to the <i>SASLprep</i> specification and returns the result. <p>If $input contains characters not allowed for <i>SASLprep</i>, it throws an exception (so use &quot;eval&quot; if necessary).</p> <p>If the boolean parameter $stored is true, an exception is also thrown when characters are not allowed for stored strings (i.e., when characters are unassigned in Unicode 3.2). The default is to prepare query strings, in which unassigned characters are allowed.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Claus Faerber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2009-2016 Claus Faerber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Unicode::Stringprep, RFC 4013 &lt;http://www.ietf.org/rfc/rfc4013.txt&gt;</p>
