---
title: "gnunet-revocation(1)"
name: "gnunet-revocation"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-revocation/"
description: "gnunet-revocation – revoke private keys (of egos) in GNUnet"
---

<p><code>gnunet-revocation</code> – revoke private keys (of egos) in GNUnet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-revocation</code></td> <td>[<code>-t</code> <var>KEY</var> | <code>--test=</code><var>KEY</var>] [<code>-e</code> <var>EPOCHS</var> | <code>--epochs=</code><var>EPOCHS</var>] [<code>-R</code> <var>NAME</var> | <code>--revoke=</code><var>NAME</var>] [<code>-p</code> | <code>--perform</code>] [<code>-f</code> <var>NAME</var> | <code>--filename=</code><var>NAME</var>] [<code>-c</code> <var>FILENAME,</var> <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-revocation</code> can be used to verify if a key has been revoked, to create a revocation certificate for later revocation, to instantly revoke a key and to use a pre-generated revocation certificate to revoke a key. Upon successful revocation, all peers will be informed about the invalidity of the key. As this is an expensive operation, GNUnet requires the issuer of the revocation to perform an expensive proof-of-work computation before they will be allowed to perform the revocation. gnunet-revocation will perform this computation. The computation can be performed ahead of time, with the resulting revocation certificate being stored in a file for later &quot;instant&quot; use. gnunet-revocation also makes is possible to resume the pre-calculation of a revocation --- simply abort a running proof-of-work calculation with CTRL-C, and the existing revocation certificate file will contain the status of the computation. Note that performing a revocation proof-of-work is deliberately VERY expensive. Depending on your CPU, the calculation can take days or weeks.</p>
<dl> 
<dt><code>-t</code> <var>KEY</var> | <code>--test=</code><var>KEY</var></dt> 
<dd>Check if the given KEY (ASCII-encoded public key required) has been revoked.</dd> 
<dt><code>-e</code> <var>EPOCHS</var> | <code>--epochs=</code><var>EPOCHS</var></dt> 
<dd>Number of epochs for which the revocation should be valid (default: 1)</dd> 
<dt><code>-R</code> <var>NAME</var> | <code>--revoke=</code><var>NAME</var></dt> 
<dd>Calculate or perform revocation for the ego with the given NAME.</dd> 
<dt><code>-p</code> | <code>--perform</code></dt> 
<dd>Actually perform the revocation as soon as possible (do not just generate a revocation certificate, use it). Must be supplied to actually perform the revocation.</dd> 
<dt><code>-f</code> <var>NAME</var> | <code>--filename=</code><var>NAME</var></dt> 
<dd>Use NAME as the name of the file that is to contain the revocation certificate. Intermediate computation results will be stored here, as well as the final revocation certificate. When used together with -p, this file will be inspected to see if it contains a valid certificate for instant revocation, in which case the revocation can be performed instantly. If the given file contains anything (a valid certificate, with or without the completed proof-of-work) there is no need to supply the &quot;-R&quot; option or to still have the private key of the ego to perform the revocation.</dd> 
<dt><code>-c</code> <var>FILENAME,</var> <code>--config=</code><var>FILENAME</var></dt> 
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
