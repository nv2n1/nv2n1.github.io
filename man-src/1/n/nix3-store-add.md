---
title: "nix3-store-add(1)"
name: "nix3-store-add"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-store-add/"
description: "nix store add – Add a file or directory to the Nix store"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix store add - Add a file or directory to the Nix store</p> <h2>Synopsis</h2>
<pre><code>nix store add [option…] path</code></pre><h2>Description</h2>
<p>Copy <i>path</i> to the Nix store, and print the resulting store path on standard output.</p> <p><b>Warning</b></p>
<p>The resulting store path is not registered as a garbage collector root, so it could be deleted before you have a chance to register it.</p> <h2>Examples</h2>
<p>Add a directory to the store:</p>

<pre># mkdir dir
# echo foo &gt; dir/bar
# nix store add ./dir
/nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir
# cat /nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir/bar
foo
</pre> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--dry-run</dd>
<dd>Show what this command would do without doing it.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--hash-algo <i>hash-algo</i></dd>
<dd>Hash algorithm (blake3, md5, sha1, sha256, or sha512).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--mode <i>content-address-method</i></dd>
<dd>How to compute the content-address of the store object. One of:</dd></dl> <ul> <li><b></b>nar (the default): Serialises the input as a <b>Nix Archive</b> and passes that to the hash function.</li> <li><b></b>flat: Assumes that the input is a single file and <b>directly passes</b> it to the hash function.</li> <li><b></b>text: Like flat, but used for <b>derivations</b> serialized in store object and <b></b>builtins.toFile. For advanced use-cases only; for regular usage prefer nar and flat.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b></b>--name / -n <i>name</i></dd>
<dd>Override the name component of the store path. It defaults to the base name of <i>path</i>.</dd></dl> <h3>Logging-related options</h3>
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
