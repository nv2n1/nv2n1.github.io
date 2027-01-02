---
title: "mkdhparams(8)"
name: "mkdhparams"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkdhparams/"
description: "mkdhparams – Create new DH parameters for the Courier Mail Server"
---

<p>mkdhparams – Create new DH parameters for the Courier Mail Server</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/mkdhparams</code></pre><h2>DESCRIPTION</h2>
<p>This script is intended to be executed from a cron job, monthly. If the file /etc/courier/dhparams.pem is older than 25 days, the script creates a new file. This file contains pregenerated DH parameters for the Courier Mail Server.</p>
<p>The <b>DH_BITS</b> environment variable, if set controls the length of the generated DH parameters. It gets passed, verbatim, to either the <b>dhparam</b> OpenSSL command, or the <b>--sec-param</b> option to GnuTLS's <b>certtool</b>. The default value is 768 for OpenSSL, and “high” for GnuTLS.</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
