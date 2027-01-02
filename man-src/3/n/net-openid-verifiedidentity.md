---
title: "Net::OpenID::VerifiedIdentity(3)"
name: "net-openid-verifiedidentity"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-verifiedidentity/"
description: "Net::OpenID::VerifiedIdentity – Object representing a verified OpenID identity"
---

<p>Net::OpenID::VerifiedIdentity – Object representing a verified OpenID identity</p> <h2>VERSION</h2>
<p>version 1.18</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenID::Consumer;
  my $csr = Net::OpenID::Consumer-&gt;new;
  ....
  my $vident = $csr-&gt;verified_identity
    or die $csr-&gt;err;
  my $url = $vident-&gt;url;</code></pre><h2>DESCRIPTION</h2>
<p>After Net::OpenID::Consumer verifies a user's identity and does the signature checks, it gives you this Net::OpenID::VerifiedIdentity object, from which you can learn more about the user.</p> <h2>METHODS</h2>
<dl> 
<dt>$vident-&gt;<b>url</b></dt> 
<dd>Returns the URL (as a scalar) that was verified. (Remember, an OpenID is just a URL.)</dd> 
<dt>$vident-&gt;<b>display</b></dt> 
<dd>Returns the a short &quot;display form&quot; of the verified URL using a couple brain-dead patterns. For instance, the identity &quot;http://www.foo.com/~bob/&quot; will map to &quot;bob [foo.com]&quot; The www. prefix is removed, as well as http, and a username is looked for, in either the tilde form, or &quot;/users/USERNAME&quot; or &quot;/members/USERNAME&quot;. If the path component is empty or just &quot;/&quot;, then the display form is just the hostname, so &quot;http://myblog.com/&quot; is just &quot;myblog.com&quot;. <p>Suggestions for improving this function are welcome, but you'll probably get more satisfying results if you make use of the data returned by the Simple Registration (SREG) extension, which allows the user to choose a preferred nickname to use on your site.</p> </dd> 
<dt>$vident-&gt;<b>extension_fields</b>($ns_uri)</dt> 
<dd>Return the fields from the given extension namespace, if any, that were included in the assertion request. The fields are returned in a hashref. <p>In most cases you'll probably want to use <b>signed_extension_fields</b> instead, to avoid attacks where a man-in-the-middle alters the extension fields in transit.</p> <p>Note that for OpenID 1.1 transactions only Simple Registration (SREG) 1.1 is supported.</p> </dd> 
<dt>$vident-&gt;<b>signed_extension_fields</b>($ns_uri)</dt> 
<dd>The same as <b>extension_fields</b> except that only fields that were signed as part of the assertion are included in the returned hashref. For example, if you included a Simple Registration request in your initial message, you might fetch the results (if any) like this:  <pre>    $sreg = $vident-&gt;signed_extension_fields(
        'http://openid.net/extensions/sreg/1.1',
    );
    </pre> <p>An important gotcha to bear in mind is that for OpenID 2.0 responses no extension fields can be considered signed unless the corresponding extension namespace declaration is also signed. If that is not the case, this method will behave as if no extension fields for that URI were signed.</p> </dd> 
<dt>$vident-&gt;<b>rss</b></dt> 
 
<dt>$vident-&gt;<b>atom</b></dt> 
 
<dt>$vident-&gt;<b>foaf</b></dt> 
 
<dt>$vident-&gt;<b>declared_rss</b></dt> 
 
<dt>$vident-&gt;<b>declared_atom</b></dt> 
 
<dt>$vident-&gt;<b>declared_foaf</b></dt> 
<dd>Returns the absolute URLs (as scalars) of the user's RSS, Atom, and FOAF XML documents that were also found in their HTML's &lt;head&gt; section. The short versions will only return a URL if they're below the root URL that was verified. If you want to get at the user's declared rss/atom/foaf, even if it's on a different host or parent directory, use the declared_* versions, which don't have the additional checks. <p>2005-05-24: A future module will take a Net::OpenID::VerifiedIdentity object and create an OpenID profile object so you don't have to manually parse all those documents to get profile information.</p> </dd> 
<dt>$vident-&gt;<b>foafmaker</b></dt> 
<dd>Returns the value of the &quot;foaf:maker&quot; meta tag, if declared.</dd>
</dl> <h2>COPYRIGHT, WARRANTY, AUTHOR</h2>
<p>See Net::OpenID::Consumer for author, copyrignt and licensing information.</p> <h2>SEE ALSO</h2>
<p>Net::OpenID::Consumer</p>
<p>Net::OpenID::ClaimedIdentity</p>
<p>Net::OpenID::Server</p>
<p>Website: &lt;http://openid.net/&gt;</p>
