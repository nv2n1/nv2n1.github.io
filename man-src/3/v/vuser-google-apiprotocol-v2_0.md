---
title: "VUser::Google::ApiProtocol::V2_0(3)"
name: "vuser-google-apiprotocol-v2_0"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-apiprotocol-v2_0/"
description: "VUser::Google::ApiProtocol::V2_0 – Implements version 2.0 of the Google APIs."
---

<p>VUser::Google::ApiProtocol::V2_0 – Implements version 2.0 of the Google APIs.</p> <h2>SYSNOPSIS</h2>
<pre> use VUser::Google::ApiProtocol::V2_0;
 
 ## Create a new connection
 my $google = VUser::Google::ApiProtocol::V2_0-&gt;new(
     domain   =&gt; 'your.google-apps-domain.com',
     admin    =&gt; 'admin_user',
     password =&gt; 'admin_user password',
 );
 
 ## Login to the Google Apps API
 # Login() uses the credentials provided in new()
 $google-&gt;Login();
 
 ## Create a new request
 # Create the URL to send to API request to.
 # See the API docs for the valid URLs
 my $url = &quot;https://apps-apis.google.com/a/feeds/emailsettings/2.0/&quot;
 $url   .= &quot;your.google-apps-domain.com/username/label&quot;;
 
 # Create XML message to send to Google
 # See the API docs for the valid XML to send
 my $xml = '&lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;...';
 
 # NB: The method (POST here) may be different depending on API call
 my $success = $google-&gt;Request('POST', $url, $xml);
 
 # Get the parsed response
 if ($success) {
     # $result is the XML reply parsed by XML::Simple
     my $result = $google-&gt;get_result;
 }
 else {
     # $result is the error message from google
     # parsed by XML::Simple with the addition of a
     # 'reason' key which contains the error.
     my $result = $google-&gt;get_result;
     die &quot;Error: $result-&gt;{reason}&quot;;
 }
</pre> <h2>DESCRIPTION</h2>
<p>Implements version 2.0 of the Google API. See VUser::Google::ApiProtocol for a list of members and methods.</p> <h2>SEE ALSO</h2>
<p>VUser::Google::ApiProtocol, XML::Simple</p> <h2>AUTHOR</h2>
<p>Randy Smith &lt;perlstalker@vuser.org&gt;</p>
<p>Adapted from code from Johan Reinalda &lt;johan@reinalda.net&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2006 by Johan Reinalda, johan at reinalda dot net Copyright (C) 2009 by Randy Smith, perlstalker at vuser dot org</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>If you make useful modification, kindly consider emailing then to me for inclusion in a future version of this module.</p>
