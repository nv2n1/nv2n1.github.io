---
title: "dub-build(1)"
name: "dub-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-build/"
description: "dub-build – Builds a package (uses the main package in the current working directory by default)"
---

<p>dub-build – Builds a package (uses the main package in the current working directory by default)</p> <h2>SYNOPSIS</h2>
<pre><code>dub build [&lt;package&gt;[@&lt;version-spec&gt;]] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Builds a package (uses the main package in the current working directory by default)</p> <h2>OPTIONS</h2>
<p><b>--temp-build</b></p>
<p>Builds the project in the temp folder if possible.</p>
<p><b>--rdmd</b></p>
<p>Use rdmd instead of directly invoking the compiler</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Forces a recompilation even if the target is up to date</p>
<p><b>-y</b>, <b>--yes</b></p>
<p>Automatic yes to prompts. Assume &quot;yes&quot; as answer to all interactive prompts.</p>
<p><b>-n</b>, <b>--non-interactive</b></p>
<p>Don't enter interactive mode.</p>
<p><b>-d</b>, <b>--deep</b></p>
<p>Build all dependencies, even when main target is a static library.</p>
<p><b>-b</b>, <b>--build</b>=<i>VALUE</i></p>
<p>Specifies the type of build to perform. Note that setting the DFLAGS environment variable will override the build type with custom flags. Possible names:
<br/> debug, plain, release, release-debug, release-nobounds, unittest, profile, profile-gc, docs, ddox, cov, cov-ctfe, unittest-cov, unittest-cov-ctfe, syntax and custom types</p>
<p><b>-c</b>, <b>--config</b>=<i>VALUE</i></p>
<p>Builds the specified configuration. Configurations can be defined in dub.json</p>
<p><b>--override-config</b>=<i>VALUE</i></p>
<p>Uses the specified configuration for a certain dependency. Can be specified multiple times. Format: --override-config=&lt;dependency&gt;/&lt;config&gt;</p>
<p><b>--compiler</b>=<i>VALUE</i></p>
<p>Specifies the compiler binary to use (can be a path). Arbitrary pre- and suffixes to the identifiers below are recognized (e.g. ldc2 or dmd-2.063) and matched to the proper compiler type:
<br/> dmd, gdc, ldc, gdmd, ldmd</p>
<p><b>-a</b>, <b>--arch</b>=<i>VALUE</i></p>
<p>Force a different architecture (e.g. x86 or x86_64)</p>
<p><b>-d</b>, <b>--debug</b>=<i>VALUE</i></p>
<p>Define the specified `debug` version identifier when building - can be used multiple times</p>
<p><b>--d-version</b>=<i>VALUE</i></p>
<p>Define the specified `version` identifier when building - can be used multiple times. Use sparingly, with great power comes great responsibility! For commonly used or combined versions and versions that dependees should be able to use, create configurations in your package.</p>
<p><b>--nodeps</b></p>
<p>Do not resolve missing dependencies before building</p>
<p><b>--build-mode</b>=<i>VALUE</i></p>
<p>Specifies the way the compiler and linker are invoked. Valid values:
<br/> separate (default), allAtOnce, singleFile</p>
<p><b>--single</b></p>
<p>Treats the package name as a filename. The file must contain a package recipe comment.</p>
<p><b>--force-remove</b></p>
<p>Deprecated option that does nothing.</p>
<p><b>--filter-versions</b></p>
<p>[Experimental] Filter version identifiers and debug version identifiers to improve build cache efficiency.</p>
<p><b>--combined</b></p>
<p>Tries to build the whole project in a single compiler run.</p>
<p><b>--print-builds</b></p>
<p>Prints the list of available build types</p>
<p><b>--print-configs</b></p>
<p>Prints the list of available configurations</p>
<p><b>--print-platform</b></p>
<p>Prints the identifiers for the current build platform as used for the build fields in dub.json</p>
<p><b>--parallel</b></p>
<p>Runs multiple compiler instances in parallel, if possible.</p> <h3>COMMON OPTIONS</h3>
<p>See <b>dub</b>(1)</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>DUB succeeded</dd> 
<dt><b>1</b></dt> 
<dd>usage errors, unknown command line flags</dd> 
<dt><b>2</b></dt> 
<dd>package not found, package failed to load, miscellaneous error</dd>
</dl> <h2>FILES</h2>
<p><i>dub.sdl</i>, <i>dub.json</i></p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2018 by The D Language Foundation</p> <h2>ONLINE DOCUMENTATION</h2>
<p>http://code.dlang.org/docs/commandline</p> <h2>SEE ALSO</h2>
<p><b>dub</b>(1), <b>dub-run</b>(1), <b>dub-test</b>(1), <b>rdmd</b>(1)</p>
