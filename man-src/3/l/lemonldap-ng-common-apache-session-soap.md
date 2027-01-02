---
title: "Lemonldap::NG::Common::Apache::Session::SOAP(3)"
name: "lemonldap-ng-common-apache-session-soap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-apache-session-soap/"
description: "Lemonldap::NG::Common::Apache::Session::SOAP – Perl extension written to access to Lemonldap::NG Web-SSO sessions via SOAP."
---

<p>Lemonldap::NG::Common::Apache::Session::SOAP – Perl extension written to access to Lemonldap::NG Web-SSO sessions via SOAP.</p> <h2>SYNOPSIS</h2>
<ul> <li>With Lemonldap::NG::Handler  <pre>  package My::Package;
  use Lemonldap::NG::Handler::SharedConf;
  our @ISA = qw(Lemonldap::NG::Handler::Simple);
  __PACKAGE__-&gt;init ({
         globalStorage =&gt; 'Lemonldap::NG::Common::Apache::Session::SOAP',
         globalStorageOptions =&gt; {
                 proxy =&gt; 'http://auth.example.com/sessions',
                 proxyOptions =&gt; {
                     timeout =&gt; 5,
                 },
                 # If soapserver is protected by HTTP Basic:
                 User     =&gt; 'http-user',
                 Password =&gt; 'pass',
                 # To have a local session cache
                 localStorage        =&gt; &quot;Cache::FileCache&quot;,
                 localStorageOptions =&gt; {
                     'namespace'          =&gt; 'lemonldap-ng',
                     'default_expires_in' =&gt; 600,
                 },
         },
         configStorage       =&gt; {
             ... # See Lemonldap::NG::Handler
    </pre> </li> <li>With Lemonldap::NG::Portal  <pre>  use Lemonldap::NG::Portal::SharedConf;
  my $portal = new Lemonldap::NG::Portal::SharedConf (
         globalStorage =&gt; 'Lemonldap::NG::Common::Apache::Session::SOAP',
         globalStorageOptions =&gt; {
                 proxy =&gt; 'http://auth.example.com/sessions',
                 proxyOptions =&gt; {
                     timeout =&gt; 5,
                 },
                 # If soapserver is protected by HTTP Basic:
                 User     =&gt; 'http-user',
                 Password =&gt; 'pass',
                 # To have a local session cache
                 localStorage        =&gt; &quot;Cache::FileCache&quot;,
                 localStorageOptions =&gt; {
                     'namespace'          =&gt; 'lemonldap-ng',
                     'default_expires_in' =&gt; 600,
                 },
         },
         configStorage =&gt; {
             ... # See Lemonldap::NG::Portal
    </pre> <p>You can also set parameters corresponding to &quot;Apache::Session module&quot; in the manager.</p> </li>
</ul><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Common::Conf provides a simple interface to access to Lemonldap::NG Web-SSO configuration. It is used by Lemonldap::NG::Handler, Lemonldap::NG::Portal and Lemonldap::NG::Manager.</p>
<p>Lemonldap::NG::Common::Apache::Session::SOAP used with Lemonldap::NG::Portal provides the ability to access to Lemonldap::NG sessions via SOAP: the portal act as a proxy to access to the real Apache::Session module (see HTML documentation for more)</p> <h3>SECURITY</h3>
<p>As Lemonldap::NG::Common::Conf::SOAP use SOAP::Lite, you have to see SOAP::Transport to know arguments that can be passed to &quot;proxyOptions&quot;. Lemonldap::NG provides a system for HTTP basic authentication.</p>
<p>Examples :</p>
<ul> <li>HTTP Basic authentication <p>SOAP::transport can use basic authentication by rewriting &quot;&quot;SOAP::Transport::HTTP::Client::get_basic_credentials&gt;:</p>  <pre>  package My::Package;
  use base Lemonldap::NG::Handler::SharedConf;
  __PACKAGE__-&gt;init ( {
      globalStorage =&gt; 'Lemonldap::NG::Common::Apache::Session::SOAP',
      globalStorageOptions =&gt; {
                proxy =&gt; 'http://auth.example.com/sessions',
                User     =&gt; 'http-user',
                Password =&gt; 'pass',
      },
  } );
    </pre> </li> <li>SSL Authentication <p>SOAP::transport provides a simple way to use SSL certificate: you've just to set environment variables.</p>  <pre>  package My::Package;
  use base Lemonldap::NG::Handler::SharedConf;
  # AUTHENTICATION
  $ENV{HTTPS_CERT_FILE} = 'client-cert.pem';
  $ENV{HTTPS_KEY_FILE}  = 'client-key.pem';
  __PACKAGE__-&gt;init ( {
      globalStorage =&gt; 'Lemonldap::NG::Common::Apache::Session::SOAP',
      globalStorageOptions =&gt; {
                proxy =&gt; 'https://auth.example.com/sessions',
      },
  } );
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Manager, Lemonldap::NG::Common::Conf::SOAP, Lemonldap::NG::Handler, Lemonldap::NG::Portal, &lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
