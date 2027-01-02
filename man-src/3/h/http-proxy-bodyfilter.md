---
title: "HTTP::Proxy::BodyFilter(3)"
name: "http-proxy-bodyfilter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter/"
description: "HTTP::Proxy::BodyFilter – A base class for HTTP messages body filters"
---

<p>HTTP::Proxy::BodyFilter – A base class for HTTP messages body filters</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyFilter;
    use base qw( HTTP::Proxy::BodyFilter );
    # a simple modification, that may break things
    sub filter {
        my ( $self, $dataref, $message, $protocol, $buffer ) = @_;
        $$dataref =~ s/PERL/Perl/g;
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter class is used to create filters for HTTP request/response body data.</p> <h3>Creating a BodyFilter</h3>
<p>A BodyFilter is just a derived class that implements some methods called by the proxy. Of all the methods presented below, only filter() <b>must</b> be defined in the derived class.</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>The signature of the <b>filter()</b> method is the following:  <pre>    sub filter {
        my ( $self, $dataref, $message, $protocol, $buffer ) = @_;
        ...
    }
    </pre> <p>where $self is the filter object, $dataref is a reference to the chunk of body data received, $message is a reference to either a HTTP::Request or a HTTP::Response object, and $protocol is a reference to the LWP::Protocol protocol object.</p> <p>Note that this subroutine signature looks a lot like that of the call- backs of LWP::UserAgent (except that $message is either a HTTP::Request or a HTTP::Response object).</p> <p>$buffer is a reference to a buffer where some of the unprocessed data can be stored for the next time the filter will be called (see &quot;Using a buffer to store data for a later use&quot; for details). Thanks to the built-in HTTP::Proxy::BodyFilter::* filters, this is rarely needed.</p> <p>It is possible to access the headers of the message with &quot;$message-&gt;headers()&quot;. This HTTP::Headers object is the one that was sent to the client (if the filter is on the response stack) or origin server (if the filter is on the request stack). Modifying it in the filter() method is useless, since the headers have already been sent.</p> <p>Since $dataref is a <i>reference</i> to the data string, the referent can be modified and the changes will be transmitted through the filters that follows, until the data reaches its recipient.</p> <p>A HTTP::Proxy::BodyFilter object is a blessed hash, and the base class reserves only hash keys that start with &quot;_hpbf&quot;.</p> </dd> 
<dt><b>new()</b></dt> 
<dd>The constructor is defined for all subclasses. Initialisation tasks (if any) for subclasses should be done in the init() method (see below).</dd> 
<dt><b>init()</b></dt> 
<dd>This method is called by the new() constructeur to perform all initisalisation tasks. It's called once in the filter lifetime. <p>It receives all the parameters passed to new().</p> </dd> 
<dt><b>begin()</b></dt> 
<dd>Some filters might require initialisation before they are able to handle the data. If a begin() method is defined in your subclass, the proxy will call it before sending data to the filter() method. <p>It's called once per HTTP message handled by the filter, before data processing begins.</p> <p>The method signature is as follows:</p>  <pre>    sub begin {
        my ( $self, $message ) = @_
        ...
    }
    </pre> </dd> 
<dt><b>end()</b></dt> 
<dd>Some filters might require finalisation after they are finished handling the data. If a end() method is defined in your subclass, the proxy will call it after it has finished sending data to the filter() method. <p>It's called once per HTTP message handled by the filter, after all data processing is done.</p> <p>This method does not expect any parameters.</p> </dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method return a boolean value that indicate if the filter will modify the body data on the fly. <p>The default implementation returns a <i>true</i> value.</p> </dd>
</dl> <h3>Using a buffer to store data for a later use</h3>
<p>Some filters cannot handle arbitrary data: for example a filter that basically lowercases tag name will apply a simple regex such as &quot;s/&lt;\s*(\w+)([^&gt;]*)&gt;/&lt;\L$1\E$2&gt;/g&quot;. But the filter will fail is the chunk of data contains a tag that is cut before the final &quot;&gt;&quot;.</p>
<p>It would be extremely complicated and error-prone to let each filter (and its author) do its own buffering, so the HTTP::Proxy architecture handles this too. The proxy passes to each filter, each time it is called, a reference to an empty string ($buffer in the above signature) that the filter can use to store some data for next run.</p>
<p>When the reference is &quot;undef&quot;, it means that the filter cannot store any data, because this is the very last run, needed to gather all the data left in all buffers.</p>
<p>It is recommended to store as little data as possible in the buffer, so as to avoid (badly) reproducing what HTTP::Proxy::BodyFilter::complete does.</p>
<p>In particular, you have to remember that all the data that remains in the buffer after the last piece of data is received from the origin server will be sent back to your filter in one big piece.</p> <h3>The store and forward approach</h3>
<p>HTTP::Proxy implements a <i>store and forward</i> mechanism, for those filters which need to have the whole message body to work. It's enabled simply by pushing the HTTP::Proxy::BodyFilter::complete filter on the filter stack.</p>
<p>The data is stored in memory by the &quot;complete&quot; filter, which passes it on to the following filter once the full message body has been received.</p> <h3>Standard BodyFilters</h3>
<p>Standard HTTP::Proxy::BodyFilter classes are lowercase.</p>
<p>The following BodyFilters are included in the HTTP::Proxy distribution:</p>
<dl> 
<dt>lines</dt> 
<dd>This filter makes sure that the next filter in the filter chain will only receive complete lines. The &quot;chunks&quot; of data received by the following filters with either end with &quot;\n&quot; or will be the last piece of data for the current HTTP message body.</dd> 
<dt>htmltext</dt> 
<dd>This class lets you create a filter that runs a given code reference against text included in a HTML document (outside &quot;&lt;script&gt;&quot; and &quot;&lt;style&gt;&quot; tags). HTML entities are not included in the text.</dd> 
<dt>htmlparser</dt> 
<dd>Creates a filter from a HTML::Parser object.</dd> 
<dt>simple</dt> 
<dd>This class lets you create a simple body filter from a code reference.</dd> 
<dt>save</dt> 
<dd>Store the message body to a file.</dd> 
<dt>complete</dt> 
<dd>This filter stores the whole message body in memory, thus allowing some actions to be taken only when the full page has been received by the proxy.</dd> 
<dt>tags</dt> 
<dd>The HTTP::Proxy::BodyFilter::tags filter makes sure that the next filter in the filter chain will only receive complete tags. The current implementation is not 100% perfect, though.</dd>
</dl>
<p>Please read each filter's documentation for more details about their use.</p> <h2>USEFUL METHODS FOR SUBCLASSES</h2>
<p>Some methods are available to filters, so that they can eventually use the little knowledge they might have of HTTP::Proxy's internals. They mostly are accessors.</p>
<dl> 
<dt><b>proxy()</b></dt> 
<dd>Gets a reference to the HTTP::Proxy objects that owns the filter. This gives access to some of the proxy methods.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::HeaderFilter.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
