---
title: "nix3-key-generate-secret(1)"
name: "nix3-key-generate-secret"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-key-generate-secret/"
description: "nix key generate-secret – generate a secret key for signing store paths"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix key generate-secret - generate a secret key for signing store paths</p> <h2>Synopsis</h2>
<pre><code>nix key generate-secret [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Generate a new secret key:</dd>
</dl>

<pre># nix key generate-secret --key-name cache.example.org-1 &gt; ./secret-key
</pre>
<dl> 
 
<dd>We can then use this key to sign the closure of the Hello package:</dd>
</dl>

<pre># nix build nixpkgs#hello
# nix store sign --key-file ./secret-key --recursive ./result
</pre>
<dl> 
 
<dd>Finally, we can verify the store paths using the corresponding public key:</dd>
</dl>

<pre># nix store verify --trusted-public-keys $(nix key convert-secret-to-public &lt; ./secret-key) ./result
</pre> <h2>Description</h2>
<p>This command generates a new Ed25519 secret key for signing store paths and prints it on standard output. Use nix key convert-secret-to-public to get the corresponding public key for verifying signed store paths.</p>
<p>The mandatory argument --key-name specifies a key name (such as cache.example.org-1). It is used to look up keys on the client when it verifies signatures. It can be anything, but it’s suggested to use the host name of your cache (e.g. cache.example.org) with a suffix denoting the number of the key (to be incremented every time you need to revoke a key).</p> <h2>Format</h2>
<p>Both secret and public keys are represented as the key name followed by a base-64 encoding of the Ed25519 key data, e.g.</p>

<pre>cache.example.org-0:E7lAO+MsPwTFfPXsdPtW8GKui/5ho4KQHVcAGnX+Tti1V4dUxoVoqLyWJ4YESuZJwQ67GVIksDt47og+tPVUZw==
</pre> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--key-name <i>name</i></dd>
<dd>Identifier of the key (e.g. cache.example.org-1).</dd></dl> <h3>Logging-related options</h3>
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
