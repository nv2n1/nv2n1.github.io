---
title: "VUser::Google::ProvisioningAPI(3)"
name: "vuser-google-provisioningapi"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-provisioningapi/"
description: "VUser::Google::ProvisioningAPI – Perl module that implements the Google Apps for Your Domain Provisioning API"
---

<p>VUser::Google::ProvisioningAPI – Perl module that implements the Google Apps for Your Domain Provisioning API</p> <h2>SYNOPSIS</h2>
<pre><code>  use VUser::Google::ProvisioningAPI;
  my $google = new VUser::Google::ProvisioningAPI($domain,$admin,$password, $api_version);
  $google-&gt;CreateAccount($userName, $firstName, $lastName, $password);
  $google-&gt;RetrieveAccount($userName);</code></pre><h2>REQUIREMENTS</h2>
<p>VUser::Google::ProvisioningAPI requires the following modules to be installed:</p>
<ul> <li>&quot;LWP::UserAgent&quot;</li> <li>&quot;HTTP::Request&quot;</li> <li>&quot;Encode&quot;</li> <li>&quot;XML::Simple&quot;</li>
</ul> <h2>DESCRIPTION</h2>
<p><b>VUser::Google::ProvisioningAPI::* is depricated in favor of VUser::Google::ApiProtocol and VUser::Google::Provisioning.</b></p>
<p>VUser::Google::ProvisioningAPI provides a simple interface to the Google Apps for Your Domain Provisioning API. It uses the &quot;LWP::UserAgent&quot; module for the HTTP transport, and the &quot;HTTP::Request&quot; module for the HTTP request and response.</p> <h2>CONSTRUCTOR</h2>
<p>new ( $domain, $admin, $adminpassword [,$api_version] )</p>
<p>This is the constructor for a new VUser::Google::ProvisioningAPI object. $domain is the domain name registered with Google Apps For Your Domain, $admin is an account in the above domain that has the right to manage that domain, $adminpassword is the password for that account and $api_version is the version of the Google Provisioning API you wish to use. At this time, only '1.0' and '2.0' are supported.</p>
<p>Note that the constructor will NOT attempt to perform the 'ClientLogin' call to the Google Provisioning API. Authentication happens automatically when the first API call is performed. The token will be remembered for the duration of the object, and will be automatically refreshed as needed. If you want to verify that you can get a valid token before performing any operations, follow the constructor with a call to <b>IsAuthenticated()</b> as such:</p>

<pre>        print &quot;Authentication OK\n&quot; unless not $google-&gt;IsAuthenticated();
</pre> <h2>METHODS</h2>
<p>The methods provided by the object will vary based on the version of the API. Please see the perldocs for specific version you are using. For example, &quot;perldoc VUser::Google::ProvisioningAPI::1.0&quot;.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>For support, see the Google Group at http://groups.google.com/group/apps-for-your-domain-apis</p>
<p>VUser::Google::ProvisioningAPI::1.0</p>
<p>VUser::Google::ProvisioningAPI::2.0</p> <h2>BUGS</h2>
<p>Please report bugs or feature requests at http://code.google.com/p/vuser/issues/list.</p> <h2>AUTHORS</h2>
<p>Johan Reinalda, johan at reinalda dot net</p>
<p>Randy Smith, perlstalker at vuser dot net</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Johan Reinalda, johan at reinalda dot net</p>
<p>Copyright (C) 2007 Randy Smith, perlstalker and vuser dot org</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>If you make useful modification, kindly consider emailing then to me for inclusion in a future version of this module.</p>
