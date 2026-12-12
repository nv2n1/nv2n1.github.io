---
title: "burp_ca(8)"
name: "burp_ca"
section: "8"
letter: "b"
url: "/docs/linux/man/8-burp_ca/"
description: "burp_ca – program for generating certificates for use with burp"
---

<p>burp_ca &#8211; program for generating certificates for use with burp</p>
<h2>Synopsis</h2>
<p><code>burp_ca</code> [<i>options</i>]<br/>
 A script for generating certificates for use with burp. This script comes with the burp backup and restore package, and was contributed by Patrick Koppen. </p>
<h2>Options</h2>
<dl>
<dt><code>-h|--help</code></dt>
<dd>show help</dd>
<dt><code>-i|--init</code></dt>
<dd>inititalize CA</dd>
<dt><code>-k|--key</code></dt>
<dd>generate new key</dd>
<dt><code>-r|--request </code></dt>
<dd>generate certificate sign request</dd>
<dt><code>-s|--sign</code></dt>
<dd>sign csr (use &#8211;ca &lt;ca&gt; and &#8211;name &lt;name&gt;)</dd>
<dd><code>--batch</code> do not prompt for anything</dd>
<dd><code>--revoke</code> <code>&lt;number&gt;</code> revoke certificate with serial number</dd>
<dd><code>--crl</code> generate certificate revoke list</dd>
<dt><code>-d|--dir</code> <code>&lt;dir&gt;</code></dt>
<dd>ca output dir (default: /etc/burp/CA)</dd>
<dt><code>-c|--config</code></dt>
<dd>config file (default: /etc/burp/CA.cnf)</dd>
<dt><code>-n|--name</code></dt>
<dd>name (default: builder)</dd>
<dt><code>-D|--days</code></dt>
<dd>valid days for certificate (default in config file)</dd>
<dd><code>--ca_days</code> valid days for CA certificate (default: 3650)</dd>
<dt><code>-S|--size</code></dt>
<dd>key size (default: 2048)</dd>
<dt><code>-a|--ca</code></dt>
<dd>ca name if different from name</dd>
<dt><code>-f|--dhfile</code> <code>&lt;path&gt;</code></dt>
<dd>generate a new dhfile</dd></dl>
<h2></h2>
<h2>Bugs</h2>
<p>If you find bugs, please report them to the email list. See the website &lt;<a rel="nofollow" href="http://burp.grke.net/">http://burp.grke.net/</a>&gt; for details. </p>
<h2>Author</h2>
<p>The main author of Burp is Graham Keeling.</p>
<h2>Copyright</h2>
<p>See the LICENCE file included with the source distribution.</p>
