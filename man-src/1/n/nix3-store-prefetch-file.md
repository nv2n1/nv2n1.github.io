---
title: "nix3-store-prefetch-file(1)"
name: "nix3-store-prefetch-file"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-store-prefetch-file/"
description: "nix store prefetch-file – download a file into the Nix store"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix store prefetch-file - download a file into the Nix store</p> <h2>Synopsis</h2>
<pre><code>nix store prefetch-file [option…] url</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Download a file to the Nix store:</dd>
</dl>

<pre># nix store prefetch-file https://releases.nixos.org/nix/nix-2.3.10/nix-2.3.10.tar.xz
Downloaded 'https://releases.nixos.org/nix/nix-2.3.10/nix-2.3.10.tar.xz' to
'/nix/store/vbdbi42hgnc4h7pyqzp6h2yf77kw93aw-source' (hash
'sha256-qKheVd5D0BervxMDbt+1hnTKE2aRWC8XCAwc0SeHt6s=').
</pre>
<dl> 
<dt>•</dt> 
<dd>Download a file and get the SHA-512 hash:</dd>
</dl>

<pre># nix store prefetch-file --json --hash-type sha512 \
  https://releases.nixos.org/nix/nix-2.3.10/nix-2.3.10.tar.xz \
| jq -r .hash
sha512-6XJxfym0TNH9knxeH4ZOvns6wElFy3uahunl2hJgovACCMEMXSy42s69zWVyGJALXTI+86tpDJGlIcAySEKBbA==
</pre> <h2>Description</h2>
<p>This command downloads the file <i>url</i> to the Nix store. It prints out the resulting store path and the cryptographic hash of the contents of the file.</p>
<p>The name component of the store path defaults to the last component of <i>url</i>, but this can be overridden using --name.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--executable</dd>
<dd>Make the resulting file executable. Note that this causes the resulting hash to be a NAR hash rather than a flat file hash.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--expected-hash <i>hash</i></dd>
<dd>The expected hash of the file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--hash-type <i>hash-algo</i></dd>
<dd>Hash algorithm (blake3, md5, sha1, sha256, or sha512).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--json</dd>
<dd>Produce output in JSON format, suitable for consumption by another program.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--name <i>name</i></dd>
<dd>Override the name component of the resulting store path. It defaults to the base name of <i>url</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-pretty</dd>
<dd>Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines.</dd></dl>

<pre>            See `--pretty`.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--pretty</dd>
<dd>Print multi-line, indented JSON output for readability.</dd></dl>

<pre>            Default: indent if output is to a terminal.
            This option is only effective when `--json` is also specified.
</pre>
<dl> 
<dt>•</dt> 
<dd><b></b>--unpack</dd>
<dd>Unpack the archive (which must be a tarball or zip file) and add the result to the Nix store.</dd></dl> <h3>Logging-related options</h3>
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
