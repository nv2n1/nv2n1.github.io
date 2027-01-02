---
title: "IO::All::LWP(3)"
name: "io-all-lwp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-all-lwp/"
description: "IO::All::LWP – IO::All interface to LWP"
---

<p>IO::All::LWP – IO::All interface to LWP</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::All;
    "hello world\n" &gt; io('ftp://localhost/test/x');   # save to FTP
    $content &lt; io('http://example.org');              # GET webpage
    io('http://example.org') &gt; io('index.html');      # save webpage</code></pre><h2>DESCRIPTION</h2>
<p>This module acts as glue between IO::All and LWP, so that files can be read and written through the network using the convenient &lt;IO:All&gt; interface. Note that this module is not &quot;use&quot;d directly: you just use IO::All, which knows when to autoload IO::All::HTTP, IO::All::HTTPS, IO::All::FTP, or IO::All::Gopher, which implement the specific protocols based on IO::All::LWP.</p> <h2>EXECUTION MODEL</h2>
<p><b>GET requests</b>. When the IO::All object is opened, the URI is fetched and stored by the object in an internal file handle. It can then be accessed like any other file via the IO::All methods and operators, it can be tied, etc.</p>
<p><b>PUT requests</b>. When the IO::All object is opened, an internal file handle is created. It is possible to that file handle using the various IO::All methods and operators, it can be tied, etc. If $io-&gt;put is not called explicitly, when the IO::All object is closed, either explicitly via $io-&gt;close or automatically upon destruction, the actual PUT request is made.</p>
<p>The bad news is that the whole file is stored in memory after getting it or before putting it. This may cause problems if you are dealing with multi-gigabyte files!</p> <h2>METHODS</h2>
<p>The simplest way of doing things is via the overloaded operators &gt; and &lt;, as shown in the SYNOPSIS. These take care of automatically opening and closing the files and connections as needed. However, various methods are available to provide a finer degree of control.</p>
<p>This is a subclass of IO::All. In addition to the inherited methods, the following methods are available:</p>
<ul> <li>ua <p>Set or get the user agent object (LWP::UserAgent or a subclass). If called with a list, the list is passed to LWP::UserAgent-&gt;new. If called with an object, the object is used directly as the user agent. Note that there is a default user agent if no user agent is specified.</p> </li> <li>uri <p>Set or get the URI. It can take either a URI object or a string, and it returns an URI object. Note that calling this method overrides the user and password fields, because URIs can contain authentication information.</p> </li> <li>user <p>Set or get the user name for authentication. Note that the user name (and the password) can also be set as part of the URL, as in &quot;http://me:secret@example.com/&quot;.</p> </li> <li>password <p>Set or get the password for authentication. Note that the password can also be set as part of the URL, as discussed above.</p> </li> <li>get <p>GET the current URI using LWP. Or, if called with an HTTP::Request object as a parameter, it does that request instead. It returns the HTTP::Response object.</p> </li> <li>put <p>PUT to the current URI using LWP. If called with an HTTP::Request object, it does that request instead. If called with a scalar, it PUTs that as the content to the current URI, instead of the current accumulated content.</p> </li> <li>response <p>Return the HTTP::Response object.</p> </li> <li>request <p>Does an LWP request. It requires an HTTP::Request object as a parameter. Returns an HTTP::Response object.</p> </li> <li>open <p>Overrides the &quot;open&quot; method from IO::All. It takes care of GETting the content, or of setting up the internal buffer for PUTting. Just like the &quot;open&quot; method from IO::All, it can take a mode: '&lt;' for GET and '&gt;' for PUT.</p> </li> <li>close <p>Overrides the &quot;close&quot; method from IO::All. It takes care of PUTting the content.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>This module uses LWP for all the heavy lifting. It also requires perl-5.8.0 or a more recent version.</p> <h2>SEE ALSO</h2>
<p>IO::All, LWP, IO::All::HTTP, IO::All::FTP.</p> <h2>AUTHORS</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt; and Brian Ingerson &lt;ingy@cpan.org&gt;</p>
<p>Thanks to Sergey Gleizer for the ua method.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007. Ivan Tubert-Brohman and Brian Ingerson. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
