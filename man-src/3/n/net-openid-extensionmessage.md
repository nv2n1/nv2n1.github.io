---
title: "Net::OpenID::ExtensionMessage(3)"
name: "net-openid-extensionmessage"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-extensionmessage/"
description: "Net::OpenID::ExtensionMessage – Base class for extension messages"
---

<p>Net::OpenID::ExtensionMessage – Base class for extension messages</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>DESCRIPTION</h2>
<p>Instances of implementations of the interface provided by this package are returned from various methods in Net::OpenID::Extension implementations.</p> <h2>METHODS</h2> <h3>$emsg-&gt;extension_arguments</h3>
<p>Return a hashref that maps extension namespace aliases as defined in the corresponding Net::OpenID::Extension to hashrefs of key-value pairs for the arguments to include in that namespace.</p>
