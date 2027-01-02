---
title: "Lemonldap::NG::Portal::Auth(3)"
name: "lemonldap-ng-portal-auth"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-auth/"
description: "Lemonldap:NG::Portal::Auth – Writing authentication modules for LemonLDAP::NG."
---

<p>Lemonldap:NG::Portal::Auth – Writing authentication modules for LemonLDAP::NG.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::Auth::My;
  
  use strict;
  use Mouse;
  # Add constants used by this module
  use Lemonldap::NG::Portal::Main::Constants qw(PE_OK);
  
  our $VERSION = '0.1';
  
  # Directive provides by Mouse
  extends 'Lemonldap::NG::Portal::Main::Auth';
  sub init {
      ...
  }
  
  sub extractFormInfo {
      my ( $self, $req ) = @_;
      ...
  }
  
  sub authenticate {
      my ( $self, $req ) = @_;
      ...
  }
  
  sub setAuthSessionInfo {
      my ( $self, $req ) = @_;
      ...
  }
  
  sub authLogout {
      my ( $self, $req ) = @_;
      ...
  }
  
  sub getDisplayType {
      return ...;
  }
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Portal::Main::Auth must be used to build Lemonldap::NG authentication modules. Authentication modules are independent objects that are instantiated by Lemonldap::NG portal. They must provide methods described below.</p> <h2>METHODS</h2> <h3>Accessors and methods provided by Lemonldap::NG::Portal::Main::Auth</h3>
<dl> 
<dt>p: portal object</dt> 
 
<dt>conf: configuration hash (as reference)</dt> 
 
<dt>logger alias for p-&gt;logger accessor</dt> 
 
<dt>userLogger alias for p-&gt;userLogger accessor</dt> 
 
<dt>error: alias for p-&gt;error method</dt> 
 
<dt>authnLevel: Lemonldap::NG authentication level</dt> 

</dl>
<p><i>&quot;Routes&quot; management</i></p>
<p>Like each module that inherits from Lemonldap::NG::Portal::Plugin, Lemonldap::NG::Portal::Main::Auth provides URI path functions:</p>
<dl> 
<dt>addAuthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addAuthRoute()</b> method</dt> 
 
<dt>addUnauthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addUnauthRoute()</b> method</dt> 

</dl>
<p>Example:</p>

<pre>  sub init {
      ...
      $self-&gt;addAuthRoute( saml =&gt; { proxy =&gt; &quot;proxySub&quot; }, [ 'GET', 'POST' ] );
      ...
  }
  sub proxySub {
      my ( $self, $req ) = @_;
      ...
      # This sub must return a PSGI response. Example
      return [ 302, [ Location =&gt; 'http://x.y/' ], [] ];
  }
</pre>
<p>This means that requests http://auth.../saml/proxy will be given to <b>proxySub()</b> method.</p> <h3>Methods that must be provided by an authentication module</h3>
<p><b><i>init()</i></b><i></i></p>
<p>Method launched after object creation (after each configuration reload). It must return a true value if authentication module is ready, false else.</p>
<p><i>Methods called at each request</i></p>
<p>All these methods must return a Lemonldap::NG::Portal::Main::Constants value. They are called with one argument: a Lemonldap::NG::Portal::Main::Request object.</p>
<p>Note: if you want to change <b>process()</b> next steps, you just have to change $req-&gt;steps array.</p>
<p>extractFormInfo($req)</p>
<p>First authentication method called during authentication process. It must set $req-&gt;user that will be used by the userDB object to get user information.</p>
<p>authenticate($req)</p>
<p>Last method called during authentication process.</p>
<p>setAuthSessionInfo($req)</p>
<p>Method that must at least set $req-&gt;{sessionInfo}-&gt;{authenticationLevel} to an integer that indicates the strong of authentication.</p>
<p>Proposed levels:</p>
<dl> 
<dt>1: low level</dt> 
 
<dt>2: web form level</dt> 
 
<dt>3: session based level (Kerberos for example)</dt> 
 
<dt>5: strong authentication</dt> 

</dl>
<p>authForce($req)</p>
<p>authLogout($req)</p> <h2>LOGGING</h2>
<p>Logging is provided by $self-&gt;logger and $self-&gt;userLogger. The following rules must be applied:</p>
<dl> 
<dt>logger-&gt;debug: technical debugging messages</dt> 
 
<dt>logger-&gt;info: simple technical information</dt> 
 
<dt>logger-&gt;notice: technical information that could interest administrators</dt> 
 
<dt>logger-&gt;warn: technical warning</dt> 
 
<dt>logger-&gt;error: error that must be reported to administrator</dt> 
 
<dt>userLogger-&gt;info: simple information about user's action</dt> 
 
<dt>userLogger-&gt;notice: information that may be registered (auth success,...)</dt> 
 
<dt>userLogger-&gt;warn: bad action of a user (auth failure). Auth/Combination transform it to &quot;info&quot; when another authentication scheme is available</dt> 
 
<dt>userLogger-&gt;error: bad action of a user that must be reported, (even if another backend is available with Combination)</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
