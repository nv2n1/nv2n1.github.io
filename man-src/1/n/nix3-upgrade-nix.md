---
title: "nix3-upgrade-nix(1)"
name: "nix3-upgrade-nix"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-upgrade-nix/"
description: "nix upgrade-nix – upgrade Nix to the latest stable version"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix upgrade-nix - upgrade Nix to the latest stable version</p> <h2>Synopsis</h2>
<pre><code>nix upgrade-nix [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Upgrade Nix to the stable version declared in Nixpkgs:</dd>
</dl>

<pre># nix upgrade-nix
</pre>
<dl> 
<dt>•</dt> 
<dd>Upgrade Nix in a specific profile:</dd>
</dl>

<pre># nix upgrade-nix --profile ~alice/.local/state/nix/profiles/profile
</pre> <h2>Description</h2>
<p>This command upgrades Nix to the stable version.</p>
<p>By default, the latest stable version is defined by Nixpkgs, in <b>nix-fallback-paths.nix</b> and updated manually. It may not always be the latest tagged release.</p>
<p>By default, it locates the directory containing the nix binary in the $PATH environment variable. If that directory is a Nix profile, it will upgrade the nix package in that profile to the latest stable binary release.</p>
<p>You cannot use this command to upgrade Nix in the system profile of a NixOS system (that is, if nix is found in /run/current-system).</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--dry-run</dd>
<dd>Show what this command would do without doing it.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--nix-store-paths-url <i>url</i></dd>
<dd>The URL of the file that contains the store paths of the latest Nix release.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile / -p <i>profile-dir</i></dd>
<dd>The path to the Nix profile to upgrade.</dd></dl> <h3>Logging-related options</h3>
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
