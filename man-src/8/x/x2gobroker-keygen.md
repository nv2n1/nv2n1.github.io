---
title: "x2gobroker-keygen(8)"
name: "x2gobroker-keygen"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gobroker-keygen/"
description: "x2gobroker-keygen – Generate SSH keys for X2Go Session Broker"
---

<p>x2gobroker-keygen – Generate SSH keys for X2Go Session Broker</p> <h2>SYNOPSIS</h2>
<pre><code>x2gobroker-keygen
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gobroker-keygen</b> generates a SSH pub/priv key pair and makes it usable through X2Go Session Broker.</p>
<p>This command has to be execute once per broker installation and requires root privileges.</p> <h2>COMMON OPTIONS</h2>
<p><b>x2gobroker-keygen</b> accepts the following common options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help with all available command line options and exit.</dd> 
<dt><b>-t {RSA,DSA}, --key_type {RSA,DSA}</b></dt> 
<dd>SSH pub/priv key type (allowed values: RSA, DSA).</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Re-generate SSH pub/priv key pair and enforce overwriting of existing key pair files. <p>WARNING: you will loose previously create key files when this option is used.</p> </dd>
</dl> <h2>FILES</h2>
<p>~x2gobroker/.ssh/*</p> <h2>AUTHOR</h2>
<p>This manual has been written for the X2Go project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
