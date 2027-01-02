---
title: "Net::OpenID::ClaimedIdentity(3)"
name: "net-openid-claimedidentity"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-claimedidentity/"
description: "Net::OpenID::ClaimedIdentity – A not-yet-verified OpenID identity"
---

<p>Net::OpenID::ClaimedIdentity – A not-yet-verified OpenID identity</p> <h2>VERSION</h2>
<p>version 1.18</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenID::Consumer;
  my $csr = Net::OpenID::Consumer-&gt;new;
  ....
  my $cident = $csr-&gt;claimed_identity("bradfitz.com")
    or die $csr-&gt;err;
  if ($AJAX_mode) {
    my $url = $cident-&gt;claimed_url;
    my $openid_server = $cident-&gt;identity_server;
    # ... return JSON with those to user agent (whose request was
    # XMLHttpRequest, probably)
  }
  if ($CLASSIC_mode) {
    my $check_url = $cident-&gt;check_url(
      delayed_return =&gt; 1,
      return_to      =&gt; "http://example.com/get-identity.app",
      trust_root     =&gt; "http://*.example.com/",
    );
    WebApp::redirect($check_url);
  }</code></pre><h2>DESCRIPTION</h2>
<p>After Net::OpenID::Consumer crawls a user's declared identity URL and finds openid.server link tags in the HTML head, you get this object. It represents an identity that can be verified with OpenID (the link tags are present), but hasn't been actually verified yet.</p> <h2>METHODS</h2>
<dl> 
<dt>$url = $cident-&gt;<b>claimed_url</b></dt> 
<dd>The URL, now canonicalized, that the user claims to own. You can't know whether or not they do own it yet until you send them off to the check_url, though.</dd> 
<dt>$id_server = $cident-&gt;<b>identity_server</b></dt> 
<dd>Returns the identity provider that will assert whether or not this claimed identity is valid, and sign a message saying so.</dd> 
<dt>$url = $cident-&gt;<b>delegated_url</b></dt> 
<dd>If the claimed URL is using delegation, this returns the delegated identity that will actually be sent to the identity provider.</dd> 
<dt>$version = $cident-&gt;<b>protocol_version</b></dt> 
<dd>Determines whether this identifier is to be verified by OpenID 1.1 or by OpenID 2.0. Returns 1 or 2 respectively. This will affect the way the &quot;check_url&quot; is constructed.</dd> 
<dt>$cident-&gt;<b>set_extension_args</b>($ns_uri, $args)</dt> 
<dd>If called before you access &quot;check_url&quot;, the arguments given in the hashref $args will be added to the request in the given extension namespace. For example, to use the Simple Registration (SREG) extension:  <pre>    $cident-&gt;set_extension_args(
        'http://openid.net/extensions/sreg/1.1',
        {
            required =&gt; 'email',
            optional =&gt; 'fullname,nickname',
            policy_url =&gt; 'http://example.com/privacypolicy.html',
        },
    );
    </pre> <p>Note that when making an OpenID 1.1 request, only the Simple Registration extension is supported. There was no general extension mechanism defined in OpenID 1.1, so SREG (with the namespace URI as in the example above) is supported as a special case. All other extension namespaces will be silently ignored when making a 1.1 request.</p> </dd> 
<dt>$url = $cident-&gt;<b>check_url</b>( %opts )</dt> 
<dd>Makes the URL that you have to somehow send the user to in order to validate their identity. The options to put in %opts are:</dd>
</dl> <dl> 
<dt>&quot;return_to&quot;</dt> 
<dd>The URL that the identity provider should redirect the user with either a verified identity signature -or- a setup_needed message (indicating actual interaction with the user is required before an assertion can be made). This URL may contain query parameters, and the identity provider must preserve them.</dd> 
<dt>&quot;trust_root&quot;</dt> 
<dd>The URL that you want the user to actually see and declare trust for. Your &quot;return_to&quot; URL must be at or below your trust_root. Sending the trust_root is optional, and defaults to your &quot;return_to&quot; value, but it's highly recommended (and prettier for users) to see a simple trust_root. Note that the trust root may contain a wildcard at the beginning of the host, like &quot;http://*.example.com/&quot;</dd> 
<dt>&quot;delayed_return&quot;</dt> 
<dd>If set to a true value, the check_url returned will indicate to the user's identity provider that it has permission to control the user's user-agent for awhile, giving them real pages (not just redirects) and lets them bounce around the identity provider site for a while until the requested assertion can be made, and they can finally be redirected back to your return_to URL above. <p>The default value, false, means that the identity provider will immediately return to your return_to URL with either a &quot;yes&quot; or &quot;no&quot; answer. In the &quot;no&quot; case, you'll instead have control of what to do, whether to retry the request with &quot;delayed_return&quot; set true (the only way to proceed in version 2.0) or to somehow send (be it link, redirect, or pop-up window) the user the provider's user_setup_url (which is made available in version 1.0/1.1).</p> <p>When writing a dynamic &quot;AJAX&quot;-style application, you can't use delayed_return because the remote site can't usefully take control of a 1x1 pixel hidden IFRAME, so you'll need to either (1.0/1.1) get the user_setup_url and present it to the user somehow or (2.0) launch a delayed_return request from an actual window if the AJAX-style request fails.</p> </dd>
</dl>  <h2>COPYRIGHT, WARRANTY, AUTHOR</h2>
<p>See Net::OpenID::Consumer for author, copyright and licensing information.</p> <h2>SEE ALSO</h2>
<p>Net::OpenID::Consumer</p>
<p>Net::OpenID::VerifiedIdentity</p>
<p>Net::OpenID::Server</p>
<p>Website: &lt;http://www.openid.net/&gt;</p>
