---
title: "SOAP::Lite::Packager(3)"
name: "soap-lite-packager"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-lite-packager/"
description: "SOAP::Lite::Packager – this class is an abstract class which allows for multiple types of packaging agents such as MIME and DIME."
---

<p>SOAP::Lite::Packager – this class is an abstract class which allows for multiple types of packaging agents such as MIME and DIME.</p> <h2>DESCRIPTION</h2>
<p>The SOAP::Lite::Packager class is responsible for managing a set of &quot;parts.&quot; Parts are additional pieces of information, additional documents, or virtually anything that needs to be associated with the SOAP Envelope/payload. The packager then will take these parts and encode/decode or &quot;package&quot;/&quot;unpackage&quot; them as they come and go over the wire.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Instantiates a new instance of a SOAP::Lite::Packager.</dd> 
<dt>parts</dt> 
<dd>Contains an array of parts. The contents of this array and their types are completely dependent upon the Packager being used. For example, when using MIME, the content of this array is MIME::Entity's.</dd> 
<dt>push_part</dt> 
<dd>Adds a part to set of parts managed by the current instance of SOAP::Lite::Packager.</dd> 
<dt>parser</dt> 
<dd>Returns the parser used to parse attachments out of a data stream.</dd> 
<dt>headers_http</dt> 
<dd>This is a hook into the HTTP layer. It provides a way for a packager to add and/or modify HTTP headers in a request/response. For example, most packaging layers will need to override the Content-Type (e.g. multipart/related, or application/dime).</dd>
</dl> <h2>ABSTRACT METHODS</h2>
<p>If you wish to implement your own SOAP::Lite::Packager, then the methods below must be implemented by you according to the prescribed input and output requirements.</p>
<dl> 
<dt><b>package()</b></dt> 
<dd>The &quot;package&quot; subroutine takes as input the SOAP envelope in string/SCALAR form. This will serve as the content of the root part. The packager then encapsulates the envelope with the parts contained within &quot;parts&quot; and returns the properly encapsulated envelope in string/SCALAR form.</dd> 
<dt><b>unpackage()</b></dt> 
<dd>The &quot;unpackage&quot; subroutines takes as input raw data that needs to be parsed into a set of parts. It is responsible for extracting the envelope from the input, and populating &quot;parts&quot; with an ARRAY of parts extracted from the input. It then returns the SOAP Envelope in string/SCALAR form so that SOAP::Lite can parse it.</dd>
</dl> <h2>SUPPORTED PACKAGING FORMATS</h2> <h3>SOAP::Lite::Packager::MIME</h3>
<p>&quot;SOAP::Lite::Packager::MIME&quot; utilizes MIME::Tools to provides the ability to send and receive Multipart/Related and Multipart/Form-Data formatted requests and responses.</p>
<p><i>MIME METHODS</i></p>
<p>The following methods are used when composing a MIME formatted message.</p>
<dl> 
<dt>transfer_encoding</dt> 
<dd>The value of the root part's Content-Transfer-Encoding MIME Header. Default is: 8bit.</dd> 
<dt>env_id</dt> 
<dd>The value of the root part's Content-Id MIME Header. Default is: &lt;main_envelope&gt;.</dd> 
<dt>env_location</dt> 
<dd>The value of the root part's Content-Location MIME Header. Default is: /main_envelope.</dd> 
<dt>env_type</dt> 
<dd>The value of the root part's Content-Type MIME Header. Default is: text/xml.</dd>
</dl>
<p><i>OPTIMIZING THE MIME PARSER</i></p>
<p>The use of attachments can often result in a heavy drain on system resources depending upon how your MIME parser is configured. For example, you can instruct the parser to store attachments in memory, or to use temp files. Using one of the other can affect performance, disk utilization, and/or reliability. Therefore you should consult the following URL for optimization techniques and trade-offs:</p>
<p>http://search.cpan.org/dist/MIME-tools/lib/MIME/Parser.pm#OPTIMIZING_YOUR_PARSER</p>
<p>To modify the parser's configuration options consult the following code sample, which incidentally shows how to minimize memory utilization:</p>

<pre>  my $packager = SOAP::Lite::Packager::MIME-&gt;new;
  # $packager-&gt;parser-&gt;decode_headers(1); # no difference
  # $packager-&gt;parser-&gt;extract_nested_messages(1); # no difference
  $packager-&gt;parser-&gt;output_to_core(0); # much less memory
  $packager-&gt;parser-&gt;tmp_to_core(0); # much less memory
  $packager-&gt;parser-&gt;tmp_recycling(0); # promotes faster garbage collection
  $packager-&gt;parser-&gt;use_inner_files(1); # no difference
  my $client = SOAP::Lite-&gt;uri($NS)-&gt;proxy($URL)-&gt;packager($packager);
  $client-&gt;someMethod();
</pre>
<p><i>CLIENT SIDE EXAMPLE</i></p>
<p>The following code sample shows how to use attachments within the context of a SOAP::Lite client.</p>

<pre>  #!/usr/bin/perl
  use SOAP::Lite;
  use MIME::Entity;
  my $ent = build MIME::Entity
    Type        =&gt; &quot;text/plain&quot;,
    Path        =&gt; &quot;attachment.txt&quot;,
    Filename    =&gt; &quot;attachment.txt&quot;,
    Disposition =&gt; &quot;attachment&quot;;
  $NS = &quot;urn:Majordojo:TemperatureService&quot;;
  $HOST = &quot;http://localhost/cgi-bin/soaplite.cgi&quot;;
  my $client = SOAP::Lite
    -&gt;packager(SOAP::Lite::Packager::MIME-&gt;new)
    -&gt;parts([ $ent ])
    -&gt;uri($NS)
    -&gt;proxy($HOST);
  $response = $client-&gt;c2f(SOAP::Data-&gt;name(&quot;temperature&quot; =&gt; '100'));
  print $response-&gt;valueof('//c2fResponse/foo');
</pre>
<p><i>SERVER SIDE EXAMPLE</i></p>
<p>The following code shows how to use attachments within the context of a CGI script. It shows how to read incoming attachments, and to return attachments to the client.</p>

<pre>  #!/usr/bin/perl -w
  use SOAP::Transport::HTTP;
  use MIME::Entity;
  SOAP::Transport::HTTP::CGI
    -&gt;packager(SOAP::Lite::Packager::MIME-&gt;new)
    -&gt;dispatch_with({'urn:Majordojo:TemperatureService' =&gt; 'TemperatureService'})
    -&gt;handle;
  BEGIN {
    package TemperatureService;
    use vars qw(@ISA);
    @ISA = qw(Exporter SOAP::Server::Parameters);
    use SOAP::Lite;
    sub c2f {
      my $self = shift;
      my $envelope = pop;
      my $temp = $envelope-&gt;dataof(&quot;//c2f/temperature&quot;);
      use MIME::Entity;
      my $ent = build MIME::Entity
        Type        =&gt; &quot;text/plain&quot;,
        Path        =&gt; &quot;printenv&quot;,
        Filename    =&gt; &quot;printenv&quot;,
        Disposition =&gt; &quot;attachment&quot;;
      # read attachments
      foreach my $part (@{$envelope-&gt;parts}) {
        print STDERR &quot;soaplite.cgi: attachment found! (&quot;.ref($part).&quot;)\n&quot;;
        print STDERR &quot;soaplite.cgi: contents =&gt; &quot;.$part-&gt;stringify.&quot;\n&quot;;
      }
      # send attachments
      return SOAP::Data-&gt;name('convertedTemp' =&gt; (((9/5)*($temp-&gt;value)) + 32)),
        $ent;
    }
  }
</pre> <h3>SOAP::Lite::Packager::DIME</h3>
<p>TODO</p> <h2>SEE ALSO</h2>
<p>MIME::Tools, DIME::Tools</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2007 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Byrne Reese</p>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p>
