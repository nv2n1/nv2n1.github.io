---
title: "nix3-store(1)"
name: "nix3-store"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-store/"
description: "nix store – manipulate a Nix store"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix store - manipulate a Nix store</p> <h2>Synopsis</h2>
<p>nix store [option…] subcommand</p><p>where subcommand is one of the following:</p><p>Available commands:</p><ul> <li><b></b>nix store add - Add a file or directory to the Nix store  </li> <li><b></b>nix store add-file - Deprecated. Use <b></b>nix store add --mode flat instead.  </li> <li><b></b>nix store add-path - Deprecated alias to <b></b>nix store add.  </li> <li><b></b>nix store cat - print the contents of a file in the Nix store on stdout  </li> <li><b></b>nix store copy-log - copy build logs between Nix stores  </li> <li><b></b>nix store copy-sigs - copy store path signatures from substituters  </li> <li><b></b>nix store delete - delete paths from the Nix store  </li> <li><b></b>nix store diff-closures - show what packages and versions were added and removed between two closures  </li> <li><b></b>nix store dump-path - serialise a store path to stdout in NAR format  </li> <li><b></b>nix store gc - perform garbage collection on a Nix store  </li> <li><b></b>nix store info - test whether a store can be accessed  </li> <li><b></b>nix store ls - show information about a path in the Nix store  </li> <li><b></b>nix store make-content-addressed - rewrite a path or closure to content-addressed form  </li> <li><b></b>nix store optimise - replace identical files in the store by hard links  </li> <li><b></b>nix store path-from-hash-part - get a store path from its hash part  </li> <li><b></b>nix store prefetch-file - download a file into the Nix store  </li> <li><b></b>nix store repair - repair store paths  </li> <li><b></b>nix store sign - sign store paths with a local key  </li> <li><b></b>nix store verify - verify the integrity of store paths</li>
</ul><p>Available commands:</p><dl> 
<dt>•</dt> 
<dd><b></b>nix store roots-daemon - run a daemon that returns garbage collector roots on request</dd>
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
