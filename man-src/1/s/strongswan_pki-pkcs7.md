---
title: "strongswan_pki-pkcs7(1)"
name: "strongswan_pki-pkcs7"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strongswan_pki-pkcs7/"
description: "pki –pkcs7 – Provides PKCS#7 wrap/unwrap functions"
---

<p>pki &#8211;pkcs7 &#8211; Provides PKCS#7 wrap/unwrap functions</p>
<h2>Synopsis</h2>
<p><code>--sign</code>|<code>--verify</code>|<code>--encrypt</code>|<code>--decrypt</code>|<code>--show</code> [ <code>--in </code><i>file</i> ] [ <code>--cert </code><i>file</i> ] [ <code>--key </code><i>file</i> ] [ <code>--debug </code><i>level</i> ] <code>--options~</code><i>file</i> <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>This sub-command of <code><a href="/docs/linux/man/1-pki/">pki</a></code>(1) provides functions to wrap/unwrap PKCS#7 containers.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-h, --help</code></dt>
<dd>Print usage information with a summary of the available options.</dd>
<dt><code>-v, --debug </code><i>level</i></dt>
<dd>Set debug level, default: 1.</dd>
<dt><code>-+, --options </code><i>file</i></dt>
<dd>Read command line options from <i>file</i>.</dd>
<dt><code>-s, --sign</code></dt>
<dd>Create PKCS#7 signed-data.</dd>
<dt><code>-u, --verify</code></dt>
<dd>Verify PKCS#7 signed-data.</dd>
<dt><code>-e, --encrypt</code></dt>
<dd>Create PKCS#7 enveloped-data.</dd>
<dt><code>-e, --decrypt</code></dt>
<dd>Decrypt PKCS#7 enveloped-data.</dd>
<dt><code>-p, --show</code></dt>
<dd>Show information about PKCS#7 container, list certificates.</dd>
<dt><code>-i, --in </code><i>file</i></dt>
<dd>PKCS#7 input file. If not given the input is read from <i>STDIN</i>.</dd>
<dt><code>-k, --key </code><i>file</i></dt>
<dd>Private key used for <code>--sign</code> and <code>--decrypt.</code></dd>
<dt><code>-c, --cert </code><i>file</i></dt>
<dd>Certificate for <code>--sign</code>, <code>--verify</code> and <code>--encrypt.</code> Can be used multiple times.</dd></dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-pki/">pki</a></code>(1)</p>
