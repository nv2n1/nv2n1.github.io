---
title: "SCGI::Request(3)"
name: "scgi-request"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scgi-request/"
description: "SCGI::Request – the part of the SCGI protocol that reads the environment"
---

<p>SCGI::Request – the part of the SCGI protocol that reads the environment</p> <h2>SYNOPISIS</h2>
<pre>  # $request got from SCGI
  $request-&gt;read_env;
  
  read $request-&gt;connection, my $body, $request-&gt;env-&gt;{CONTENT_LENGTH};
</pre> <h2>DESCRIPTION</h2>
<p>This module implements the part of the SCGI protocol that reads the environment. All that remains after this is the content of the request. The protocol and this module guarantee that there will be a CONTENT_LENGTH for the body of the request in the environment.</p> <h3>public methods</h3>
<dl> 
<dt>read_env</dt> 
<dd>Read the environment in a blocking or non-blocking manner, per parameter to &quot;SCGI-&quot;new&gt;. Returns true if it has finished.</dd> 
<dt>env</dt> 
<dd>Gets the environment for this request after it has been read. This will return undef until &quot;read_env&quot; or &quot;sysread_env&quot; has been called and returned true.</dd> 
<dt>connection</dt> 
<dd>Returns the open connection to the client.</dd> 
<dt>close</dt> 
<dd>Closes the connection.</dd> 
<dt>blocking</dt> 
<dd>Returns true if the connection is blocking.</dd> 
<dt>set_blocking</dt> 
<dd>If boolean argument is true turns on blocking, otherwise turns it off.</dd>
</dl> <h3>private methods</h3>
<dl> 
<dt>_new</dt> 
<dd>Creates a new SCGI::Request. This is used by SCGI in the &quot;accept&quot; method, so if you are considering using this, use that instead.</dd> 
<dt>_decode_env</dt> 
<dd>Takes the encoded environment as a string and sets the env ready for access with &quot;env&quot;.</dd> 
<dt>_set_env</dt> 
<dd>Sets the environment for this request.</dd> 
<dt>_blocking_read_env</dt> 
<dd>Reads and decodes the environment in one go. Returns true on success, raises an exception on failiure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Yandell &lt;mailto:tom+scgi@vipercode.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005, 2006 Viper Code Limited. All rights reserved.</p> <h2>LICENSE</h2>
<p>This file is part of SCGI (perl SCGI library).</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
