---
title: "dub-test(1)"
name: "dub-test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-test/"
description: "dub-test – Executes the tests of the selected package"
---

<p>dub-test – Executes the tests of the selected package</p> <h2>SYNOPSIS</h2>
<pre><code>dub test [&lt;package&gt;[@&lt;version-spec&gt;]] OPTIONS... [-- &lt;application arguments...&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Builds the package and executes all contained unit tests.</p>

<p>If no explicit configuration is given, an existing &quot;unittest&quot; configuration will be preferred for testing. If none exists, the first library type configuration will be used, and if that doesn't exist either, the first executable configuration is chosen.</p>

<p>When a custom main file (--main-file) is specified, only library configurations can be used. Otherwise, depending on the type of the selected configuration, either an existing main file will be used (and needs to be properly adjusted to just run the unit tests for 'version(unittest)'), or DUB will generate one for library type configurations.</p>

<p>Finally, if the package contains a dependency to the &quot;tested&quot; package, the automatically generated main file will use it to run the unit tests.</p> <h2>OPTIONS</h2>
<p><b>--temp-build</b></p>
<p>Builds the project in the temp folder if possible.</p>
<p><b>--main-file</b>=<i>VALUE</i></p>
<p>Specifies a custom file containing the main() function to use for running the tests.</p>
<p><b>--combined</b></p>
<p>Tries to build the whole project in a single compiler run.</p>
<p><b>--parallel</b></p>
<p>Runs multiple compiler instances in parallel, if possible.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Forces a recompilation even if the target is up to date</p>
<p><b>--coverage</b></p>
<p>Enables code coverage statistics to be generated.</p>
<p><b>--coverage-ctfe</b></p>
<p>Enables code coverage (including CTFE) statistics to be generated.</p>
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
<p><b>dub</b>(1), <b>dub-build</b>(1), <b>dub-dustmite</b>(1), <b>dub-lint</b>(1), <b>dub-run</b>(1)</p>
