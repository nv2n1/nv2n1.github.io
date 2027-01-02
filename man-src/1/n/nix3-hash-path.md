---
title: "nix3-hash-path(1)"
name: "nix3-hash-path"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-hash-path/"
description: "nix hash path – print cryptographic hash of the NAR serialisation of a path"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix hash path - print cryptographic hash of the NAR serialisation of a path</p> <h2>Synopsis</h2>
<pre><code>nix hash path [option…] paths…</code></pre><h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--algo <i>hash-algo</i></dd>
<dd>Hash algorithm (blake3, md5, sha1, sha256, or sha512).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--base16</dd>
<dd>Print the hash in base-16 format.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--base32</dd>
<dd>Print the hash in base-32 (Nix-specific) format.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--base64</dd>
<dd>Print the hash in base-64 format.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--format <i>hash-format</i></dd>
<dd>Hash format (base16, nix32, base64, sri). Default: sri.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--mode <i>file-ingestion-method</i></dd>
<dd>How to compute the hash of the input. One of:</dd></dl> <ul> <li>nar (the default): Serialises the input as a <b>Nix Archive</b> and passes that to the hash function.</li> <li>flat: Assumes that the input is a single file and <b>directly passes</b> it to the hash function.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b></b>--sri</dd>
<dd>Print the hash in SRI format.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--type <i>hash-algo</i></dd>
<dd>Hash algorithm (blake3, md5, sha1, sha256, or sha512).</dd></dl> <h3>Logging-related options</h3>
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
