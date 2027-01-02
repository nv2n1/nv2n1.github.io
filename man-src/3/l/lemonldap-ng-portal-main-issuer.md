---
title: "Lemonldap::NG::Portal::Main::Issuer(3)"
name: "lemonldap-ng-portal-main-issuer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-main-issuer/"
description: "Lemonldap::NG::Portal::Main::Issuer – Base class for identity providers."
---

<p>Lemonldap::NG::Portal::Main::Issuer – Base class for identity providers.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::Issuer::My;
  use strict;
  use Mouse;
  extends 'Lemonldap::NG::Portal::Main::Issuer';
  use Lemonldap::NG::Portal::Main::Constants qw(PE_OK);
  # Required: URL root path
  use constant path =&gt; 'saml';
  
  # Optional initialization method
  sub init {
      my ($self) = @_;
      ...
      # Must return 1 (succeed) or 0 (failure)
  }
  
  # Required methods are run() and logout(), they are launched only for
  # authenticated users
  # $req is a Lemonldap::NG::Portal::Main::Request object
  # They must return a Lemonldap::NG::Portal::Main::Constants constant
  sub run {
      my ( $self, $req ) = @_
      ...
      return PE_OK
  }
  
  sub logout {
      my ( $self, $req ) = @_
      ...
      return PE_OK
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Portal::Main::Issuer is a base class to write identity providers for Lemonldap::NG web-SSO system. It provide several methods to write easily an IdP and manage authentication if the identity request comes before authentication.</p> <h2>WRITING AN IDENTITY PROVIDER</h2>
<p>To write a classic identity provider, you just have to inherit this class and write <b>run()</b> and <b>logout()</b> methods. These methods must return a Lemonldap::NG::Portal::Main::Constants constant.</p>
<p>A classic identity provider needs a &quot;issuerDB&gt;XXX&lt;Path&quot; parameter in LLNG configuration to declare its base URI path (see Lemonldap::NG::Manager::Build). Example: /saml/. All requests that starts with /saml/ will call <b>run()</b> after authentication if needed, and no one else.</p>
<p>The <b>logout()</b> function is called when user asks for logout on this server. If you want to write an identity provider, you must implement a single logout system.</p> <h3>managing other URI path</h3>
<p>Lemonldap::NG::Portal::Main::Issuer provides methods to bind a method to an URI path:</p>
<dl> 
<dt><b>addAuthRoute()</b> for authenticated users</dt> 
 
<dt><b>addUnauthRoute()</b> for unauthenticated users</dt> 

</dl>
<p>They must be called during initialization process (so you must write the optional <b>init()</b> sub).</p>
<p>Be careful with &quot;add*authRoute()&quot;: you can't catch here your root path (= path declared in &quot;$self-&gt;path&quot;) because it is caught by this module, but you can catch sub-routes (ie &quot;/path/something&quot;).</p>
<p>Example:</p>

<pre>  sub init {
      my ($self) = @_;
      ...
      $self-&gt;addUnauthRoute( saml =&gt; { soap =&gt; 'soapServer' }, [ 'POST' ] );
      return 1;
  }
  sub soapServer {
      my ( $self, $req ) = @_;
      ...
      # You must return a valid PSGI response
      return [ 200, [ 'Content-Type' =&gt; 'application/xml' ], [] ];
  }
</pre> <h3>avoid conflicts in path</h3>
<p>If you share base URI path with another plugin (a &quot;Auth::*&quot; module for example), it is recommended to write a &quot;ssoMatch&quot; function that returns true if &quot;$req-&gt;uri&quot; has to be handled by Issuer module. See &quot;Issuer::SAML&quot; or &quot;Issuer::OpenIDConnect&quot; to have some examples.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
