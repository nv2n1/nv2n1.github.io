---
title: "libdnf5-expired-pgp-keys(8)"
name: "libdnf5-expired-pgp-keys"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libdnf5-expired-pgp-keys/"
description: "libdnf5-expired-pgp-keys – Expired PGP Keys Plugin"
---

<p>libdnf5-expired-pgp-keys – Expired PGP Keys Plugin</p> <h2>DESCRIPTION</h2>
<p>The plugin checks for installed but expired PGP keys before executing the transaction. For each expired key, the user is prompted with information about the specific key and can confirm its removal, allowing for the import of an updated key later. When the <b>assumeyes</b> option is configured, expired keys are removed automatically.</p> <h2>CONFIGURATION</h2>
<p>The plugin configuration is in <b>/etc/dnf/libdnf5-plugins/expired-pgp-keys.conf</b>. All configuration options are in the <b>[main]</b> section.</p> <dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>Whether the plugin is enabled. Default value is <b>True</b>.</dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
