---
title: "random-ip(1)"
name: "random-ip"
section: "1"
letter: "r"
url: "/docs/linux/man/1-random-ip/"
description: "random-ip – print random IPv4 addresses"
---

<p>random-ip – print random IPv4 addresses</p> <h2>SYNOPSIS</h2>
<pre><code>random-ip [loops] [byte1] [byte2] [byte3]</code></pre><h2>DESCRIPTION</h2>
<p>Program <b>random-ip</b> prints <i>loops</i> random ipv4 addresses, one per line. If <i>loops</i> command line argument is not specified, it defaults to 10000. Further command line arguments fix first, second and third octet of generated addressed to specified values. They are interpreted as decimal integers in range from 0 to 255.</p> <h2>ERRORS</h2>
<p>This program does not any input value validation, any command line arguments are accepted. If argument does not parse as proper decimal integer, value of longest prefix, that do parse is used.</p>
<p>If arguments that specify octets in generated addresses are lesser then 0 or bigger then 255, the value is interpreted modulo 256.</p>
