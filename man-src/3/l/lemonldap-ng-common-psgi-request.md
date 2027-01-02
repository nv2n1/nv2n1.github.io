---
title: "Lemonldap::NG::Common::PSGI::Request(3)"
name: "lemonldap-ng-common-psgi-request"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-psgi-request/"
description: "Lemonldap::NG::Common::PSGI::Request – HTTP request object for Lemonldap::NG PSGIs"
---

<p>Lemonldap::NG::Common::PSGI::Request – HTTP request object for Lemonldap::NG PSGIs</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::PSGI;
  use base Lemonldap::NG::Common::PSGI;
  # See Lemonldap::NG::Common::PSGI
  ...
  sub handler {
    my ( $self, $req ) = @_;
    # Do something and return a PSGI response
    # NB: $req is a Lemonldap::NG::Common::PSGI::Request object
    if ( $req-&gt;accept eq 'text/plain' ) { ... }
    return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Body lines' ] ];
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package provides HTTP request objects used by Lemonldap::NG PSGIs. It contains common accessors to work with request. Note that it inherits from Plack::Request.</p> <h2>METHODS</h2>
<p>All methods of Plack::Request are available. Lemonldap::NG::Common::PSGI::Request adds the following methods:</p> <h3>accept</h3>
<p>'Accept' header content.</p> <h3>encodings</h3>
<p>'Accept-Encoding' header content.</p> <h3>error</h3>
<p>Used to store error value (usually a Lemonldap::NG::Portal::Main::Constants constant).</p> <h3>jsonBodyToObj</h3>
<p>Get the content of a JSON POST request as Perl object.</p> <h3>languages</h3>
<p>'Accept-Language header content.</p> <h3>hostname</h3>
<p>'Host' header content.</p> <h3>read-body</h3>
<p>Since <b>body()</b> methods returns an IO::Handle object, this method reads and return the request content as string.</p> <h3>respHeaders</h3>
<p>Accessor to 'respHeaders' property. It is used to store headers that have to be pushed in response (see Lemonldap::NG::Common::PSGI).</p>
<p>Be careful, it contains an array reference, not a hash one because headers can be multi-valued.</p>
<p>Example:</p>

<pre>  # Set headers
  $req-&gt;respHeaders( &quot;Location&quot; =&gt; &quot;http://x.y.z/&quot;, Etag =&gt; &quot;XYZ&quot;, );
  # Add header
  $req-&gt;respHeaders-&gt;{&quot;X-Key&quot;} = &quot;Value&quot;;
</pre> <h3>spliceHdrs</h3>
<p>Returns headers array and flush it.</p> <h3>set_param( $key, $value )</h3>
<p>Plack::Request <b>param()</b> method is read-only. This method can be used to modify a GET parameter value</p> <h3>uri</h3>
<p>REQUEST_URI environment variable decoded.</p> <h3>user</h3>
<p>REMOTE_USER environment variable. It contains username when a server authentication is done.</p> <h3>userData</h3>
<p>Hash reference to the session information (if app inherits from Lemonldap::NG::Handler::PSGI or any other handler PSGI package). If no session information is available, it contains:</p>

<pre>  { _whatToTrace =&gt; &lt;REMOTE-USER value&gt; }
</pre> <h3>wantJSON</h3>
<p>Return true if current request ask JSON content (verify that &quot;Accept&quot; header contains &quot;application/json&quot; or &quot;text/json&quot;).</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Common::PSGI, Lemonldap::NG::Hander::PSGI, Plack::Request, Lemonldap::NG::Portal::Main::Constants,</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
