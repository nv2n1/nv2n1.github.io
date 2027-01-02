---
title: "Lemonldap::NG::Portal::Lib::SAML(3)"
name: "lemonldap-ng-portal-lib-saml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-saml/"
description: "Lemonldap::NG::Portal::Lib::SAML – Common SAML functions"
---

<p>Lemonldap::NG::Portal::Lib::SAML – Common SAML functions</p> <h2>SYNOPSIS</h2>
<pre><code>use Lemonldap::NG::Portal::Lib::SAML;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains common methods for SAML authentication and user information loading</p> <h2>METHODS</h2> <h3>loadLasso</h3>
<p>Load Lasso module</p> <h3>loadService</h3>
<p>Load SAML service by creating a Lasso::Server</p> <h3>loadIDPs</h3>
<p>Load SAML identity providers</p> <h3>loadSPs</h3>
<p>Load SAML service providers</p> <h3>checkMessage</h3>
<p>Check SAML requests and responses</p> <h3>checkLassoError</h3>
<p>Log Lasso error code and message if this is actually a Lasso::Error with code &gt; 0</p> <h3>createServer</h3>
<p>Load service metadata and create Lasso::Server object</p> <h3>addIDP</h3>
<p>Add IDP to an existing Lasso::Server</p> <h3>addSP</h3>
<p>Add SP to an existing Lasso::Server</p> <h3>addAA</h3>
<p>Add Attribute Authority to an existing Lasso::Server</p> <h3>addProvider</h3>
<p>Add provider to an existing Lasso::Server</p> <h3>getOrganizationName</h3>
<p>Return name of organization picked up from metadata</p> <h3>createAuthnRequest</h3>
<p>Create authentication request for selected IDP</p> <h3>createLogin</h3>
<p>Create Lasso::Login object</p> <h3>initAuthnRequest</h3>
<p>Init authentication request</p> <h3>initIdpInitiatedAuthnRequest</h3>
<p>Init authentication request for IDP initiated</p> <h3>buildAuthnRequestMsg</h3>
<p>Build authentication request message</p> <h3>processAuthnRequestMsg</h3>
<p>Process authentication request message</p> <h3>processAuthnRequestMsgWithError</h3>
<p>Process authentication request message and return Lasso error</p> <h3>validateRequestMsg</h3>
<p>Validate request message</p> <h3>buildAuthnResponseMsg</h3>
<p>Build authentication response message</p> <h3>buildArtifactMsg</h3>
<p>Build artifact message</p> <h3>buildAssertion</h3>
<p>Build assertion</p> <h3>processAuthnResponseMsg</h3>
<p>Process authentication response message</p> <h3>getNameIdentifier</h3>
<p>Get NameID from Lasso Profile</p> <h3>createIdentity</h3>
<p>Create Lasso::Identity object</p> <h3>createSession</h3>
<p>Create Lasso::Session object</p> <h3>acceptSSO</h3>
<p>Accept SSO from IDP</p> <h3>storeRelayState</h3>
<p>Store information in relayState database and return</p> <h3>extractRelayState</h3>
<p>Extract RelayState information into $self</p> <h3>getAssertion</h3>
<p>Get assertion in Lasso::Login object</p> <h3>getAttributeValue</h3>
<p>Get SAML attribute value corresponding to name, format and friendly_name Multivaluated values are separated by ';'</p> <h3>validateConditions</h3>
<p>Validate conditions</p> <h3>createLogoutRequest</h3>
<p>Create logout request for selected entity</p> <h3>createLogout</h3>
<p>Create Lasso::Logout object</p> <h3>initLogoutRequest</h3>
<p>Init logout request</p> <h3>buildLogoutRequestMsg</h3>
<p>Build logout request message</p> <h3>setSessionFromDump</h3>
<p>Set session from dump in Lasso::Profile object</p> <h3>setIdentityFromDump</h3>
<p>Set identity from dump in Lasso::Profile object</p> <h3>getMetaDataURL</h3>
<p>Get URL stored in a service metadata configuration key</p> <h3>processLogoutResponseMsg</h3>
<p>Process logout response message</p> <h3>processLogoutRequestMsg</h3>
<p>Process logout request message</p> <h3>validateLogoutRequest</h3>
<p>Validate logout request</p> <h3>buildLogoutResponseMsg</h3>
<p>Build logout response msg</p> <h3>storeReplayProtection</h3>
<p>Store ID of an SAML message in Replay Protection base</p> <h3>replayProtection</h3>
<p>Check if SAML message do not correspond to a previously responded message</p> <h3>resolveArtifact</h3>
<p>Resolve artifact to get the real SAML message</p> <h3>storeArtifact</h3>
<p>Store artifact</p> <h3>loadArtifact</h3>
<p>Load artifact</p> <h3>createArtifactResponse</h3>
<p>Create artifact response</p> <h3>processArtRequestMsg</h3>
<p>Process artifact response message</p> <h3>processArtResponseMsg</h3>
<p>Process artifact response message</p> <h3>sendSOAPMessage</h3>
<p>Send SOAP message and get response</p> <h3>createAssertionQuery</h3>
<p>Create a new assertion query</p> <h3>createAttributeRequest</h3>
<p>Create an attribute request</p> <h3>validateAttributeRequest</h3>
<p>Validate an attribute request</p> <h3>processAttributeRequest</h3>
<p>Process an attribute request</p> <h3>buildAttributeResponse</h3>
<p>Build attribute response</p> <h3>processAttributeResponse</h3>
<p>Process an attribute response</p> <h3>getNameIDFormat</h3>
<p>Convert configuration string into SAML2 NameIDFormat string</p> <h3>getHttpMethod</h3>
<p>Convert configuration string into Lasso HTTP Method integer</p> <h3>getHttpMethodString</h3>
<p>Convert configuration Lasso HTTP Method integer into string</p> <h3>getFirstHttpMethod</h3>
<p>Find a suitable HTTP method for an entity with a given protocol</p> <h3>disableSignature</h3>
<p>Modify Lasso signature hint to disable signature</p> <h3>forceSignature</h3>
<p>Modify Lasso signature hint to force signature</p> <h3>disableSignatureVerification</h3>
<p>Modify Lasso signature hint to disable signature verification</p> <h3>forceSignatureVerification</h3>
<p>Modify Lasso signature hint to force signature verification</p> <h3>getAuthnContext</h3>
<p>Convert configuration string into SAML2 AuthnContextClassRef string</p> <h3>timestamp2samldate</h3>
<p>Convert timestamp into SAML2 date format</p> <h3>samldate2timestamp</h3>
<p>Convert SAML2 date format into timestamp</p> <h3>sendLogoutResponseToServiceProvider</h3>
<p>Send logout response issue from a logout request</p> <h3>sendLogoutRequestToProvider</h3>
<p>Send logout request to a provider</p> <h3>sendLogoutRequestToProviders</h3>
<p>Send logout response issue from a logout request to all other providers. If information have to be displayed to users, such as iframe to send HTTP-Redirect or HTTP-POST logout request, then $self-&gt;{_info} will be updated.</p> <h3>checkSignatureStatus</h3>
<p>Check signature status</p> <h3>authnContext2authnLevel</h3>
<p>Return authentication level corresponding to authnContext</p> <h3>authnLevel2authnContext</h3>
<p>Return SAML authentication context corresponding to authnLevel</p> <h3>checkDestination</h3>
<p>If SAML Destination attribute is present, check it</p> <h3>getSamlSession</h3>
<p>Try to recover the SAML session corresponding to id and return session data</p> <h3>createAttribute</h3>
<p>Create a new SAML attribute</p> <h3>createAttributeValue</h3>
<p>Create a new SAML attribute value</p> <h3>getEncryptionMode</h3>
<p>Return Lasso encryption mode</p> <h3>setProviderEncryptionMode</h3>
<p>Set encryption mode on a provider</p> <h3>deleteSAMLSecondarySessions</h3>
<p>Find and delete SAML sessions bounded to a primary session</p> <h3>sendSLOErrorResponse</h3>
<p>Send an SLO error response</p> <h3>getQueryString</h3>
<p>Get query string with or without CGI <b>query_string()</b> method</p> <h3>getSignatureMethod</h3>
<p>Return Lasso signature method</p> <h3>setProviderSignatureMethod</h3>
<p>Set signature method on a provider</p> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Portal::Auth::SAML, Lemonldap::NG::Portal::UserDBSAML</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
