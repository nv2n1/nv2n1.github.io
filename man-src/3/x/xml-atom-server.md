---
title: "XML::Atom::Server(3)"
name: "xml-atom-server"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-server/"
description: "XML::Atom::Server – A server for the Atom API"
---

<p>XML::Atom::Server – A server for the Atom API</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Server;
    use base qw( XML::Atom::Server );
    sub handle_request {
        my $server = shift;
        $server-&gt;authenticate or return;
        my $method = $server-&gt;request_method;
        if ($method eq 'POST') {
            return $server-&gt;new_post;
        }
        ...
    }
    my %Passwords;
    sub password_for_user {
        my $server = shift;
        my($username) = @_;
        $Passwords{$username};
    }
    sub new_post {
        my $server = shift;
        my $entry = $server-&gt;atom_body or return;
        ## $entry is an XML::Atom::Entry object.
        ## ... Save the new entry ...
    }
    package main;
    my $server = My::Server-&gt;new;
    $server-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Atom::Server</i> provides a base class for Atom API servers. It handles all core server processing, both the SOAP and REST formats of the protocol, and WSSE authentication. It can also run as either a mod_perl handler or as part of a CGI program.</p>
<p>It does not provide functions specific to any particular implementation, such as posting an entry, retrieving a list of entries, deleting an entry, etc. Implementations should subclass <i>XML::Atom::Server</i>, overriding the <i>handle_request</i> method, and handle all functions such as this themselves.</p> <h2>SUBCLASSING</h2> <h3>Request Handling</h3>
<p>Subclasses of <i>XML::Atom::Server</i> must override the <i>handle_request</i> method to perform all request processing. The implementation must set all response headers, including the response code and any relevant HTTP headers, and should return a scalar representing the response body to be sent back to the client.</p>
<p>For example:</p>

<pre>    sub handle_request {
        my $server = shift;
        my $method = $server-&gt;request_method;
        if ($method eq 'POST') {
            return $server-&gt;new_post;
        }
        ## ... handle GET, PUT, etc
    }
    
    sub new_post {
        my $server = shift;
        my $entry = $server-&gt;atom_body or return;
        my $id = save_this_entry($entry);  ## Implementation-specific
        $server-&gt;response_header(Location =&gt; $server-&gt;uri . '/entry_id=' . $id);
        $server-&gt;response_code(201);
        $server-&gt;response_content_type('application/x.atom+xml');
        return serialize_entry($entry);    ## Implementation-specific
    }
</pre> <h3>Authentication</h3>
<p>Servers that require authentication for posting or retrieving entries or feeds should override the <i>password_for_user</i> method. Given a username (from the WSSE header), <i>password_for_user</i> should return that user's password in plaintext. This will then be combined with the nonce and the creation time to generate the digest, which will be compared with the digest sent in the WSSE header. If the supplied username doesn't exist in your user database or alike, just return &quot;undef&quot;.</p>
<p>For example:</p>

<pre>    my %Passwords = ( foo =&gt; 'bar' );   ## The password for &quot;foo&quot; is &quot;bar&quot;.
    sub password_for_user {
        my $server = shift;
        my($username) = @_;
        $Passwords{$username};
    }
</pre> <h2>METHODS</h2>
<p><i>XML::Atom::Server</i> provides a variety of methods to be used by subclasses for retrieving headers, content, and other request information, and for setting the same on the response.</p> <h3>Client Request Parameters</h3>
<ul> <li>$server-&gt;uri <p>Returns the URI of the Atom server implementation.</p> </li> <li>$server-&gt;request_method <p>Returns the name of the request method sent to the server from the client (for example, &quot;GET&quot;, &quot;POST&quot;, etc). Note that if the client sent the request in a SOAP envelope, the method is obtained from the <i>SOAPAction</i> HTTP header.</p> </li> <li>$server-&gt;request_header($header) <p>Retrieves the value of the HTTP request header <i></i><i>$header</i><i></i>.</p> </li> <li>$server-&gt;request_content <p>Returns a scalar containing the contents of a POST or PUT request from the client.</p> </li> <li>$server-&gt;request_param($param) <p><i>XML::Atom::Server</i> automatically parses the PATH_INFO sent in the request and breaks it up into key-value pairs. This can be used to pass parameters. For example, in the URI</p>  <pre>    http://localhost/atom-server/entry_id=1
    </pre> <p>the <i>entry_id</i> parameter would be set to 1.</p> <p><i>request_param</i> returns the value of the value of the parameter <i></i><i>$param</i><i></i>.</p> </li>
</ul> <h3>Setting up the Response</h3>
<ul> <li>$server-&gt;response_header($header, $value) <p>Sets the value of the HTTP response header <i></i><i>$header</i><i></i> to <i></i><i>$value</i><i></i>.</p> </li> <li>$server-&gt;response_code([ $code ]) <p>Returns the current response code to be sent back to the client, and if <i></i><i>$code</i><i></i> is given, sets the response code.</p> </li> <li>$server-&gt;response_content_type([ $type ]) <p>Returns the current <i>Content-Type</i> header to be sent back to the client, and <i></i><i>$type</i><i></i> is given, sets the value for that header.</p> </li>
</ul> <h3>Processing the Request</h3>
<ul> <li>$server-&gt;authenticate <p>Attempts to authenticate the request based on the authentication information present in the request (currently just WSSE). This will call the <i>password_for_user</i> method in the subclass to obtain the cleartext password for the username given in the request.</p> </li> <li>$server-&gt;atom_body <p>Returns an <i>XML::Atom::Entry</i> object containing the entry sent in the request.</p> </li>
</ul> <h2>USAGE</h2>
<p>Once you have defined your server subclass, you can set it up either as a CGI program or as a mod_perl handler.</p>
<p>A simple CGI program would look something like this:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use My::Server;
    my $server = My::Server-&gt;new;
    $server-&gt;run;
</pre>
<p>A simple mod_perl handler configuration would look something like this:</p>

<pre>    PerlModule My::Server
    &lt;Location /atom-server&gt;
        SetHandler perl-script
        PerlHandler My::Server
    &lt;/Location&gt;
</pre> <h2>ERROR HANDLING</h2>
<p>If you wish to return an error from <i>handle_request</i>, you can use the built-in <i>error</i> method:</p>

<pre>    sub handle_request {
        my $server = shift;
        ...
        return $server-&gt;error(500, &quot;Something went wrong&quot;);
    }
</pre>
<p>This will be returned to the client with a response code of 500 and an error string of &quot;Something went wrong&quot;. Errors are automatically serialized into SOAP faults if the incoming request is enclosed in a SOAP envelope.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Atom</i> manpage for author, copyright, and license information.</p>
