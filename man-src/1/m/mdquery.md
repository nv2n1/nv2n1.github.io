---
title: "mdquery(1)"
name: "mdquery"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdquery/"
description: "mdquery – Query Shibboleth metadata"
---

<p>mdquery – Query Shibboleth metadata</p> <h2>SYNOPSIS</h2>
<p>mdquery -e entity [-a app] [-nostrict]</p><p>mdquery -e entity -r role -p protocol [-a app] [-ns namespace] [-nostrict]</p><h2>DESCRIPTION</h2>
<p><b>mdquery</b> queries and displays Shibboleth SP metadata. It is primarily a debugging tool to use in conjunction with advice from the Shibboleth mantaininers. It can display either the metadata for an entity or the metadata for a particular role.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>app</i></dt> 
<dd>Specifies the application ID for which to retrieve metadata. If not given the default is &quot;default&quot;.</dd> 
<dt><b>-e</b> <i>entity</i></dt> 
<dd>Specifies the entity ID for which to show metadata. Normally this is the entity descriptor ID for an entity with which one is having a problem (such as the entity ID for the local SP).</dd> 
<dt><b>-nostrict</b></dt> 
<dd>Relax the strictness of checking (such as of expiration dates).</dd> 
<dt><b>-ns</b> <i>namespace</i></dt> 
<dd>When retrieving metadata for a particular role, specify the namespace. If not given, the default is the SAML20MD namespace.</dd> 
<dt><b>-p</b> <i>protocol</i></dt> 
<dd>Specify a protocol when retrieving metadata for a particular role. Normally one would use the <b>-saml10</b>, <b>-saml11</b>, or <b>-saml2</b> options to specify the protocol name, but this option allows an arbitrary protocol to be specified.</dd> 
<dt><b>-saml10</b></dt> 
<dd>Specify a protocol of SAML 1.0.</dd> 
<dt><b>-saml11</b></dt> 
<dd>Specify a protocol of SAML 1.1.</dd> 
<dt><b>-saml2</b></dt> 
<dd>Specify a protocol of SAML 2.0.</dd> 
<dt><b>-r</b> <i>role</i></dt> 
<dd>Retrieve the metadata for a particular role. Normally one would use the <b>-idp</b>, <b>-aa</b>, <b>-pdp</b>, or <b>-sp</b> options to specify the role name, but this option allows an arbitrary role to be specified.</dd> 
<dt><b>-idp</b></dt> 
<dd>Specify a role of IDPSSODescriptor.</dd> 
<dt><b>-aa</b></dt> 
<dd>Specify a role of AttributeAuthorityDescriptor.</dd> 
<dt><b>-pdp</b></dt> 
<dd>Specify a role of PDPDescriptor.</dd> 
<dt><b>-sp</b></dt> 
<dd>Specify a role of SPSSODescriptor.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Russ Allbery. This manual page is hereby placed into the public domain by its author.</p>
