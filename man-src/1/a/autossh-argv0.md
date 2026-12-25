---
title: "autossh-argv0(1)"
name: "autossh-argv0"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autossh-argv0/"
description: "ssh-argv0 – replaces the old ssh command-name as hostname handling"
---

<p><code>ssh-argv0</code> – replaces the old ssh command-name as hostname handling</p> <h2>SYNOPSIS</h2>
<p>hostname | user@hostname [-l login_name] [command]</p><p>hostname | user@hostname [-afgknqstvxACNTX1246] [-b bind_address] [-c cipher_spec] [-e escape_char] [-i identity_file] [-l login_name] [-m mac_spec] [-o option] [-p port] [-F configfile] [-L port:host:hostport] [-R port:host:hostport] [-D port] [command]</p><h2>DESCRIPTION</h2>
<p><code>ssh-argv0</code> replaces the old ssh command-name as hostname handling. If you link to this script with a hostname then executing the link is equivalent to having executed ssh with that hostname as an argument. All other arguments are passed to ssh and will be processed normally.</p> <h2>OPTIONS</h2>
<p>See <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</p> <h2>FILES</h2>
<p>See <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</p> <h2>AUTHORS</h2>
<p>OpenSSH is a derivative of the original and free ssh 1.2.12 release by Tatu Ylonen. Aaron Campbell, Bob Beck, Markus Friedl, Niels Provos, Theo de Raadt and Dug Song removed many bugs, re-added newer features and created OpenSSH. Markus Friedl contributed the support for SSH protocol versions 1.5 and 2.0. Natalie Amery wrote this ssh-argv0 script and the associated documentation.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1)</p>
