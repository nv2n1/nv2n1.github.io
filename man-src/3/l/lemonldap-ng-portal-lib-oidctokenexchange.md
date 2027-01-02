---
title: "Lemonldap::NG::Portal::Lib::OIDCTokenExchange(3)"
name: "lemonldap-ng-portal-lib-oidctokenexchange"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-oidctokenexchange/"
description: "Lemonldap::NG::Portal::Lib::OIDCTokenExchange – Base class for building OpenID Connect token exchange systems."
---

<p>Lemonldap::NG::Portal::Lib::OIDCTokenExchange – Base class for building OpenID Connect token exchange systems.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mouse
  extends 'Lemonldap::NG::Portal::Lib::OIDCTokenExchange';
  
  sub validateAudience {
    my ( $self, $req, $rp, $target, $requestedTokenType ) = @_;
    #
    # verify and update if needed:
    # * $target-&gt;{audience}
    # * $target-&gt;{rp}
    #
    return 1;
  }
  
  sub getUid {
    my ( $self, $req, $rp, $subjectToken, $subjectTokenType ) = @_;
    #
    # verify subjectToken
    #
    return 1;
  }</code></pre><h2>DESCRIPTION</h2>
<p>When Lemonldap::NG &lt;https://lemonldap-ng.org&gt; detects a Oauth2 token exchange &lt;https://datatracker.ietf.org/doc/html/rfc8693&gt; request, it searches for a plugin able to respond. If no one returns a valid response, it rejects the requests.</p>
<p><b>Lemonldap::NG::Portal::Lib::OIDCTokenExchange</b> permits one to build such plugin by just writing two methods. Of course you need then to load the module for example using Enabling custom plugin &lt;https://lemonldap-ng.org/documentation/latest/plugincustom.html#enabling-your-plugin&gt;.</p> <h3>Methods to write</h3>
<p><i>validateAudience</i></p>
<p>The goal of validateAudience() is to validate the requested <b>audience</b>.</p>
<p>If a non-null value is returned, then the request is accepted and Lemonldap::NG will build new &quot;access_token&quot;, &quot;id_token&quot; and &quot;refresh_token&quot; using the values included into $target hash.</p>
<p>If a null value is returned, Lemonldap::NG will try the next plugin.</p>
<p>Parameters:</p>
<ul> <li><b>$req</b><b></b>, the Lemonldap::NG::Portal::Main::Request object</li> <li><b>$rp</b><b></b>, the internal LLNG name of the Relying Party which pushed the request</li> <li><b>$target</b><b></b>, a hash value with 2 keys:</li>
</ul> <ul> <li><b>audience</b>, the requested audience</li> <li><b>rp</b>: if <b>Lemonldap::NG</b> found a known Relying Party which Client-ID matches with requested audience, its name is put here, else this value is undefined.</li>
</ul> <p>This value can be modified inside &quot;validateAudience&quot; and will be used to generate the new &quot;access_token&quot;.</p> <dl> 
<dt>•</dt> 
<dd><b>$requestedTokenType</b><b></b>, the type of the requested token. This value is always one of:</dd>
</dl> <ul> <li><b>access_token</b></li> <li><b>refresh_token</b></li> <li><b>id_token</b></li> <li><b>saml1</b></li> <li><b>saml2</b></li> <li><i>undef</i></li>
</ul> 
<p><i>getUid</i></p>
<p>getUid() is a boolean method to validate the token given in the request.</p>
<p>If a non-null value is returned, then the request is accepted. Else Lemonldap::NG will try the next plugin.</p>
<p>Parameters:</p>
<ul> <li><b>$req</b><b></b>, the Lemonldap::NG::Portal::Main::Request object</li> <li><b>$rp</b><b></b>, the internal LLNG name of the Relying Party which pushed the request</li> <li><b>$subjectToken</b><b></b>, the token given in the request</li> <li><b>$subjectTokenType</b><b></b>, the type of the given token. This value is always one of:</li>
</ul> <ul> <li><b>access_token</b></li> <li><b>refresh_token</b></li> <li><b>id_token</b></li> <li><b>saml1</b></li> <li><b>saml2</b></li> <li><i>undef</i></li>
</ul>  <h2>AUTHORS</h2>
<dl> 
<dt>•</dt> 
<dd>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dd>
</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
