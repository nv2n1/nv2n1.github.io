---
title: "SCGI(3)"
name: "scgi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scgi/"
description: "SCGI – for implementing an SCGI interface for an application server"
---

<p>SCGI – for implementing an SCGI interface for an application server</p> <h2>SYNOPISIS</h2>
<pre>  use SCGI;
  use IO::Socket;
  
  my $socket = IO::Socket::INET-&gt;new(Listen =&gt; 5, ReuseAddr =&gt; 1, LocalPort =&gt; 8080)
    or die &quot;cannot bind to port 8080: $!&quot;;
  
  my $scgi = SCGI-&gt;new($socket, blocking =&gt; 1);
  
  while (my $request = $scgi-&gt;accept) {
    $request-&gt;read_env;
    read $request-&gt;connection, my $body, $request-&gt;env-&gt;{CONTENT_LENGTH};
    # 
    print $request-&gt;connection &quot;Content-Type: text/plain\n\nHello!\n&quot;;
  }
</pre> <h2>DESCRIPTION</h2> <h3>public methods</h3>
<dl> 
<dt>new</dt> 
<dd>Takes a socket followed by a set of options (key value pairs) and returns a new SCGI listener. Currently the only supported option is blocking, to indicate that the socket blocks and that the library should not treat it accordingly. By default blocking is false. (NOTE: blocking is now a named rather than positional parameter. Using as a positional parameter will produce a warning in this version and will throw an exception in the next version).</dd> 
<dt>accept</dt> 
<dd>Accepts a connection from the socket and returns an &quot;SCGI::Request&quot; for it.</dd> 
<dt>socket</dt> 
<dd>Returns the socket that was passed to the constructor.</dd> 
<dt>blocking</dt> 
<dd>Returns true if it was indicated that the socket should be blocking when the SCGI object was created.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>The SCGI Apache2 module had a bug (for me at least), which resulted in segmentation faults. This appeared after version 1.2 (the version in Debian Sarge) and was fixed in 1.10.</p>
<p>The SCGI Apache2 module has a bug where certain headers can be repeated. This is still present in version 1.10. A patch has been accepted and this issue should be resolved in the next release. This modulenow issues a warning on a repeated header, rather than throwing an exception as in the previous version.</p> <h2>AUTHOR</h2>
<p>Thomas Yandell &lt;mailto:tom+scgi@vipercode.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005, 2006 Viper Code Limited. All rights reserved.</p> <h2>LICENSE</h2>
<p>This file is part of SCGI (perl SCGI library).</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
