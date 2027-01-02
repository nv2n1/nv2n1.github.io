---
title: "dub-describe(1)"
name: "dub-describe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-describe/"
description: "dub-describe – Prints a JSON description of the project and its dependencies"
---

<p>dub-describe – Prints a JSON description of the project and its dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dub describe [&lt;package&gt;[@&lt;version-spec&gt;]] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Prints a JSON build description for the root package an all of their dependencies in a format similar to a JSON package description file. This is useful mostly for IDEs.</p>

<p>All usual options that are also used for build/run/generate apply.</p>

<p>When --data=VALUE is supplied, specific build settings for a project will be printed instead (by default, formatted for the current compiler).</p>

<p>The --data=VALUE option can be specified multiple times to retrieve several pieces of information at once. A comma-separated list is also acceptable (ex: --data=dflags,libs). The data will be output in the same order requested on the command line.</p>

<p>The accepted values for --data=VALUE are:</p>

<p>main-source-file, dflags, lflags, libs, linker-files, source-files, versions, debug-versions, import-paths, string-import-paths, import-files, options</p>

<p>The following are also accepted by --data if --data-list is used:</p>

<p>target-type, target-path, target-name, working-directory, copy-files, string-import-files, pre-generate-commands, post-generate-commands, pre-build-commands, post-build-commands, pre-run-commands, post-run-commands, requirements</p> <h2>OPTIONS</h2>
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
<p><b>--import-paths</b></p>
<p>Shortcut for --data=import-paths --data-list</p>
<p><b>--string-import-paths</b></p>
<p>Shortcut for --data=string-import-paths --data-list</p>
<p><b>--data</b>=<i>VALUE</i></p>
<p>Just list the values of a particular build setting, either for this package alone or recursively including all dependencies. Accepts a comma-separated list. See above for more details and accepted possibilities for VALUE.</p>
<p><b>--data-list</b></p>
<p>Output --data information in list format (line-by-line), instead of formatting for a compiler command line.</p>
<p><b>--data-0</b></p>
<p>Output --data information using null-delimiters, rather than spaces or newlines. Result is usable with, ex., xargs -0.</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-generate</b>(1)</p>
