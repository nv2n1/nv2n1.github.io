---
title: "gnunet-ecc(1)"
name: "gnunet-ecc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-ecc/"
description: "gnunet-ecc – manipulate GNUnet ECC key files"
---

<p><code>gnunet-ecc</code> – manipulate GNUnet ECC key files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-ecc</code></td> <td>[<code>-g</code> <var>COUNT</var> | <code>--generate-keys=</code><var>COUNT</var>] [<code>-p</code> | <code>--print-public-key</code>] [<code>-P</code> | <code>--print-private-key</code>] [<code>-x</code> | <code>--print-hex</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] ⟨<var>FILENAME</var>⟩  </td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-ecc</code> can be used to create an ECC private key and to print the corresponding public key. You must specify a filename containing an ECC private key in GNUnet format as an argument. If the file does not exist, gnunet-ecc will create a key. This may then take a while. If the option <code>-p</code> is given, the corresponding public key will be printed to the console.</p>
<dl> 
<dt><code>-g</code> <var>COUNT</var> | <code>--generate-keys=</code><var>COUNT</var></dt> 
<dd>Create COUNT public-private key pairs and write them to FILENAME. Used for creating a file for testing.</dd> 
<dt><code>-p</code> | <code>--print-public-key</code></dt> 
<dd>Print the corresponding public key to stdout. This is the value used for PKEY records in GNS.</dd> 
<dt><code>-P</code> | <code>--print-private-key</code></dt> 
<dd>Print the corresponding private key to stdout. This is the value used for PKEY records in GNS.</dd> 
<dt><code>-x</code> | <code>--print-hex</code></dt> 
<dd>Print the corresponding public key to stdout in HEX format. Useful for comparing to Ed25519 keys in X.509 tools.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
