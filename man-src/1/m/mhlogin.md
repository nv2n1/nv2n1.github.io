---
title: "mhlogin(1)"
name: "mhlogin"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhlogin/"
description: "mhlogin – nmh login to external (OAuth) services"
---

<p>mhlogin – nmh login to external (OAuth) services</p> <h2>SYNOPSIS</h2>
<p>This implementation is no longer supported but is left here for information. That's because Google now only supports POP except with a private client ID. Also, it no longer supports OOB requests to Google's OAuth 2.0 authorization endpoint.</p><p>mhlogin [-help] [-version] [-user username] [-saslmech mechanism] [-authservice service] [-browser command] [-snoop]</p><h2>DESCRIPTION</h2>
<p><b>mhlogin</b> currently only supports OAuth for Gmail. Run <b>mhlogin</b> <b>-user</b> <i>username</i> <b>-saslmech xoauth2</b> <b>-authservice</b> <i>gmail</i> and load the printed URL in your browser. Login to a Gmail account, grant authorization, and copy and paste the code into the <b>mhlogin</b> prompt. Be sure to use the same account with the <b>-user</b> switch to <b>send</b>. See the EXAMPLES section below for an example.</p>
<p>The <b>-browser</b> switch causes <b>mhlogin</b> to load the URL directly into a new browser session. The command argument must include the browser invocation name, and can include any browser arguments in the <b>-browser</b> argument string, e.g., 'google-chrome --new-window'.</p>
<p>The <b>-snoop</b> switch can be used to view the HTTP transaction.</p>
<p>All parameters configuring the service may be overridden by profile components, and even though only Gmail is supported out of the box, the user can define new services entirely in the profile. Profile components are prefixed by <i>oauth-service-</i>, for example, <i>oauth-gmail-credential-file</i> which specifies where <b>mhlogin</b> should write credentials and where <b>send</b> should read them.</p> <h2>EXAMPLES</h2> <h3>Gmail</h3>
<p>First, login to the Gmail account that you want to use, e.g, user@example.com, using a web browser. Then, enter a <b>mhlogin</b> command such as:</p>
 <pre>mhlogin -user user@example.com -saslmech xoauth2 -authservice gmail -browser 'google-chrome --new-window'</pre> <p>The <i>username</i> should be a complete email address. Respond to the prompt in the browser window, then copy and paste the authorization code in response to the <b>mhlogin</b> prompt.</p> <h2>PROFILE COMPONENTS</h2>
<pre>^oauth-gmail-credential-file:~^oauth-gmail
^oauth-gmail-client_id:~^nmh project client_id
^oauth-gmail-client_secret:~^nmh project client_secret
^oauth-gmail-auth_endpoint:~^https://accounts.google.com/o/oauth2/auth
^oauth-gmail-redirect_uri:~^urn:ietf:wg:oauth:2.0:oob
^oauth-gmail-token_endpoint:~^https://accounts.google.com/o/oauth2/token
^oauth-gmail-scope:~^https://mail.google.com/</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-send/">send</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>-saslmech</b>' xoauth2</pre>
