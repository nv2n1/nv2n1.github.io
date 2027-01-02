---
title: "Dancer::Plugin::Auth::Extensible::Provider::Base(3)"
name: "dancer-plugin-auth-extensible-provider-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-auth-extensible-provider-base/"
description: "Dancer::Plugin::Auth::Extensible::Provider::Base – base class for authentication providers"
---

<p>Dancer::Plugin::Auth::Extensible::Provider::Base – base class for authentication providers</p> <h2>DESCRIPTION</h2>
<p>Base class for authentication providers. Provides a constructor which handles receiving the realm settings and returning an instance of the provider.</p>
<p>Also provides secure password matching which automatically handles crypted passwords via Crypt::SaltedHash.</p>
<p>Finally, provides the methods which providers must override with their implementation, which will die if they are not overridden.</p>
