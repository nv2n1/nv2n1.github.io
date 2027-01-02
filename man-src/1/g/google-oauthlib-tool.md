---
title: "google-oauthlib-tool(1)"
name: "google-oauthlib-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-google-oauthlib-tool/"
description: "google-oauthlib-tool – oauthlib integration with google-auth"
---

<p>google-oauthlib-tool – oauthlib integration with google-auth</p> <h2>SYNOPSIS</h2>
<pre><code>google-oauthlib-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Command-line tool for obtaining authorization and credentials from a user.</dd> 
 
<dd>This tool uses the OAuth 2.0 Authorization Code grant as described in section 1.3.1 of RFC6749: https://tools.ietf.org/html/rfc6749#section-1.3.1</dd> 
 
<dd>This tool is intended for assist developers in obtaining credentials for testing applications where it may not be possible or easy to run a complete OAuth 2.0 authorization flow, especially in the case of code samples or embedded devices without input / display capabilities.</dd> 
 
<dd>This is not intended for production use where a combination of companion and on-device applications should complete the OAuth 2.0 authorization flow to get authorization from the users.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--client-secrets</b> &lt;client_secret_json_file&gt;</dt> 
<dd>Path to OAuth2 client secret JSON file. [required]</dd> 
<dt><b>--scope</b> &lt;oauth2 scope&gt;</dt> 
<dd>API scopes to authorize access for. [required]</dd> 
<dt><b>--save</b></dt> 
<dd>Save the credentials to file. [default: False]</dd> 
<dt><b>--credentials</b> &lt;oauth2_credentials&gt;</dt> 
<dd>Path to store OAuth2 credentials. [default: /root/.config/google-oauthlibtool/credentials.json]</dd> 
<dt><b>--headless</b></dt> 
<dd>Run a console based flow. [default: False]</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl>
