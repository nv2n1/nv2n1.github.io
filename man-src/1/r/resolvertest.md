---
title: "resolvertest(1)"
name: "resolvertest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resolvertest/"
description: "resolvertest – Test Shibboleth SP attribute resolver"
---

<p>resolvertest – Test Shibboleth SP attribute resolver</p> <h2>SYNOPSIS</h2>
<p>resolvertest -n name -i idp -p protocol [-f format-uri] [-a app]</p><p>resolvertest [-a app] &lt; assertion</p><h2>DESCRIPTION</h2>
<p><b>resolvertest</b> queries the Shibboleth SP attribute resolver and can be used to test attribute release policies and related configuration for a Shibboleth SP. Either a name, IdP, and protocol may be specified on the command-line or <b>resolvertest</b> can take an assertion in XML on standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>app</i></dt> 
<dd>The application ID. If not given, the default is &quot;default&quot;.</dd> 
<dt><b>-i</b> <i>idp</i></dt> 
<dd>The Identity Provider to query for attributes.</dd> 
<dt><b>-f</b> <i>format-uri</i></dt> 
<dd>The URI for the attribute format.</dd> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>The name to look up.</dd> 
<dt><b>-p</b> <i>protocol</i></dt> 
<dd>The protocol to use. Normally, one of the <b>-saml10</b>, <b>-saml11</b>, or <b>-saml2</b> options should be used to specify the protocol, but <b>-p</b> can be used to specify an arbitrary protocol.</dd> 
<dt><b>-saml10</b></dt> 
<dd>Use the SAML 1.0 protocol.</dd> 
<dt><b>-saml11</b></dt> 
<dd>Use the SAML 1.1 protocol.</dd> 
<dt><b>-saml2</b></dt> 
<dd>Use the SAML 2 protocol.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Russ Allbery. This manual page is hereby placed into the public domain by its author.</p>
