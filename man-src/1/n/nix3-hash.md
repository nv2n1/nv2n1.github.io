---
title: "nix3-hash(1)"
name: "nix3-hash"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-hash/"
description: "nix hash – compute and convert cryptographic hashes"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix hash - compute and convert cryptographic hashes</p> <h2>Synopsis</h2>
<p>nix hash [option…] subcommand</p><p>where subcommand is one of the following:</p><p>Available commands:</p><ul> <li><b></b>nix hash file - print cryptographic hash of a regular file  </li> <li><b></b>nix hash path - print cryptographic hash of the NAR serialisation of a path  </li> <li><b></b>nix hash to-base16 - convert a hash to base-16 representation (deprecated, use nix hash convert instead)  </li> <li><b></b>nix hash to-base32 - convert a hash to base-32 representation (deprecated, use nix hash convert instead)  </li> <li><b></b>nix hash to-base64 - convert a hash to base-64 representation (deprecated, use nix hash convert instead)  </li> <li><b></b>nix hash to-sri - convert a hash to SRI representation (deprecated, use nix hash convert instead)</li>
</ul><p>:</p><dl> 
<dt>•</dt> 
<dd><b></b>nix hash convert - convert between hash formats</dd>
</dl><h2>Options</h2> <h3>Logging-related options</h3>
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
