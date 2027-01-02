---
title: "nix3-profile-wipe-history(1)"
name: "nix3-profile-wipe-history"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-profile-wipe-history/"
description: "nix profile wipe-history – delete non-current versions of a profile"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix profile wipe-history - delete non-current versions of a profile</p> <h2>Synopsis</h2>
<pre><code>nix profile wipe-history [option…]</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Delete all versions of the default profile older than 100 days:</dd>
</dl>

<pre># nix profile wipe-history --profile /tmp/profile --older-than 100d
removing profile version 515
removing profile version 514
</pre> <h2>Description</h2>
<p>This command deletes non-current versions of a profile, making it impossible to roll back to these versions. By default, all non-current versions are deleted. With --older-than <i>N</i>d, all non-current versions older than <i>N</i> days are deleted.</p> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--dry-run</dd>
<dd>Show what this command would do without doing it.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--older-than <i>age</i></dd>
<dd>Delete versions older than the specified age. <i>age</i> must be in the format <i>N</i>d, where <i>N</i> denotes a number of days.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--profile <i>path</i></dd>
<dd>The profile to operate on.</dd></dl> <h3>Logging-related options</h3>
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
