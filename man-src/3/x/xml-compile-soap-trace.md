---
title: "XML::Compile::SOAP::Trace(3)"
name: "xml-compile-soap-trace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-trace/"
description: "XML::Compile::SOAP::Trace – help displaying trace details."
---

<p>XML::Compile::SOAP::Trace – help displaying trace details.</p> <h2>SYNOPSIS</h2>
<pre><code> my ($answer, $trace) = $call-&gt;(%params);
 # now $trace is a XML::Compile::SOAP::Trace
 my $req = $trace-&gt;request;   # HTTP message which was sent
 my $res = $trace-&gt;response;  # HTTP message received
 my $start = $trace-&gt;date;
 my $dura  = $trace-&gt;elapse;
 $trace-&gt;printTimings;
 $trace-&gt;printErrors;
 $trace-&gt;printTimings(\*STDERR);
 $trace-&gt;printRequest(pretty_print =&gt; 1);
 $trace-&gt;printResponse;</code></pre><h2>DESCRIPTION</h2>
<p>This help module simplifies user access to the trace data, as produced by a SOAP call (client side).</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>XML::Compile::SOAP::Trace-&gt;<b>new</b>(%options)</dt> 
<dd>Called by the SOAP call implementation; not for normal users.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>date</b>()</dt> 
<dd>Returns the date string which represent the moment that the call was initiated.</dd> 
<dt>$obj-&gt;<b>elapse</b>( [$kind] )</dt> 
<dd>Returns the time in seconds (with hires, sub-second detail) of a part of the SOAP communication. Some values may be &quot;undef&quot;. Elapse without argument will return the total time elapsed. <p>As KINDs are defined &quot;encode&quot; (the time required by the translator build by XML::Compile::Schema to translate Perl into an XML::LibXML tree), &quot;transport&quot;, and &quot;decode&quot; (from XML::LibXML tree into Perl)&gt;. The transport components are also provided separately, as &quot;stringify&quot; (by XML::LibXML to convert a tree into text), &quot;connect&quot; (for the network message exchange by HTTP::Daemon), and &quot;parse&quot; (parsing answer string into XML)</p> <p>See <b>printTimings()</b>.</p> <p>example:</p>  <pre> print $trace-&gt;elapse('decode');
    </pre> </dd> 
<dt>$obj-&gt;<b>error</b>( [$error] )</dt> 
<dd>Often contains an error message, when something went wrong. The message is returned as Log::Report::Exception. Only the first error is returned, use <b>errors()</b> to get all. <p>[2.31] When an $error is provided, it is added to the internal list of errors. The $error parameter may be a Log::Report::Exception, a Log::Report::Message or a simple string.</p> </dd> 
<dt>$obj-&gt;<b>errors</b>()</dt> 
<dd>[2.31] Return all errors, which are Log::Report::Exception objects. See also <b>error()</b>.</dd> 
<dt>$obj-&gt;<b>request</b>()</dt> 
<dd>Returns the HTTP::Request object used for this SOAP call. This might be quite useful during debugging, because a lot of the processing is hidden for the user... but you may want to see or log what is actually begin send.</dd> 
<dt>$obj-&gt;<b>response</b>()</dt> 
<dd>Returns the HTTP::Response object, returned by the remote server. In some erroneous cases, the client library will create an error response without any message was exchanged.</dd> 
<dt>$obj-&gt;<b>responseDOM</b>()</dt> 
<dd>Returns the XML::LibXML::Document top node of the response: the parsed text of the content of the received HTTP message.</dd> 
<dt>$obj-&gt;<b>start</b>()</dt> 
<dd>Returns the (platform dependent) time value which represent the moment that the call was initiated. See Time::HiRes method &quot;time&quot;.</dd>
</dl> <h3>Printing</h3>
<dl> 
<dt>$obj-&gt;<b>printErrors</b>( [$fh] )</dt> 
<dd>The filehandle defaults to STDERR. <p>If you want to see more output, try adding &quot;&lt;use Log::Report mode =&quot; 3;&gt;&gt;</p> </dd> 
<dt>$obj-&gt;<b>printRequest</b>( [$fh], %options )</dt> 
<dd> <pre> -Option      --Default
  pretty_print  0
    </pre> </dd>
</dl> <dl> 
<dt>pretty_print =&gt; 0|1|2</dt> 
<dd>Use XML::Compile::Transport::compileClient(xml_format) if you want the messages to be shown readible. The digits reflect XML::LibXML format settings: '0' is unchanged, '1' will show indented formatting, and '2' has even more whitespace in it.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>printResponse</b>( [$fh], %options )</dt> 
<dd> <pre> -Option      --Default
  pretty_print  0
    </pre> </dd>
</dl> <dl> 
<dt>pretty_print =&gt; 0|1|2</dt> 
<dd>Use XML::Compile::Transport::compileClient(xml_format) if you want the messages to be shown readible.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>printTimings</b>( [$fh] )</dt> 
<dd>Print an overview on various timings to the selected filehandle.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
