---
title: "Lemonldap::NG::Portal::Lib::OpenIDConnect(3)"
name: "lemonldap-ng-portal-lib-openidconnect"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-openidconnect/"
description: "Lemonldap::NG::Portal::Lib::OpenIDConnect – Common OpenIDConnect functions"
---

<p>Lemonldap::NG::Portal::Lib::OpenIDConnect – Common OpenIDConnect functions</p> <h2>SYNOPSIS</h2>
<pre><code>use Lemonldap::NG::Portal::Lib::OpenIDConnect;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains common methods for OpenIDConnect authentication and user information loading</p> <h2>METHODS</h2> <h3>loadOPs</h3>
<p>Load OpenID Connect Providers and JWKS data</p> <h3>loadRPs</h3>
<p>Load OpenID Connect Relying Parties</p> <h3>refreshJWKSdata</h3>
<p>Refresh JWKS data if needed</p> <h3>getRP</h3>
<p>Get Relying Party corresponding to a Client ID</p> <h3>getCallbackUri</h3>
<p>Compute callback URI</p> <h3>buildAuthorizationCodeAuthnRequest</h3>
<p>Build Authentication Request URI for Authorization Code Flow</p> <h3>buildAuthorizationCodeAuthnResponse</h3>
<p>Build Authentication Response URI for Authorization Code Flow</p> <h3>buildImplicitAuthnResponse</h3>
<p>Build Authentication Response URI for Implicit Flow</p> <h3>buildHybridAuthnResponse</h3>
<p>Build Authentication Response URI for Hybrid Flow</p> <h3>getAuthorizationCodeAccessToken</h3>
<p>Get Token response with authorization code</p> <h3>checkTokenResponseValidity</h3>
<p>Check validity of Token Response</p> <h3>getUserInfo</h3>
<p>Get UserInfo response</p> <h3>decodeJSON</h3>
<p>Convert JSON to HashRef</p> <h3>newAuthorizationCode</h3>
<p>Generate new Authorization Code session</p> <h3>newAccessToken</h3>
<p>Generate new Access Token session</p> <h3>newRefreshToken</h3>
<p>Generate new Refresh Token session</p> <h3>getAuthorizationCode</h3>
<p>Get existing Authorization Code session</p> <h3>getAccessToken</h3>
<p>Get existing Access Token session</p> <h3>getRefreshToken</h3>
<p>Get existing Refresh Token session</p> <h3>getOpenIDConnectSession</h3>
<p>Try to recover the OpenID Connect session corresponding to id and return session</p> <h3>storeState</h3>
<p>Store information in state database and return</p> <h3>extractState</h3>
<p>Extract state information into $self</p> <h3>verifyJWTSignature</h3>
<p>Check signature of a JWT</p> <h3>verifyHash</h3>
<p>Check value hash</p> <h3>createHash</h3>
<p>Create Hash</p> <h3>returnBearerError</h3>
<p>Return Bearer error</p> <h3>getEndPointAuthenticationCredentials</h3>
<p>Get Client ID and Client Secret</p> <h3>getEndPointAccessToken</h3>
<p>Get Access Token</p> <h3>getAttributesListFromClaim</h3>
<p>Return list of attributes authorized for a claim</p> <h3>buildUserInfoResponseFromId</h3>
<p>Return Hash of UserInfo data from session ID</p> <h3>buildUserInfoResponse</h3>
<p>Return Hash of UserInfo data from session object</p> <h3>createJWT</h3>
<p>Return JWT</p> <h3>createIDToken</h3>
<p>Return ID Token</p> <h3>getFlowType</h3>
<p>Return flow type</p> <h3>getIDTokenSub</h3>
<p>Return sub field of an ID Token</p> <h3>getJWTJSONData</h3>
<p>Return payload of a JWT as Hash ref</p> <h3>key2jwks</h3>
<p>Return JWKS representation of a key</p> <h3>buildLogoutRequest</h3>
<p>Build Logout Request URI</p> <h3>buildLogoutResponse</h3>
<p>Build Logout Response URI</p> <h3>addRouteFromConf</h3>
<p>Build a Lemonldap::NG::Common::PSGI::Router route from OIDC configuration attribute</p> <h3>validatePKCEChallenge</h3>
<p>Validate PKCE code challenge with given code challenge method</p> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Portal::AuthOpenIDConnect, Lemonldap::NG::Portal::UserDBOpenIDConnect</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
