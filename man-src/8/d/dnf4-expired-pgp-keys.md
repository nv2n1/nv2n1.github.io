---
title: "dnf4-expired-pgp-keys(8)"
name: "dnf4-expired-pgp-keys"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-expired-pgp-keys/"
description: "dnf4-expired-pgp-keys – DNF expired-pgp-keys Plugin"
---

<p>dnf4-expired-pgp-keys – DNF expired-pgp-keys Plugin</p> <h2>DESCRIPTION</h2>
<p>The plugin checks for installed but expired PGP keys before executing the transaction. For each expired key, the user is prompted with information about the specific key and can confirm its removal, allowing for the import of an updated key later. When the <b>assumeyes</b> option is configured, expired keys are removed automatically.</p> <h2>CONFIGURATION</h2>
<p>The plugin configuration is in <b>/etc/dnf/plugins/expired-pgp-keys.conf</b>. All configuration options are in the <b>[main]</b> section.</p> <dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>Whether the plugin is enabled. Default value is <b>False</b>.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
