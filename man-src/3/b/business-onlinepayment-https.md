---
title: "Business::OnlinePayment::HTTPS(3)"
name: "business-onlinepayment-https"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-onlinepayment-https/"
description: "Business::OnlinePayment::HTTPS – Base class for HTTPS payment APIs"
---

<p>Business::OnlinePayment::HTTPS – Base class for HTTPS payment APIs</p> <h2>SYNOPSIS</h2>
<pre><code>  package Business::OnlinePayment::MyProcessor;
  use base qw(Business::OnlinePayment::HTTPS);
  
  sub submit {
      my $self = shift;
  
      #...
  
      # pass a list (order is preserved, if your gateway needs that)
      ( $page, $response, %reply_headers )
          = $self-&gt;https_get( field =&gt; 'value', ... );
  
      # or a hashref
      my %hash = ( field =&gt; 'value', ... );
      ( $page, $response_code, %reply_headers )
            = $self-&gt;https_get( \%hash );
  
      #...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for HTTPS based gateways, providing useful code for implementors of HTTPS payment APIs.</p>
<p>It depends on Net::HTTPS::Any, which in turn depends on Net::SSLeay _or_ ( Crypt::SSLeay and LWP::UserAgent ).</p> <h2>METHODS</h2>
<dl> 
<dt>https_get [ \%options ] HASHREF | FIELD =&gt; VALUE, ...</dt> 
<dd>Accepts parameters as either a hashref or a list of fields and values. In the latter case, ordering is preserved (see Tie::IxHash to do so when passing a hashref). <p>Returns a list consisting of the page content as a string, the HTTP response code and message (i.e. &quot;200 OK&quot; or &quot;404 Not Found&quot;), and a list of key/value pairs representing the HTTP response headers.</p> <p>The options hashref supports setting headers:</p>  <pre>  {
      headers =&gt; { 'X-Header1' =&gt; 'value', ... },
  }
    </pre> </dd> 
<dt>https_post [ \%options ] SCALAR | HASHREF | FIELD =&gt; VALUE, ...</dt> 
<dd>Accepts form fields and values as either a hashref or a list. In the latter case, ordering is preserved (see Tie::IxHash to do so when passing a hashref). <p>Also accepts instead a simple scalar containing the raw content.</p> <p>Returns a list consisting of the page content as a string, the HTTP response code and message (i.e. &quot;200 OK&quot; or &quot;404 Not Found&quot;), and a list of key/value pairs representing the HTTP response headers.</p> <p>The options hashref supports setting headers and Content-Type:</p>  <pre>  {
      headers =&gt; { 'X-Header1' =&gt; 'value', ... },
      Content-Type =&gt; 'text/namevalue',
  }
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Business::OnlinePayment, Net::HTTPS::Any</p>
