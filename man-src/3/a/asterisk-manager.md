---
title: "Asterisk::Manager(3)"
name: "asterisk-manager"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asterisk-manager/"
description: "Asterisk::Manager – Asterisk Manager Interface"
---

<p>Asterisk::Manager – Asterisk Manager Interface</p> <h2>SYNOPSIS</h2>
<pre><code>use Asterisk::Manager;
my $astman = new Asterisk::Manager;
$astman-&gt;user('username');
$astman-&gt;secret('test');
$astman-&gt;host('localhost');
$astman-&gt;connect || die "Could not connect to " . $astman-&gt;host . "!\n";
$astman-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple interface to the asterisk manager interface.</p>
