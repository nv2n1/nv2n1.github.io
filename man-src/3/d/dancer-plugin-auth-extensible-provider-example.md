---
title: "Dancer::Plugin::Auth::Extensible::Provider::Example(3)"
name: "dancer-plugin-auth-extensible-provider-example"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-auth-extensible-provider-example/"
description: "Dancer::Plugin::Auth::Extensible::Example – example authentication provider"
---

<p>Dancer::Plugin::Auth::Extensible::Example – example authentication provider</p> <h2>DESCRIPTION</h2>
<p>This class is intended as an example of what an authentication provider class should do. It is not intended for serious use (clearly).</p>
<p>See Dancer::Plugin::Auth::Extensible for details on how to use the authentication framework, including how to pick a more useful authentication provider.</p>
<p>However, if you just want to test the framework, or want an example to work from to build your own authentication provider class, this may be of use.</p> <h2>Class methods</h2>
<dl> 
<dt>authenticate_user</dt> 
<dd>Given the username and password entered by the user, return true if they are authenticated, or false if not.</dd> 
<dt>get_user_details</dt> 
<dd>Given a username, return details about the user. The details returned will vary depending on the provider; some providers may be able to return various data about the user, some may not, depending on the authentication source. <p>Details should be returned as a hashref.</p> </dd> 
<dt>get_user_roles</dt> 
<dd>Given a username, return a list of roles that user has.</dd>
</dl>
