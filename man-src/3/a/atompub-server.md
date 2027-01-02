---
title: "Atompub::Server(3)"
name: "atompub-server"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atompub-server/"
description: "Atompub::Server – A server for the Atom Publishing Protocol"
---

<p>Atompub::Server – A server for the Atom Publishing Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Server;
    use base qw(Atompub::Server);
    sub handle_request {
        my($server) = @_;
        $server-&gt;authenticate or return;
        my $method = $server-&gt;request_method;
        if ($method eq 'POST') {
            return $server-&gt;new_post;
        }
        ...
    }
    my %Passwords;
    sub password_for_user {
        my($server, $username) = @_;
        $Passwords{$username};
    }
    sub new_post {
        my($server) = @_;
        my $entry = $server-&gt;atom_body or return;
        # $entry is an XML::Atom::Entry object.
        # ... Save the new entry ...
    }
    package main;
    my $server = My::Server-&gt;new;
    $server-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Atompub::Server provides a base class for Atom Publishing Protocol servers. It handles all core server processing, and Basic and WSSE authentication. It can also run as either a mod_perl handler or as part of a CGI program.</p>
<p>It does not provide functions specific to any particular implementation, such as creating an entry, retrieving a list of entries, deleting an entry, etc. Implementations should subclass Atompub::Server, overriding the &quot;handle_request&quot; method, and handle all functions such as this themselves.</p>
<p>Atompub::Server extends XML::Atom::Server, and basically provides same functions. However, this module has been fixed based on the Atom Publishing Protocol described at &lt;http://www.ietf.org/rfc/rfc5023.txt&gt;, and supports Basic authentication rather than WSSE.</p> <h2>SUBCLASSING</h2> <h3>Request Handling</h3>
<p>Subclasses of Atompub::Server must override the &quot;handle_request&quot; method to perform all request processing. The implementation must set all response headers, including the response code and any relevant HTTP headers, and should return a scalar representing the response body to be sent back to the client.</p>
<p>For example:</p>

<pre>    sub handle_request {
        my($server) = @_;
        my $method = $server-&gt;request_method;
        if ($method eq 'POST') {
            return $server-&gt;new_post;
        }
        # ... handle GET, PUT, etc
    }
    sub new_post {
        my($server) = @_;
        my $entry = $server-&gt;atom_body or return;
        # Implementation-specific
        my $id = save_this_entry($entry);
        my $location = join '/', $server-&gt;uri, $id;
        my $etag = calc_etag($entry);
        $server-&gt;response_header(Location =&gt; $location);
        $server-&gt;response_header(ETag     =&gt; $etag    );
        $server-&gt;response_code(RC_CREATED);
        $server-&gt;response_content_type('application/atom+xml;type=entry');
        # Implementation-specific
        return serialize_entry($entry);
    }
</pre> <h3>Authentication</h3>
<p>Servers that require authentication should override the &quot;password_for_user&quot; method. Given a username (from the Authorization or WSSE header), &quot;password_for_user&quot; should return that user's password in plaintext. If the supplied username doesn't exist in your user database or alike, just return &quot;undef&quot;.</p>
<p>For example:</p>

<pre>    my %Passwords = (foo =&gt; 'bar');   # The password for &quot;foo&quot; is &quot;bar&quot;.
    sub password_for_user {
        my($server, $username) = @_;
        $Passwords{$username};
    }
</pre>
<ul> <li>Basic Authentication <p><i>realm</i> must be assigned before authentication for Basic authentication.</p>  <pre>    $server-&gt;realm('MySite');
    </pre> <p>If your server runs as a CGI program and authenticates by Basic authenticate, you should use authentication mechanism of the http server, like &quot;.htaccess&quot;.</p> </li> <li>WSSE Authentication <p>Any pre-configuration is not required for WSSE. The password returned from &quot;password_for_user&quot; will be combined with the nonce and the creation time to generate the digest, which will be compared with the digest sent in the WSSE header.</p> </li>
</ul> <h2>METHODS</h2>
<p>Atompub::Server provides a variety of methods to be used by subclasses for retrieving headers, content, and other request information, and for setting the same on the response.</p> <h3>$server-&gt;realm</h3>
<p>If called with an argument, sets the <i>realm</i> for Basic authentication.</p>
<p>Returns the current <i>realm</i> that will be used when receiving requests.</p> <h3>$server-&gt;send_http_header($content_type)</h3> <h3>$server-&gt;get_auth_info</h3> <h3>$server-&gt;authenticate</h3> <h3>$server-&gt;auth_failure($status, $message)</h3> <h3>oether methods</h3>
<p>Descriptions are found in XML::Atom::Server.</p> <h2>USAGE</h2>
<p>Once you have defined your server subclass, you can set it up either as a CGI program or as a mod_perl handler.</p>
<p>See XML::Atom::Server in details.</p> <h2>SEE ALSO</h2>
<p>XML::Atom XML::Atom::Service Atompub Catalyst::Controller::Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
