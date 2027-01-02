---
title: "Dancer::Plugin::Auth::Extensible::Provider::Unix(3)"
name: "dancer-plugin-auth-extensible-provider-unix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-auth-extensible-provider-unix/"
description: "Dancer::Plugin::Auth::Extensible::Unix – authenticate *nix system accounts"
---

<p>Dancer::Plugin::Auth::Extensible::Unix – authenticate *nix system accounts</p> <h2>DESCRIPTION</h2>
<p>An authentication provider for Dancer::Plugin::Auth::Extensible which authenticates Linux/Unix system accounts.</p>
<p>Uses Unix::Passwd::File to read user details, and Authen::Simple::PAM to perform authentication via PAM.</p>
<p>The &quot;get_user_details&quot; call for this provider will return information from the &quot;passwd&quot; file - expect &quot;gecos&quot;, &quot;gid&quot;, &quot;uid&quot;, &quot;home&quot;, &quot;shell&quot;, &quot;uid&quot;.</p>
<p>Unix group membership is used as a reasonable facsimile for roles - this seems sensible.</p>
