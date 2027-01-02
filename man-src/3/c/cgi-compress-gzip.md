---
title: "CGI::Compress::Gzip(3)"
name: "cgi-compress-gzip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-compress-gzip/"
description: "CGI::Compress::Gzip – CGI with automatically compressed output"
---

<p>CGI::Compress::Gzip – CGI with automatically compressed output</p> <h2>LICENSE</h2>
<p>Copyright 2006-2007 Clotho Advanced Media, Inc., &lt;cpan@clotho.com&gt;</p>
<p>Copyright 2007-2008 Chris Dolan &lt;cdolan@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SYNOPSIS</h2>
<pre><code>   use CGI::Compress::Gzip;
  
   my $cgi = new CGI::Compress::Gzip;
   print $cgi-&gt;header();
   print "&lt;html&gt; ...";</code></pre><p>See the CAVEATS section below!</p><h2>DESCRIPTION</h2>
<p>CGI::Compress::Gzip extends the CGI module to auto-detect whether the client browser wants compressed output and, if so and if the script chooses HTML output, apply gzip compression on any content header for STDOUT. This module is intended to be a drop-in replacement for CGI.pm.</p>
<p>Apache mod_perl users may wish to consider the Apache::Compress or Apache::GzipChain modules, which allow more transparent output compression than this module can provide. However, as of this writing those modules are more aggressive about compressing, regardless of Content-Type.</p> <h3>Headers</h3>
<p>At the time that a header is requested, CGI::Compress::Gzip checks the HTTP_ACCEPT_ENCODING environment variable (passed by Apache). If this variable includes the flag &quot;gzip&quot; and the outgoing mime-type is &quot;text/*&quot;, then gzipped output is preferred. [the default mime-type selection of text/* can be changed by subclassing -- see below] The header is altered to add the &quot;Content-Encoding: gzip&quot; flag which indicates that compression is turned on.</p>
<p>Naturally, it is crucial that the CGI application output nothing before the header is printed. If this is violated, things will go badly.</p> <h3>Compression</h3>
<p>When the header is created, this module sets up a new filehandle to accept data. STDOUT is redirected through that filehandle. The new filehandle passes data verbatim until it detects the end of the CGI header. At that time, it switches over to Gzip output for the remainder of the CGI run.</p>
<p>Note that the Zlib library on which this code is ultimately based requires a fileno for the output filehandle. Where the output filehandle is faked (i.e. in mod_perl), we instead use in-memory compression. This is more wasteful of RAM, but it is the only solution I've found (and it is one shared by the Apache::* compression modules).</p>
<p>Debugging note: if you set <b>$CGI::Compress::Gzip::global_give_reason</b><b></b> to a true value, then this module will add an HTTP header entry called <b>X-non-gzip-reason</b> with an explanation of why it chose not to gzip the output stream.</p> <h3>Buffering</h3>
<p>The Zlib library introduces latencies. In some cases, this module may delay output until the CGI object is garbage collected, presumably at the end of the program. This buffering can be detrimental to long-lived programs which are supposed to have incremental output, causing browser timeouts. To compensate, compression is automatically disabled when autoflush (i.e. the $| variable) is set to true. Future versions may try to enable autoflushing on the Zlib filehandles, if possible [Help wanted].</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>$pkg-&gt;new([CGI ARGS])</dt> 
<dd>Create a new object. This resets the environment before creating a CGI.pm object. This should not be called more than once per script run! All arguments are passed to the parent class.</dd> 
<dt>$pkg-&gt;useCompression($boolean)</dt> 
 
<dt>$self-&gt;useCompression($boolean)</dt> 
<dd>This can be used as a class method or an instance method. The former is included for backward compatibility, and is NOT recommended. As a class method, this changes the default value. As an instance method it affects only the specified instance. <p>Turn compression on/off for the target. If turned on, compression will be used only if the prerequisite compression libraries are available and if the client browser requests compression.</p> <p>Defaults to on.</p> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$self-&gt;useFileHandle($filehandle)</dt> 
<dd>Manually set the output filehandle. Because of limitations of Zlib, this MUST be a real filehandle (with valid results from <b>fileno()</b>) and not a pseudo filehandle like IO::String. <p>If this is not set, STDOUT is used.</p> </dd> 
<dt>$self-&gt;isCompressibleType($content_type)</dt> 
<dd>Given a MIME type (with possible charset attached), return a boolean indicating if this media type is a good candidate for compression. This implementation is simply:  <pre>    return $type =~ /^text\//;
    </pre> <p>Subclasses may wish to override this method to apply different criteria.</p> </dd> 
<dt>$self-&gt;header([HEADER ARGS])</dt> 
<dd>Overrides the header() method in CGI. <p>Return a CGI header with the compression flags set properly. Returns an empty string is a header has already been printed.</p> <p>This method engages the Gzip output by fiddling with the default output filehandle. All subsequent output via usual Perl <b>print()</b> will be automatically gzipped except for this header (which must go out as plain text).</p> <p>Any arguments will be passed on to CGI::header. This method should NOT be called if you don't want your header or STDOUT to be fiddled with.</p> </dd> 
<dt>$self-&gt;<b>DESTROY()</b></dt> 
<dd>Override the CGI destructor so we can close the Gzip output stream, if there is one open.</dd>
</dl> <h2>CAVEATS</h2> <h3>Apache::Registry</h3>
<p>Under Apache::Registry, global variables may not go out of scope in time. This may causes timing bugs, since this module makes use of the <b>DESTROY()</b> method. To avoid this issue, make sure your CGI object is stored in a scoped variable.</p>

<pre>   # BROKEN CODE
   use CGI::Compress::Gzip;
   $q = CGI::Compress::Gzip-&gt;new;
   print $q-&gt;header;
   print &quot;Hello, world\n&quot;;
   
   # WORKAROUND CODE
   use CGI::Compress::Gzip;
   do {
     my $q = CGI::Compress::Gzip-&gt;new;
     print $q-&gt;header;
     print &quot;Hello, world\n&quot;;
   }
</pre> <h3>Filehandles</h3>
<p>This module works by changing the default filehandle. It does not change STDOUT at all. As a consequence, your programs should call &quot;print&quot; without a filehandle argument.</p>

<pre>   # BROKEN CODE
   use CGI::Compress::Gzip;
   my $q = CGI::Compress::Gzip-&gt;new;
   print STDOUT $q-&gt;header;
   print STDOUT &quot;Hello, world\n&quot;;
   
   # WORKAROUND CODE
   use CGI::Compress::Gzip;
   my $q = CGI::Compress::Gzip-&gt;new;
   print $q-&gt;header;
   print &quot;Hello, world\n&quot;;
</pre>
<p>Future versions may steal away STDOUT and replace it with the compression filehandle, but that seemed too risky for this version.</p> <h3>Header Munging</h3>
<p>When sending compressed output, the HTTP headers must remain uncompressed. So, this module goes to great effort to keep the headers and body separate. That has led to <b>CGI::header()</b> emulation code that is a little brittle. Most potential problems arise because STDOUT gets tweaked as soon as <b>header()</b> is called.</p>
<p>If you use the CGI.pm <b>header()</b> API as specified in CGI.pm, then all should go well. But if you do anything unusual, this module may break. For example:</p>

<pre>   # BROKEN CODE
   use CGI::Compress::Gzip;
   my $q = CGI::Compress::Gzip-&gt;new;
   print &quot;Set-Cookie: foo=bar\n&quot; . $q-&gt;header;
   print &quot;Hello, world\n&quot;;
   # WORKAROUND 1 (preferred)
   use CGI::Compress::Gzip;
   my $q = CGI::Compress::Gzip-&gt;new;
   print $q-&gt;header(&quot;-Set_Cookie&quot; =&gt; &quot;foo=bar&quot;);
   print &quot;Hello, world\n&quot;;
   # WORKAROUND 2
   use CGI::Compress::Gzip;
   my $q = CGI::Compress::Gzip-&gt;new;
   print &quot;Set-Cookie: foo=bar\n&quot;;
   print $q-&gt;header;
   print &quot;Hello, world\n&quot;;
</pre>
<p>Future versions could try to parse the header to look for its end rather than insisting that the printed version match the version returned by <b>header()</b>. Patches would be very welcome.</p> <h2>SEE ALSO</h2>
<p>CGI::Compress::Gzip depends on CGI and IO::Zlib. Similar functionality is available from mod_gzip, Apache::Compress or Apache::GzipChain, however all of those require changes to the webserver configuration.</p> <h2>AUTHOR</h2>
<p>Chris Dolan</p>
<p>This module was originally developed by me at Clotho Advanced Media Inc. Now I maintain it in my spare time.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Clotho greatly appreciates the assistance and feedback the community has extended to help refine this module.</p>
<p>Thanks to Rhesa Rozendaal who noticed the -Type omission in v0.17.</p>
<p>Thanks to Laga Mahesa who did some Windows testing and experimentation.</p>
<p>Thanks to Slaven Rezic who 1) found several header handling bugs, 2) discovered the Apache::Registry and Filehandle caveats, 3) provided a patch incorporated into v0.17, and 4) persisted with smoke tests that reproduced the envvar problem fixed in v0.23.</p>
<p>Thanks to Jan Willamowius who found a header handling bug.</p>
<p>Thanks to Andreas J. Koenig and brian d foy for module naming advice.</p> <h2>HELP WANTED</h2>
<p>If you like this module, please help by testing on Windows or in a &quot;FastCGI&quot; environment, since I have neither available for easy testing.</p>
<p>Personally, I don't use this module much anymore as all of my work is on Catalyst and mod_perl now.</p>
