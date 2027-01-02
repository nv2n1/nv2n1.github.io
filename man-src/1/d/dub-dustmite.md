---
title: "dub-dustmite(1)"
name: "dub-dustmite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-dustmite/"
description: "dub-dustmite – Create reduced test cases for build errors"
---

<p>dub-dustmite – Create reduced test cases for build errors</p> <h2>SYNOPSIS</h2>
<pre><code>dub dustmite &lt;destination-path&gt; OPTIONS... [-- &lt;application arguments...&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command uses the Dustmite utility to isolate the cause of build errors in a DUB project.</p>

<p>It will create a copy of all involved packages and run dustmite on this copy, leaving a reduced test case.</p>

<p>Determining the desired error condition is done by checking the compiler/linker status code, as well as their output (stdout and stderr combined). If --program-status or --program-regex is given and the generated binary is an executable, it will be executed and its output will also be incorporated into the final decision.</p> <h2>OPTIONS</h2>
<p><b>--compiler-status</b>=<i>VALUE</i></p>
<p>The expected status code of the compiler run</p>
<p><b>--compiler-regex</b>=<i>VALUE</i></p>
<p>A regular expression used to match against the compiler output</p>
<p><b>--linker-status</b>=<i>VALUE</i></p>
<p>The expected status code of the linker run</p>
<p><b>--linker-regex</b>=<i>VALUE</i></p>
<p>A regular expression used to match against the linker output</p>
<p><b>--program-status</b>=<i>VALUE</i></p>
<p>The expected status code of the built executable</p>
<p><b>--program-regex</b>=<i>VALUE</i></p>
<p>A regular expression used to match against the program output</p>
<p><b>--test-package</b>=<i>VALUE</i></p>
<p>Perform a test run - usually only used internally</p>
<p><b>--combined</b></p>
<p>Builds multiple packages with one compiler run</p>
<p><b>--no-redirect</b></p>
<p>Don't redirect stdout/stderr streams of the test command</p>
<p><b>--strategy</b>=<i>VALUE</i></p>
<p>Set strategy (careful/lookback/pingpong/indepth/inbreadth)</p>
<p><b>-j</b></p>
<p>Set number of look-ahead processes</p>
<p><b>--trace</b></p>
<p>Save all attempted reductions to DIR.trace</p>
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
<p>[Experimental] Filter version identifiers and debug version identifiers to improve build cache efficiency.</p> <h3>COMMON OPTIONS</h3>
<p>See <b>dub</b>(1)</p> <h2>EXIT STATUS</h2>
<p>Forwards the exit code from <b>dustmite</b>(1)</p> <h2>FILES</h2>
<p><i>dub.sdl</i>, <i>dub.json</i></p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2018 by The D Language Foundation</p> <h2>ONLINE DOCUMENTATION</h2>
<p>http://code.dlang.org/docs/commandline</p> <h2>SEE ALSO</h2>
<p><b>dub</b>(1), <b>dub-lint</b>(1), <b>dub-test</b>(1), <b>dustmite</b>(1)</p>
