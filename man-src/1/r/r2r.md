---
title: "r2r(1)"
name: "r2r"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r2r/"
description: "r2r – radare2 regression testsuite"
---

<p><code>r2r</code> – radare2 regression testsuite</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>r2r</code></td> <td>[<code>-1qvVnLiHh</code>] [<code>-C</code> <var>dir</var>] [<code>-F</code> <var>dir</var>] [<code>-f</code> <var>file</var>] [<code>-o</code> <var>file</var>] [<code>-s</code> <var>test</var>] [<code>-S</code> <var>percent</var>] [<code>-t</code> <var>seconds</var>] [<code>-j</code> <var>threads</var>] [<code>-u</code>] [<code>-g</code>] [<var>test file/dir</var> | <var>@test-type</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>r2r is a command-line regression testing framework for Radare2 and its third-party plugins.</p>
<p>It automates the discovery and execution of diverse test suites—including unit tests, JSON validations, fuzz tests, and architecture-specific checks—to ensure that code changes do not introduce regressions.</p>
<p>r2r supports parallel test execution, interactive failure handling, custom timeouts, and filtering of tests by type or name. It integrates seamlessly into continuous integration workflows or can be used locally, and requires only that Radare2 be installed and available in the system PATH.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-1</code></dt> 
<dd>Run tests in a single thread (same as -j 1)</dd> 
<dt><code>-C</code> <var>dir</var></dt> 
<dd>Chdir before running r2r (default follows executable symlink + test/new)</dd> 
<dt><code>-F</code> <var>dir</var></dt> 
<dd>Run fuzz tests (open and default analysis) on all files in the given dir</dd> 
<dt><code>-L</code></dt> 
<dd>Log mode (better printing for CI, logfiles, etc.)</dd> 
<dt><code>-V</code></dt> 
<dd>Verbose</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>File to use for json tests (default is bins/elf/crackme0x00b)</dd> 
<dt><code>-g</code></dt> 
<dd>Run the tests specified via '// R2R' comments in modified source files</dd> 
<dt><code>-h</code></dt> 
<dd>Print help message</dd> 
<dt><code>-H</code></dt> 
<dd>Display environment variables</dd> 
<dt><code>-i</code></dt> 
<dd>Interactive mode</dd> 
<dt><code>-j</code> <var>threads</var></dt> 
<dd>How many threads to use for running tests concurrently (default is 8)</dd> 
<dt><code>-n</code></dt> 
<dd>Do nothing (don't run any test, just load/parse them)</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Output test run information in JSON format to file</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet (only show errors; suppress non-error output)</dd> 
<dt><code>-s</code> <var>test</var></dt> 
<dd>Set R2R_SKIP_(TEST)=1 to skip running that test type</dd> 
<dt><code>-S</code> <var>percent</var></dt> 
<dd>Set R2R_SHALLOW=N to skip a random percentage (0-100) of tests</dd> 
<dt><code>-t</code> <var>seconds</var></dt> 
<dd>Timeout per test (default is 3600 seconds)</dd> 
<dt><code>-u</code></dt> 
<dd>Do not git pull/clone test/bins (See R2R_OFFLINE)</dd> 
<dt><code>-v</code></dt> 
<dd>Show version</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>R2R_SKIP_ARCHOS</code></dt> 
<dd>Do not run the arch-os-specific tests</dd> 
<dt><code>R2R_SKIP_JSON</code></dt> 
<dd>Do not run the JSON tests</dd> 
<dt><code>R2R_SKIP_FUZZ</code></dt> 
<dd>Do not run the fuzz tests</dd> 
<dt><code>R2R_SKIP_UNIT</code></dt> 
<dd>Do not run the unit tests</dd> 
<dt><code>R2R_SKIP_CMD</code></dt> 
<dd>Do not run the cmd tests</dd> 
<dt><code>R2R_SKIP_ASM</code></dt> 
<dd>Do not run the rasm2 tests</dd> 
<dt><code>R2R_JOBS</code></dt> 
<dd>Maximum parallel jobs (default: 8)</dd> 
<dt><code>R2R_TIMEOUT</code></dt> 
<dd>Timeout in seconds (default: 3600 seconds)</dd> 
<dt><code>R2R_OFFLINE</code></dt> 
<dd>Same as passing -u flag</dd> 
<dt><code>R2R_SHALLOW</code></dt> 
<dd>Skip 0-100% random tests</dd>
</dl> <h2>USAGE</h2>
<p>Use the -n flag to not run any test. Just load them.</p>
<p> <br/> $ r2r -n <br/> [r2r] Loading tests...</p>
<p>Run the tests contained in a directory interactively, if any of those tests fail to run, prompt the user to autofix, edit the commands, etc.</p>
<p> <br/> $ r2r -i test/db/cmd/cmd_pdf</p>
<p>Run specific test types using @ notation:</p>
<p> <br/> $ r2r @asm # Run assembly tests <br/> $ r2r @json # Run JSON tests <br/> $ r2r @unit # Run unit tests <br/> $ r2r @fuzz # Run fuzz tests <br/> $ r2r @arch # Run architecture-specific tests <br/> $ r2r @cmd # Run command tests</p> <h2>CREATING TESTS</h2>
<p>r2r loads tests from files under test/db and infers the test type from the path:</p>
<dl> 
<dt>test/db/asm/*</dt> 
<dd>Parsed as ASM tests.</dd> 
<dt>test/db/json/*</dt> 
<dd>Parsed as JSON tests.</dd> 
<dt>test/db/leak/*</dt> 
<dd>Parsed as leak tests (command syntax, executed with Valgrind checks).</dd> 
<dt>Other files</dt> 
<dd>Parsed as command tests.</dd>
</dl>
<p>Command-style test files are “KEY=VALUE” records are terminated by “RUN” Every record is validated at load time.</p> <pre>NAME=example
FILE=bins/elf/crackme
ARGS=-a x86 -b 64
CMDS=&lt;&lt;EOF
pd 1
EOF
EXPECT=&lt;&lt;EOF
EOF
RUN</pre> <p>“NORUN” marks a pending record as incomplete, so it is ignored by the parser. Records are loaded only when terminated by “RUN” and otherwise treated as disabled.</p> <h2>TEST RULES</h2>
<p>Accepted command/leak test keys are handled by <code>R2R_CMD_TEST_FOREACH_RECORD</code> in binr/r2r/r2r.h with the following accepted keys:</p>
<dl> 
<dt><code>NAME</code></dt> 
<dd>Optional identifier used for reporting.</dd> 
<dt><code>FILE</code></dt> 
<dd>Optional file input for the r2 command. You can list multiple files on separate lines. If omitted, stdin “-” is used.</dd> 
<dt><code>ARGS</code></dt> 
<dd>Extra arguments passed directly to r2 before “-Qc” and the command block.</dd> 
<dt><code>REQUIRE</code></dt> 
<dd>Whitespace-, comma- or semicolon-separated requirement tokens. All listed requirements must be available; otherwise the test is skipped. Accepted values are: <dl> 
<dt><code>gas</code></dt> 
<dd>GNU assembler (as) is available in <code>PATH</code>.</dd> 
<dt><code>unix</code></dt> 
<dd>The host is Unix-like.</dd> 
<dt><code>windows</code></dt> 
<dd>The host is Windows.</dd> 
<dt><code>linux</code></dt> 
<dd>The host is Linux.</dd> 
<dt><code>arm</code></dt> 
<dd>The host CPU is ARM.</dd> 
<dt><code>x86</code></dt> 
<dd>The host CPU is x86.</dd> 
<dt><code>little</code></dt> 
<dd>The host is little-endian.</dd> 
<dt><code>gpl</code></dt> 
<dd>radare2 was built with GPL plugins enabled.</dd> 
<dt><code>zydis</code></dt> 
<dd>radare2 was built with Zydis support.</dd> 
<dt><code>arm.v35</code></dt> 
<dd>radare2 was built with ARM v35 support.</dd> 
<dt><code>hexagon</code></dt> 
<dd>The selected <code>rasm2</code> binary lists the <code>hexagon</code> architecture.</dd> 
<dt><code>network</code></dt> 
<dd>Network-dependent tests are enabled by <code>R2R_NETWORK=1</code>.</dd> 
<dt><code>x86.udis</code></dt> 
<dd>The selected <code>rasm2</code> binary lists the <code>x86.udis</code> architecture.</dd> </dl> </dd> 
<dt><code>REPEAT</code></dt> 
<dd>Numeric repeat count. The test command is executed that many times; only the last output is checked.</dd> 
<dt><code>TIMEOUT</code></dt> 
<dd>Numeric timeout override for this test in seconds.</dd> 
<dt><code>SOURCE</code></dt> 
<dd>Parsed and accepted for compatibility; no additional runtime behavior is wired in.</dd> 
<dt><code>CMDS</code></dt> 
<dd>Required command block, passed as “-Qc &lt;CMDS&gt;” Multiline command blocks must use “&lt;&lt;EOF” with the closing token at the beginning of the line. Single-line quoted values are not accepted.</dd> 
<dt><code>EXPECT</code></dt> 
<dd>Exact expected stdout match.</dd> 
<dt><code>EXPECT_ERR</code></dt> 
<dd>Exact expected stderr match.</dd> 
<dt><code>REGEXP_OUT</code></dt> 
<dd>Extended-regex match against stdout.</dd> 
<dt><code>REGEXP_ERR</code></dt> 
<dd>Extended-regex match against stderr.</dd> 
<dt><code>ENV</code></dt> 
<dd>Semicolon-separated “KEY=VALUE” environment overrides. Tokens missing “=” are ignored.</dd> 
<dt><code>BROKEN</code></dt> 
<dd>Boolean (`0`/`1`) marking the test as expected-failing. Failed broken tests are counted as broken instead of failed.</dd> 
<dt><code>SKIPONASAN</code></dt> 
<dd>Boolean (`0`/`1`) to skip this test when built with ASAN.</dd>
</dl><p>Boolean fields accept only “1” or “0” as values.</p><p>A command/leak test is only accepted when:</p>
<ol> <li><code>CMDS</code> is present.</li> <li>Either exact-output or regex-output assertions are present: <code>EXPECT</code> or <code>EXPECT_ERR</code> or <code>REGEXP_OUT</code> or <code>REGEXP_ERR</code></li>
</ol><p>Unknown keys cause parser failure.</p><p>JSON tests load one command per non-empty, non-comment line from files under test/db/json/*. Empty lines and “#” lines are ignored. If a line contains the word “BROKEN,” the test is marked broken.</p>
<p>ASM tests are parsed line-by-line as</p> <pre>&lt;modes&gt; &quot;&lt;disassembly text&gt;&quot; &lt;hexbytes&gt;[ &lt;offset&gt;]</pre><p>“a” enables assemble mode, “d” disassemble mode, “E” enables big-endian and “B” marks the case broken. The filename selects architecture and optional CPU/bits via “arch[_cpu]_bits”.</p><h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;.</p>
