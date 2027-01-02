---
title: "curvedns-keygen(1)"
name: "curvedns-keygen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-curvedns-keygen/"
description: "curvedns-keygen – Generates a key pair for curvedns"
---

<p><b>curvedns-keygen</b> - Generates a key pair for curvedns</p> <h2>SYNOPSIS</h2>
<p>curvedns-keygen</p><p>curvedns-keygen path-of-CurveDNS-installation authoritative-name-server-name</p><h2>DESCRIPTION</h2>
<p>curvedns-keygen(1) is used to generate a keypair for use with curvedns(8). This command can be run in two different forms.</p>
<p>In the first form <b>curvedns-keygen</b> is run without parameters and prints the keys to standard output. An example output looks as follows:</p>
<p>In the second form, <b>curvedns-keygen</b> writes the secret key to a file that is suitable for use with the daemontools service manager in a subdirectory of <i>path-of-CurveDNS-installation</i>. It formats the output to already include the <i>authoritative-name-server-name</i> combined with the DNSCurve public key suitable for publication in the NS set of a DNS zone.</p>
<p><b>Note:</b> On Debian users normally don't need to run this command as a key is automatically generated during package installation. See /usr/share/doc/curvedns/README.Debian for more information.</p> <h2>MANPAGE AUTHOR</h2>
<p>Stephane Neveu <i>stefneveu@gmail.com</i></p> <h2>SEE ALSO</h2>
<p>Installation and configuration from github <i>https://github.com/curvedns/curvedns/blob/master/INSTALL.md</i></p>
