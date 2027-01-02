---
title: "LWP::Authen::OAuth2::ServiceProvider::Google(3)"
name: "lwp-authen-oauth2-serviceprovider-google"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-serviceprovider-google/"
description: "LWP::Authen::OAuth2::ServiceProvider::Google – Google OAuth2"
---

<p>LWP::Authen::OAuth2::ServiceProvider::Google – Google OAuth2</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>See LWP::Authen::OAuth2 for basic usage. The one general note is that "scope" is "scope" is optional in the specification, but required for Google. Beyond that Google supports many client types, and their behavior varies widely.</p><p>See &lt;https://developers.google.com/accounts/docs/OAuth2&gt; for Google's own documentation. The documentation here is a Cliff Notes version of that, so look there for any necessary clarification.</p><h2>REGISTERING</h2>
<p>Before you can use OAuth 2 with Google you need to register yourself as a client. For that, go to &lt;https://code.google.com/apis/console&gt;. Follow their directions to create a project, choose your &quot;flow&quot; (which is called your &quot;client_type&quot; in this document - look ahead for advice on available types), and then you'll be given a &quot;client_id&quot; and &quot;client_secret&quot;. If you're in the Login, WebServer or Client client types you'll also need to register a &quot;redirect_uri&quot; with them, which will need to be an &quot;https://...&quot; URL under your control.</p>
<p>At that point you have all of the facts that you need to use this module. Be sure to keep your &quot;client_secret&quot; secret - if someone else gets it and starts abusing it, Google reserves the right to block you.</p>
<p>This module only handles the authorization step, after which it is up to you to figure out how to use whatever API you want to access.</p> <h2>CLIENT TYPES</h2>
<p>Google offers many client types. Here is the status of each one in this module:</p>
<dl> 
<dt>Login</dt> 
<dd>This is for applications that want to let Google manage their logins. See &lt;https://developers.google.com/accounts/docs/OAuth2Login&gt; for Google's documentation. <p>This is not yet supported, and would require the use of JSON Web Tokens to support.</p> </dd> 
<dt>Web Server Application</dt> 
<dd>This is intended for applications running on web servers, with the user sitting behind a browser interacting with you. See &lt;https://developers.google.com/accounts/docs/OAuth2WebServer&gt; for Google's documentation. <p>It can be specified in the constructor with:</p>  <pre>    client_type =&gt; &quot;web server&quot;,
    </pre> <p>however that is not necessary since it is also the assumed default if no client_type is specified.</p> <p>After registering yourself as a client with Google, you will need to specify the &quot;redirect_uri&quot; as an https URL under your control. If you just need this for one or two accounts there is no need to actually build anything at that URL - just go through the authorization as those accounts and grab your &quot;code&quot; from the URL. If you will support many, making that URL useful is your responsibility.</p> <p>With this client type you are not guaranteed a refresh token, so the constructor does not require &quot;client_id&quot; and &quot;client_secret&quot;. (Passing them there is still likely to be convenient for you.) However there are several optional arguments available to &quot;$oauth2-&gt;authorization_url(...)&quot; that are worth taking note of:</p> </dd>
</dl> <dl> 
<dt>&quot;access_type&quot;</dt> 
<dd>Pass &quot;access_type =&gt; &quot;offline&quot;,&quot; to &quot;$oauth2-&quot;request_tokens(...)&gt; to request offline access. This means that you get a &quot;refresh_token&quot; which can be used to refresh the access token without help from the user. The intent of this option is to support things like software that delays posting a blog entry until a particular time. <p>In light testing this did not work for me until I passed the next argument, but then it worked perfectly.</p> </dd> 
<dt>&quot;approval_prompt&quot;</dt> 
<dd>Pass &quot;approval_prompt =&gt; &quot;force&quot;,&quot; to &quot;$oauth2-&quot;request_tokens(...)&gt; to force the user to see the approval screen. The default behavior without this is that the user sees the approval screen the first time through, and on subsequent times just gets an immediate redirect.</dd> 
<dt>&quot;login_hint&quot;</dt> 
<dd>If you think you know who the user is, you can pass an email in this parameter to let Google know which account you are trying to access. Google thinks this may be helpful if someone is logged into multiple accounts at the same time.</dd>
</dl> 
<dl> 
<dt>Client-side Application</dt> 
<dd>This client type is only for JavaScript applications. See &lt;https://developers.google.com/accounts/docs/OAuth2UserAgent&gt; for Google's documentation. <p>This is not supported since Perl is not JavaScript.</p> </dd> 
<dt>Installed Application</dt> 
<dd>This client type is for applications that run on the user's machine, which can control a browser. See &lt;https://developers.google.com/accounts/docs/OAuth2InstalledApp&gt; for Google's documentation. <p>It can be specified in the constructor with:</p>  <pre>    client_type =&gt; &quot;installed&quot;,
    </pre> <p>On the first time it is the client's responsibility to open a browser and send the user to &quot;$oauth2-&quot;authorization_url(...)&gt;. If you pass in &quot;redirect_uri =&gt; &quot;http://localhost:$port&quot;,&quot; then your application is expected to be listening on that port. If you instead pass in &quot;redirect_uri =&gt; &quot;urn:ietf:wg:oauth:2.0:oob&quot;,&quot; then the code you need will be in the &quot;title&quot; inside of the page the browser is redirected to, and you'll need to grab it from there.</p> <p>The returned tokens always give you a refresh token, so you only have to go through this once per user.</p> <p>The only special authorization argument is &quot;login_hint&quot;, which means the same thing that it does for webserver applications.</p> </dd> 
<dt>Devices</dt> 
<dd>This client_type is for applications that run on the user's machine, which do not control a browser. See &lt;https://developers.google.com/accounts/docs/OAuth2ForDevices&gt; for Google's documentation. <p>This client_type is not supported because I have not yet thought through how to handle the required polling step of setting up permissions.</p> </dd> 
<dt>Service Account</dt> 
<dd>This client_type is for applications that login to the developer's account using the developer's credentials. See &lt;https://developers.google.com/accounts/docs/OAuth2ServiceAccount&gt; for Google's documentation. <p>This is not yet supported, and would require the use of JSON Web Tokens to support.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
