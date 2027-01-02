---
title: "Authen::CAS::Client(3)"
name: "authen-cas-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-cas-client/"
description: "Authen::CAS::Client – Provides an easy-to-use interface for authentication using JA-SIG's Central Authentication Service"
---

<p>Authen::CAS::Client – Provides an easy-to-use interface for authentication using JA-SIG's Central Authentication Service</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::CAS::Client;
  my $cas = Authen::CAS::Client-&gt;new( 'https://example.com/cas' );
  # generate an HTTP redirect to the CAS login URL
  my $r = HTTP::Response-&gt;new( 302 );
  $r-&gt;header( Location =&gt; $cas-&gt;login_url );
  # generate an HTTP redirect to the CAS logout URL
  my $r = HTTP::Response-&gt;new( 302 );
  $r-&gt;header( Location =&gt; $cas-&gt;logout_url );
  # validate a service ticket (CAS v1.0)
  my $r = $cas-&gt;validate( $service, $ticket );
  if( $r-&gt;is_success ) {
    print "User authenticated as: ", $r-&gt;user, "\n";
  }
  # validate a service ticket (CAS v2.0)
  my $r = $cas-&gt;service_validate( $service, $ticket );
  if( $r-&gt;is_success ) {
    print "User authenticated as: ", $r-&gt;user, "\n";
  }
  # validate a service/proxy ticket (CAS v2.0)
  my $r = $cas-&gt;proxy_validate( $service, $ticket );
  if( $r-&gt;is_success ) {
    print "User authenticated as: ", $r-&gt;user, "\n";
    print "Proxied through:\n";
    print "  $_\n"
      for $r-&gt;proxies;
  }
  # validate a service ticket and request a proxy ticket (CAS v2.0)
  my $r = $cas-&gt;service_validate( $server, $ticket, pgtUrl =&gt; $url );
  if( $r-&gt;is_success ) {
    print "User authenticated as: ", $r-&gt;user, "\n";
    unless( defined $r-&gt;iou ) {
      print "Service validation for proxying failed\n";
    }
    else {
      print "Proxy granting ticket IOU: ", $r-&gt;iou, "\n";
      ...
      # map IOU to proxy granting ticket via request to pgtUrl
      ...
      $r = $cas-&gt;proxy( $pgt, $target_service );
      if( $r-&gt;is_success ) {
        print "Proxy ticket issued: ", $r-&gt;proxy_ticket, "\n";
      }
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Authen::CAS::Client module provides a simple interface for authenticating users using JA-SIG's CAS protocol. Both CAS v1.0 and v2.0 are supported.</p> <h2>METHODS</h2> <h3>new $url [, %args]</h3>
<p>&quot;new()&quot; creates an instance of an &quot;Authen::CAS::Client&quot; object. $url refers to the CAS server's base URL. %args may contain the following optional parameter:</p>
<p><i>fatal =&gt; </i><i>$boolean</i><i></i></p>
<p>If this argument is true, the CAS client will &quot;die()&quot; when an error occurs and $@ will contain the error message. Otherwise an &quot;Authen::CAS::Client::Response::Error&quot; object will be returned. See Authen::CAS::Client::Response for more detail on response objects.</p> <h3>login_url $service [, %args]</h3>
<p>&quot;login_url()&quot; returns the CAS server's login URL which can be used to redirect users to start the authentication process. $service is the service identifier that will be used during validation requests. %args may contain the following optional parameters:</p>
<p><i>renew =&gt; </i><i>$boolean</i><i></i></p>
<p>This causes the CAS server to force a user to re-authenticate even if an SSO session is already present for that user.</p>
<p><i>gateway =&gt; </i><i>$boolean</i><i></i></p>
<p>This causes the CAS server to only rely on SSO sessions for authentication. If an SSO session is not available for the current user, validation will result in a failure.</p> <h3>logout_url [%args]</h3>
<p>&quot;logout_url()&quot; returns the CAS server's logout URL which can be used to redirect users to end authenticated sessions. %args may contain the following optional parameter:</p>
<p><i>url =&gt; </i><i>$url</i><i></i></p>
<p>If present, the CAS server will present the user with a link to the given URL once the user has logged out.</p> <h3>validate $service, $ticket [, %args]</h3>
<p>&quot;validate()&quot; attempts to validate a service ticket using the CAS v1.0 protocol. $service is the service identifier that was passed to the CAS server during the login process. $ticket is the service ticket that was received after a successful authentication attempt. Returns an appropriate Authen::CAS::Client::Response object. %args may contain the following optional parameter:</p>
<p><i>renew =&gt; </i><i>$boolean</i><i></i></p>
<p>This will cause the CAS server to respond with a failure if authentication validation was done via a CAS SSO session.</p> <h3>service_validate $service, $ticket [, %args]</h3>
<p>&quot;service_validate()&quot; attempts to validate a service ticket using the CAS v2.0 protocol. This is similar to &quot;validate()&quot;, but allows for greater flexibility when there is a need for proxying authentication to back-end services. The $service and $ticket parameters are the same as above. Returns an appropriate Authen::CAS::Client::Response object. %args may contain the following optional parameters:</p>
<p><i>renew =&gt; </i><i>$boolean</i><i></i></p>
<p>This will cause the CAS server to respond with a failure if authentication validation was done via a CAS SSO session.</p>
<p><i>pgtUrl =&gt; </i><i>$url</i><i></i></p>
<p>This tells the CAS server that a proxy ticket needs to be issued for proxying authentication to a back-end service. $url corresponds to a callback URL that the CAS server will use to verify the service's identity. Per the CAS specification, this URL must be HTTPS. If this verification fails, normal validation will occur, but a proxy granting ticket IOU will not be issued.</p>
<p>Also note that this call will block until the CAS server completes its service verification attempt. The returned proxy granting ticket IOU can then be used to retrieve the proxy granting ticket that was passed as a parameter to the given URL.</p> <h3>proxy_validate $service, $ticket [, %args]</h3>
<p>&quot;proxy_validate()&quot; is almost identical in operation to &quot;service_validate()&quot; except that both service tickets and proxy tickets can be used for validation and a list of proxies will be provided if proxied authentication has been used. The $service and $ticket parameters are the same as above. Returns an appropriate Authen::CAS::Client::Response object. %args may contain the following optional parameters:</p>
<p><i>renew =&gt; </i><i>$boolean</i><i></i></p>
<p>This is the same as described above.</p>
<p><i>pgtUrl =&gt; </i><i>$url</i><i></i></p>
<p>This is the same as described above.</p> <h3>proxy $pgt, $target</h3>
<p>&quot;proxy()&quot; is used to retrieve a proxy ticket that can be passed to a back-end service for proxied authentication. $pgt is the proxy granting ticket that was passed as a parameter to the &quot;pgtUrl&quot; specified in either &quot;service_validate()&quot; or &quot;proxy_validate()&quot;. $target is the service identifier for the back-end system that will be using the returned proxy ticket for validation. Returns an appropriate Authen::CAS::Client::Response object.</p> <h2>BUGS</h2>
<p>None are known at this time, but if you find one, please feel free to submit a report to the author.</p> <h2>AUTHOR</h2>
<p>jason hord &lt;pravus@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Authen::CAS::Client::Response</dt> 

</dl>
<p>More information about CAS can be found at JA-SIG's CAS homepage: &lt;http://www.ja-sig.org/products/cas/&gt;</p> <h2>LICENSE</h2>
<p>This software is information. It is subject only to local laws of physics.</p>
