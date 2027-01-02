---
title: "nix3-profile-rollback(1)"
name: "nix3-profile-rollback"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-profile-rollback/"
description: "nix profile rollback – roll back to the previous version or a specified version of a profile"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix profile rollback - roll back to the previous version or a specified version of a profile</p> <h2>Synopsis</h2>
<pre><code>nix profile rollback [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Roll back your default profile to the previous version:</dd>
</dl>

<pre># nix profile rollback
switching profile from version 519 to 518
</pre>
<dl> 
<dt>•</dt> 
<dd>Switch your default profile to version 510:</dd>
</dl>

<pre># nix profile rollback --to 510
switching profile from version 518 to 510
</pre> <h2>Description</h2>
<p>This command switches a profile to the most recent version older than the currently active version, or if --to <i>N</i> is given, to version <i>N</i> of the profile. To see the available versions of a profile, use nix profile history.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--dry-run</dd>
<dd>Show what this command would do without doing it.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile <i>path</i></dd>
<dd>The profile to operate on.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--to <i>version</i></dd>
<dd>The profile version to roll back to.</dd></dl> <h3>Logging-related options</h3>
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
