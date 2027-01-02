---
title: "nix3-hash-convert(1)"
name: "nix3-hash-convert"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-hash-convert/"
description: "nix hash convert – convert between hash formats"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix hash convert - convert between hash formats</p> <h2>Synopsis</h2>
<pre><code>nix hash convert [option…] hashes…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Convert a hash to nix32 (a base-32 encoding with a Nix-specific character set).</dd>
</dl>

<pre>$ nix hash convert --hash-algo sha1 --to nix32 800d59cfcd3c05e900cb4e214be48f6b886a08df
vw46m23bizj4n8afrc0fj19wrp7mj3c0
</pre>
<dl> 
<dt>•</dt> 
<dd>Convert a hash to <b>the </b>sri format that includes an algorithm specification:</dd>
</dl>

<pre># nix hash convert --hash-algo sha1 800d59cfcd3c05e900cb4e214be48f6b886a08df
sha1-gA1Zz808BekAy04hS+SPa4hqCN8=
</pre>
<dl> 
 
<dd>or with an explicit --to format:</dd>
</dl>

<pre># nix hash convert --hash-algo sha1 --to sri 800d59cfcd3c05e900cb4e214be48f6b886a08df
sha1-gA1Zz808BekAy04hS+SPa4hqCN8=
</pre>
<dl> 
<dt>•</dt> 
<dd>Assert the input format of the hash:</dd>
</dl>

<pre># nix hash convert --hash-algo sha256 --from nix32 ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0=
error: input hash 'ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0=' has format 'base64', but '--from nix32' was specified
# nix hash convert --hash-algo sha256 --from nix32 1b8m03r63zqhnjf7l5wnldhh7c134ap5vpj0850ymkq1iyzicy5s
sha256-ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0=
</pre> <h2>Description</h2>
<p>nix hash convert converts hashes from one encoding to another.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--from <i>hash-format</i></dd>
<dd>Hash format (base16, nix32, base64, sri).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--hash-algo <i>hash-algo</i></dd>
<dd>Hash algorithm (blake3, md5, sha1, sha256, or sha512). Can be omitted for SRI hashes.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--to <i>hash-format</i></dd>
<dd>Hash format (base16, nix32, base64, sri). Default: sri.</dd></dl> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
