---
title: "Net::OpenID::Yadis(3)"
name: "net-openid-yadis"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-yadis/"
description: "Net::OpenID::Yadis – Perform Yadis discovery on URLs"
---

<p>Net::OpenID::Yadis – Perform Yadis discovery on URLs</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenID::Yadis;
  my $disc = Net::OpenID::Yadis-&gt;new(
      consumer =&gt; $consumer, # Net::OpenID::Consumer object
  );
  my $xrd = $disc-&gt;discover("http://id.example.com/") or Carp::croak($disc-&gt;err);
  print $disc-&gt;identity_url;       # Yadis URL (Final URL if redirected)
  print $disc-&gt;xrd_url;            # Yadis Resourse Descriptor URL
  foreach my $srv (@$xrd) {        # Loop for Each Service in Yadis Resourse Descriptor
    print $srv-&gt;priority;          # Service priority (sorted)
    print $srv-&gt;Type;              # Identifier of some version of some service (scalar, array or array ref)
    print $srv-&gt;URI;               # URI that resolves to a resource providing the service (scalar, array or array ref)
    print $srv-&gt;extra_field("Delegate","http://openid.net/xmlns/1.0");
                                   # Extra field of some service
  }
  # If you are interested only in OpenID. (either 1.1 or 2.0)
  my $xrd = $self-&gt;services(
    'http://specs.openid.net/auth/2.0/signon',
    'http://specs.openid.net/auth/2.0/server',
    'http://openid.net/signon/1.1',
  );
  # If you want to choose random server by code-ref.
  my $xrd = $self-&gt;services(sub{($_[int(rand(@_))])});</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an implementation of the Yadis protocol, which does XRDS-based service discovery on URLs.</p>
<p>This module was originally developed by OHTSUKA Ko-hei as Net::Yadis::Discovery, but was forked and simplified for inclusion in the core OpenID Consumer package.</p>
<p>This simplified version is tailored for the needs of Net::OpenID::Consumer; for other uses, Net::Yadis::Discovery is probably a better choice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>my $disc = Net::OpenID::Yadis-&gt;new([ %opts ]); <p>You can set the &quot;consumer&quot; in the constructor. See the corresponding method description below.</p> </dd>
</dl> <h2>EXPORT</h2>
<p>This module exports three constant values to use with discover method.</p>
<dl> 
<dt>&quot;YR_GET&quot;</dt> 
<dd>If you set this, module check Yadis URL start from HTTP GET request. This is the default.</dd> 
<dt>&quot;YR_XRDS&quot;</dt> 
<dd>If you set this, this module consider Yadis URL as Yadis Resource Descriptor URL. If not so, an error is returned.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$disc-&gt;<b>consumer</b>($consumer)</dt> 
 
<dt>$disc-&gt;<b>consumer</b></dt> 
<dd>Get or set the Net::OpenID::Consumer object that this object is associated with.</dd> 
<dt>$disc-&gt;<b>discover</b>($url,[$request_method])</dt> 
<dd>Given a user-entered $url (which could be missing http://, or have extra whitespace, etc), returns either array/array ref of Net::OpenID::Yadis::Service objects, or undef on failure. <p>$request_method is optional, and if set this, you can change the HTTP request method of fetching Yadis URL. See EXPORT to know the value you can set, and default is YR_HEAD.</p> <p>If this method returns undef, you can rely on the following errors codes (from $csr-&gt;<b>errcode</b>) to decide what to present to the user:</p> </dd>
</dl> <dl> 
<dt>xrd_parse_error</dt> 
 
<dt>xrd_format_error</dt> 
 
<dt>too_many_hops</dt> 
 
<dt>no_yadis_document</dt> 
 
<dt>url_fetch_err</dt> 
 
<dt>empty_url</dt> 
 
<dt>url_gone</dt> 

</dl> 
<dl> 
<dt>$disc-&gt;<b>xrd_objects</b></dt> 
<dd>Returns array/array ref of Net::OpenID::Yadis objects. It is same what could be got by discover method.</dd> 
<dt>$disc-&gt;<b>identity_url</b></dt> 
<dd>Returns Yadis URL. If not redirected, it is same with the argument of discover method.</dd> 
<dt>$disc-&gt;<b>xrd_url</b></dt> 
<dd>Returns Yadis Resource Descriptor URL.</dd> 
<dt>$disc-&gt;<b>servers</b>($protocol,$protocol,...)</dt> 
 
<dt>$disc-&gt;<b>servers</b>($protocol=&gt;[$version1,$version2],...)</dt> 
 
<dt>$disc-&gt;<b>servers</b>($protocol,....,$code_ref);</dt> 
<dd>Filter method of xrd_objects. <p>If no option is defined, returns same result with xrd_objects method.</p> <p>protocol names or Type URLs are given, filter only given protocol. Two or more protocols are given, return and results of filtering.</p> <p>Sample: <br/> $disc-&gt;servers(&quot;openid&quot;,&quot;http://lid.netmesh.org/sso/1.0&quot;);</p> <p>If reference of version numbers array is given after protocol names, filter only given version of protocol.</p> <p>Sample: <br/> $disc-&gt;servers(&quot;openid&quot;=&gt;['1.0','1.1'],&quot;lid&quot;=&gt;['1.0']);</p> <p>If you want to use version numbers limitation with type URL, you can use \ver as place holder of version number.</p> <p>Sample: <br/> $disc-&gt;servers(&quot;http://lid.netmesh.org/sso/\ver&quot;=&gt;['1.0','2.0']);</p> <p>If code reference is given as argument , you can make your own filter rule. code reference is executed at the last of filtering logic, like this:</p>  <pre>  @results = $code_ref-&gt;(@temporary_results)
    </pre> <p>Sample: If you want to filter OpenID server and get only first one: <br/> ($openid_server) = $disc-&gt;servers(&quot;openid&quot;,sub{$_[0]});</p> </dd> 
<dt>$disc-&gt;<b>err</b></dt> 
<dd>Returns the last error, in form &quot;errcode: errtext&quot;</dd> 
<dt>$disc-&gt;<b>errcode</b></dt> 
<dd>Returns the last error code.</dd> 
<dt>$disc-&gt;<b>errtext</b></dt> 
<dd>Returns the last error text.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This module is Copyright (c) 2006 OHTSUKA Ko-hei. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>SEE ALSO</h2>
<p>Yadis website: &lt;http://yadis.org/&gt;</p>
<p>Net::OpenID::Yadis::Service</p>
<p>Net::OpenID::Consumer</p> <h2>AUTHORS</h2>
<p>Based on Net::Yadis::Discovery by OHTSUKA Ko-hei &lt;nene@kokogiko.net&gt;</p>
<p>Martin Atkins &lt;mart@degeneration.co.uk&gt;</p>
