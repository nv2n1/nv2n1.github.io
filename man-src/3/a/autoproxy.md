---
title: "autoproxy(3)"
name: "autoproxy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autoproxy/"
description: "autoproxy – Automatic HTTP proxy usage and authentication"
---

<p>autoproxy – Automatic HTTP proxy usage and authentication</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require http ?2.0?</p><p>package require autoproxy ?1.8.1?</p><p>::autoproxy::init</p><p>::autoproxy::cget -option</p><p>::autoproxy::configure ?-option value?</p><p>::autoproxy::tls_connect args</p><p>::autoproxy::tunnel_connect args</p><p>::autoproxy::tls_socket args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package attempts to automate the use of HTTP proxy servers in Tcl HTTP client code. It tries to initialize the web access settings from system standard locations and can be configured to negotiate authentication with the proxy if required.</p>
<p>On Unix the standard for identifying the local HTTP proxy server seems to be to use the environment variable http_proxy or ftp_proxy and no_proxy to list those domains to be excluded from proxying. On Windows we can retrieve the Internet Settings values from the registry to obtain pretty much the same information. With this information we can setup a suitable filter procedure for the Tcl http package and arrange for automatic use of the proxy.</p>
<p>There seem to be a number of ways that the http_proxy environment variable may be set up. Either a plain host:port or more commonly a URL and sometimes the URL may contain authentication parameters or these may be requested from the user or provided via http_proxy_user and http_proxy_pass. This package attempts to deal with all these schemes. It will do it's best to get the required parameters from the environment or registry and if it fails can be reconfigured.</p> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p><i>Note</i> This section only applies if TLS support is provided by the <b>TLS</b> package. It does not apply when <b>autoproxy</b> was configured to use some other package which can provide the same (i.e <b>twapi</b>), via the <b>-tls_package</b> configuration option.</p>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>COMMANDS</h2>
<dl> 
<dt><b>::autoproxy::init</b></dt> 
<dd>Initialize the autoproxy package from system resources. Under unix this means we look for environment variables. Under windows we look for the same environment variables but also look at the registry settings used by Internet Explorer.</dd> 
<dt><b>::autoproxy::cget</b> <i>-option</i></dt> 
<dd>Retrieve individual package configuration options. See <b>OPTIONS</b>.</dd> 
<dt><b>::autoproxy::configure</b> ?-option <i>value</i>?</dt> 
<dd>Configure the autoproxy package. Calling <b>configure</b> with no options will return a list of all option names and values. See <b>OPTIONS</b>.</dd> 
<dt><b>::autoproxy::tls_connect</b> <i>args</i></dt> 
<dd>Connect to a secure socket through a proxy. HTTP proxy servers permit the use of the CONNECT HTTP command to open a link through the proxy to the target machine. This function hides the details. For use with the http package see <b>tls_socket</b>. <p>The <i>args</i> list may contain any of the options supported by the specific TLS package that is in use but must end with the host and port as the last two items.</p> </dd> 
<dt><b>::autoproxy::tunnel_connect</b> <i>args</i></dt> 
<dd>Connect to a target host throught a proxy. This uses the same CONNECT HTTP command as the <b>tls_connect</b> but does not promote the link security once the connection is established. <p>The <i>args</i> list may contain any of the options supported by the specific TLS package that is in use but must end with the host and port as the last two items.</p> <p>Note that many proxy servers will permit CONNECT calls to a limited set of ports - typically only port 443 (the secure HTTP port).</p> </dd> 
<dt><b>::autoproxy::tls_socket</b> <i>args</i></dt> 
<dd>This function is to be used to register a proxy-aware secure socket handler for the https protocol. It may only be used with the Tcl http package and should be registered using the http::register command (see the examples below). The job of actually creating the tunnelled connection is done by the tls_connect command and this may be used when not registering with the http package.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-host</b> hostname</dt> 
 
<dt><b>-proxy_host</b> hostname</dt> 
<dd>Set the proxy hostname. This is normally set up by <b>init</b> but may be configured here as well.</dd> 
<dt><b>-port</b> number</dt> 
 
<dt><b>-proxy_port</b> number</dt> 
<dd>Set the proxy port number. This is normally set up by <b>init</b>. e.g. <b>configure</b> <b>-port</b> <i>3128</i></dd> 
<dt><b>-no_proxy</b> list</dt> 
<dd>You may manipulate the <b>no_proxy</b> list that was setup by <b>init</b>. The value of this option is a tcl list of strings that are matched against the http request host using the tcl <b>string match</b> command. Therefore glob patterns are permitted. For instance, <b>configure</b> <b>-no_proxy</b> <i>*.localdomain</i></dd> 
<dt><b>-authProc</b> procedure</dt> 
<dd>This option may be used to set an application defined procedure to be called when <b>configure</b> <b>-basic</b> is called with either no or insufficient authentication details. This can be used to present a dialog to the user to request the additional information.</dd> 
<dt><b>-basic</b></dt> 
<dd>Following options are for configuring the Basic authentication scheme parameters. See <b>Basic Authentication</b>. To unset the proxy authentication information retained from a previous call of this function either &quot;--&quot; or no additional parameters can be supplied. This will remove the existing authentication information.</dd> 
<dt><b>-tls_package</b> packagename</dt> 
<dd>This option may be used to configure the Tcl package to use for TLS support. Valid package names are <b>tls</b> (default) and <b>twapi</b>.</dd>
</dl> <h2>BASIC AUTHENTICATION</h2>
<p>Basic is the simplest and most commonly use HTTP proxy authentication scheme. It is described in (1 section 11) and also in (2). It offers no privacy whatsoever and its use should be discouraged in favour of more secure alternatives like Digest. To perform Basic authentication the client base64 encodes the username and plaintext password separated by a colon. This encoded text is prefixed with the word &quot;Basic&quot; and a space.</p>
<p>The following options exists for this scheme:</p>
<dl> 
<dt><b>-username</b> name</dt> 
<dd>The username required to authenticate with the configured proxy.</dd> 
<dt><b>-password</b> password</dt> 
<dd>The password required for the username specified.</dd> 
<dt><b>-realm</b> realm</dt> 
<dd>This option is not used by this package but may be used in requesting authentication details from the user.</dd> 
<dt><b>--</b></dt> 
<dd>The end-of-options indicator may be used alone to unset any authentication details currently enabled.</dd>
</dl> <h2>EXAMPLES</h2> <pre>package require autoproxy
autoproxy::init
autoproxy::configure -basic -username ME -password SEKRET
set tok [http::geturl http://wiki.tcl.tk/]
http::data $tok
</pre> <pre>package require http
package require tls
package require autoproxy
autoproxy::init
http::register https 443 autoproxy::tls_socket
set tok [http::geturl https://www.example.com/]
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Berners-Lee, T., Fielding R. and Frystyk, H. &quot;Hypertext Transfer Protocol -- HTTP/1.0&quot;, RFC 1945, May 1996, (<i>http://www.rfc-editor.org/rfc/rfc1945.txt</i>)</dd> 
<dt>[2]</dt> 
<dd>Franks, J. et al. &quot;HTTP Authentication: Basic and Digest Access Authentication&quot;, RFC 2617, June 1999 (<i>http://www.rfc-editor.org/rfc/rfc2617.txt</i>)</dd>
</dl> <h2>BUGS</h2>
<p>At this time only Basic authentication (1) (2) is supported. It is planned to add support for Digest (2) and NTLM in the future.</p> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>http :: autoproxy</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>http(3tcl)</p> <h2>KEYWORDS</h2>
<p>authentication, http, proxy</p> <h2>CATEGORY</h2>
<p>Networking</p>
