---
title: "Net::OpenID::Yadis::Service(3)"
name: "net-openid-yadis-service"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-yadis-service/"
description: "Net::OpenID::Yadis::Service – Class representing an XRDS Service element"
---

<p>Net::OpenID::Yadis::Service – Class representing an XRDS Service element</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenID::Yadis;
  my $disc = Net::OpenID::Yadis-&gt;new();
  my @xrd = $disc-&gt;discover("http://id.example.com/") or Carp::croak($disc-&gt;err);
  foreach my $srv (@xrd) {         # Loop for Each Service in Yadis Resourse Descriptor
    print $srv-&gt;priority;          # Service priority (sorted)
    print $srv-&gt;Type;              # Identifier of some version of some service (scalar, array or array ref)
    print $srv-&gt;URI;               # URI that resolves to a resource providing the service (scalar, array or array ref)
    print $srv-&gt;extra_field("Delegate","http://openid.net/xmlns/1.0");
                                   # Extra field of some service
  }</code></pre><h2>DESCRIPTION</h2>
<p>After Net::OpenID::Yadis performs discovery, the result is a list of instances of this class.</p> <h2>METHODS</h2>
<dl> 
<dt>$srv-&gt;<b>priority</b></dt> 
<dd>The priority value for the service.</dd> 
<dt>$srv-&gt;<b>Type</b></dt> 
<dd>The URI representing the kind of service provided at the endpoint for this record.</dd> 
<dt>$srv-&gt;<b>URI</b></dt> 
<dd>The URI of the service endpoint.</dd> 
<dt>$srv-&gt;<b>extra_field</b>( $fieldname , $namespace )</dt> 
<dd>Fetch the value of extension fields not provided directly by this class. <p>If $namespace is not specified, the default is the namespace whose name is the empty string.</p> </dd>
</dl> <h2>COPYRIGHT, WARRANTY, AUTHOR</h2>
<p>See Net::OpenID::Yadis for author, copyright and licensing information.</p> <h2>SEE ALSO</h2>
<p>Net::OpenID::Yadis</p>
<p>Yadis website: &lt;http://yadis.org/&gt;</p>
