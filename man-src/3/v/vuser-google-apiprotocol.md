---
title: "VUser::Google::ApiProtocol(3)"
name: "vuser-google-apiprotocol"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-apiprotocol/"
description: "VUser::Google::ApiProtocol – Base class for implementation of the Google APIs"
---

<p>VUser::Google::ApiProtocol – Base class for implementation of the Google APIs</p> <h2>SYNOPSIS</h2>
<p>This class is not meant to be used directly. Instead use VUser::Google::ApiProtocol::V2_0.</p> <h2>MEMBERS</h2>
<p>These are the members of the ApiProtocol class. You get and set the values by using the method of the same name. For example:</p>

<pre> # Get the domain from the ApiProtocol object
 my $domain = $google-&gt;domain;
 
 # Set the domain
 $google-&gt;domain('myappsdomain.com');
</pre>
<p>Most of the member can be set when the object is created with new().</p>

<pre> my $google = VUser::ApiProtocol-&gt;new(
     domain =&gt; 'myappsdomain.com'
 );
</pre>
<p><b>Note:</b> VUser::Google::ApiProtocol is not meant to be used directly. Please see the version specific subclasses, such as VUser::Google::ApiProtocol::V2_0, to create a usable object.</p> <h3>Read-write Members</h3>
<dl> 
<dt>admin</dt> 
<dd>The administrative user. This user must have be set as an admin in the Google Apps control panel. Also, be sure to log into the Google Apps control panel once with this user to accept all of the legal garbage or you will see intermittent auth errors.</dd> 
<dt>debug</dt> 
<dd>Turn on debugging output.</dd> 
<dt>domain</dt> 
<dd>The Google Apps domain to work on.</dd> 
<dt>password</dt> 
<dd>The plain text password of the admin user.</dd> 
<dt>refresh_token</dt> 
<dd>If set to a true value, Login() will refresh the authentication token even if it's not necessary.</dd>
</dl> <h3>Read-only members</h3>
<dl> 
<dt>authtime</dt> 
<dd>The unix timestamp of the last authentication.</dd> 
<dt>authtoken</dt> 
<dd>The authentication token retrieved from Google on a successful login. The token is only valid for 24 hours.</dd> 
<dt>reply_headers</dt> 
<dd>The HTTP headers of the last reply</dd> 
<dt>reply_content</dt> 
<dd>The HTTP content of the last reply</dd> 
<dt>result</dt> 
<dd>The resulting hash from the last reply data as parsed by XML::Simple</dd> 
<dt>useragent</dt> 
<dd>The user agent VUser::Google::ApiProtocol uses when talking to Google. It is set to the <i>classname/version</i>. For example, <i>VUser::Google::ApiProtocol::V2_0/0.25</i>.</dd>
</dl> <h2>METHODS</h2> <h3>new (%defaults)</h3>
<p>Create a new ApiProtocol object. Any read-write member may be set in the call to new().</p> <h3>Login</h3>
<p>Login to the Google API. Login() takes no parameters. Instead, you must set the &quot;domain&quot;, &quot;admin&quot;, and &quot;password&quot; members, then call Login().</p>
<p>Login() will use the existing authentication token if it exists and hasn't yet timed out. You may force it to do a full re-authentication by setting &quot;refresh_token&quot; to a true value before calling Login().</p> <h3>IsAuthenticated</h3>
<p>Returns true if the <b>object</b> thinks that it has already authenticated and the token hasn't timed out and a false value otherwise.</p>
<p><b>Note:</b> IsAuthenticated() only knows if there's an authtoken and if it's still fresh. It may be possible for Google to decide that a token is not valid which IsAuthenticated() cannot check.</p> <h3>Request ($method, $url[, $body])</h3>
<p>Sends an API request to Google.</p>
<p>$method is the HTTP method to use, e.g. <i>GET</i>, <i>POST</i>, etc. <b>Note:</b> Many of the API calls use different methods. Double check the API docs to make sure you are using the correct method.</p>
<p>$url is the url to use to make the API call. The URLs are defined in the API docs.</p>
<p>$body is the XML specific action. Again, see the API docs for the specific format for each API call. $body is not needed when the method is <i>GET</i> or <i>DELETE</i>.</p> <h3>dprint ($message)</h3>
<p>Prints $message to STDERR if &quot;debug&quot; is set to a true value.</p> <h2>SEE ALSO</h2>
<p>XML::Simple</p> <h2>AUTHOR</h2>
<p>Randy Smith &lt;perlstalker@vuser.org&gt;</p>
