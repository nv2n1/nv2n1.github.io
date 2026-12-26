---
title: "go-testflag(7)"
name: "go-testflag"
section: "7"
letter: "g"
url: "/docs/linux/man/7-go-testflag/"
description: "testflag – testing flags"
---

<p>testflag – testing flags</p> <h2>DESCRIPTION</h2>
<p>The `go test' command takes both flags that apply to `go test' itself and flags that apply to the resulting test binary.</p>
<p>Several of the flags control profiling and write an execution profile suitable for “go tool pprof”; run “go tool pprof <b>-h</b>” for more information. The <b>-sample_index</b>=<i>alloc_space</i>, <b>-sample_index</b>=<i>alloc_objects</i>, and <b>-show_bytes</b> options of pprof control how the information is presented.</p>
<p>The following flags are recognized by the `go test' command and control the execution of any test:</p>
<p><b>-artifacts</b></p> <p>Save test artifacts in the directory specified by <b>-outputdir</b>. See `go doc testing.T.ArtifactDir'.</p> <p><b>-bench</b> <i>regexp</i></p> <p>Run only those benchmarks matching a regular expression.</p>
<p>By default, no benchmarks are run.</p>
<p>To run all benchmarks, use `-bench .' or `-bench=.'. The regular expression is split by unbracketed slash (/) characters into a sequence of regular expressions, and each part of a benchmark’s identifier must match the corresponding element in the sequence, if any. Possible parents of matches are run with b.N=1 to identify sub-benchmarks. For example, given <b>-bench</b>=<i>X</i>/Y, top-level benchmarks matching X are run with b.N=1 to find any sub-benchmarks matching Y, which are then run in full.</p> <p><b>-benchtime</b> <i>t</i></p> <p>Run enough iterations of each benchmark to take t, specified as a time.Duration (for example, <b>-benchtime</b> 1h30s).</p>
<p>The default is 1 second (1s).</p>
<p>The special syntax Nx means to run the benchmark N times (for example, <b>-benchtime</b> 100x).</p> <p><b>-count</b> <i>n</i></p> <p>Run each test, benchmark, and fuzz seed n times (default 1). If <b>-cpu</b> is set, run <i>n</i> times for each GOMAXPROCS value. Examples are always run once. <b>-count</b> does not apply to fuzz tests matched by <b>-fuzz</b>.</p> <p><b>-cover</b></p> <p>Enable coverage analysis.</p>
<p>Note that because coverage works by annotating the source code before compilation, compilation and test failures with coverage enabled may report line numbers that don’t correspond to the original sources.</p> <p><b>-covermode</b> <i>set,count,atomic</i></p> <p>Set the mode for coverage analysis for the package[s] being tested. The default is “set” unless <b>-race</b> is enabled, in which case it is “atomic”.</p>
<p>The values:</p>
<p>set: bool: does this statement run?</p>
<p>count: int: how many times does this statement run?</p>
<p>atomic: int: count, but correct in multithreaded tests; significantly more expensive.</p>
<p>Sets <b>-cover</b>.</p> <p><b>-coverpkg</b> <i>pattern1,pattern2,pattern3</i></p> <p>Apply coverage analysis in each test to packages whose import paths match the patterns. The default is for each test to analyze only the package being tested. See `go help packages' for a description of package patterns. Sets <b>-cover</b>.</p> <p><b>-cpu</b> <i>1,2,4</i></p> <p>Specify a list of GOMAXPROCS values for which the tests, benchmarks or fuzz tests should be executed. The default is the current value of GOMAXPROCS. <b>-cpu</b> does not apply to fuzz tests matched by <b>-fuzz</b>.</p> <p><b>-failfast</b></p> <p>Do not start new tests after the first test failure.</p> <p><b>-fullpath</b></p> <p>Show full file names in the error messages.</p> <p><b>-fuzz</b> <i>regexp</i></p> <p>Run the fuzz test matching the regular expression. When specified, the command line argument must match exactly one package within the main module, and regexp must match exactly one fuzz test within that package. Fuzzing will occur after tests, benchmarks, seed corpora of other fuzz tests, and examples have completed. See the Fuzzing section of the testing package documentation for details.</p> <p><b>-fuzztime</b> <i>t</i></p> <p>Run enough iterations of the fuzz target during fuzzing to take t, specified as a time.Duration (for example, <b>-fuzztime</b> 1h30s).</p>
<p>The default is to run forever.</p>
<p>The special syntax Nx means to run the fuzz target N times (for example, <b>-fuzztime</b> 1000x).</p> <p><b>-fuzzminimizetime</b> <i>t</i></p> <p>Run enough iterations of the fuzz target during each minimization attempt to take t, as specified as a time.Duration (for example, <b>-fuzzminimizetime</b> 30s).</p>
<p>The default is 60s.</p>
<p>The special syntax Nx means to run the fuzz target N times (for example, <b>-fuzzminimizetime</b> 100x).</p> <p><b>-json</b></p> <p>Log verbose output and test results in JSON. This presents the same information as the <b>-v</b> flag in a machine-readable format.</p> <p><b>-list</b> <i>regexp</i></p> <p>List tests, benchmarks, fuzz tests, or examples matching the regular expression. No tests, benchmarks, fuzz tests, or examples will be run. This will only list top-level tests. No subtest or subbenchmarks will be shown.</p> <p><b>-outputdir</b> <i>directory</i></p> <p>Place output files from profiling and test artifacts in the specified directory, by default the directory in which “go test” is running.</p> <p><b>-parallel</b> <i>n</i></p> <p>Allow parallel execution of test functions that call t.Parallel, and fuzz targets that call t.Parallel when running the seed corpus. The value of this flag is the maximum number of tests to run simultaneously.</p>
<p>While fuzzing, the value of this flag is the maximum number of subprocesses that may call the fuzz function simultaneously, regardless of whether T.Parallel is called.</p>
<p>By default, <b>-parallel</b> is set to the value of GOMAXPROCS. Setting <b>-parallel</b> to values higher than GOMAXPROCS may cause degraded performance due to CPU contention, especially when fuzzing. Note that <b>-parallel</b> only applies within a single test binary. The `go test' command may run tests for different packages in parallel as well, according to the setting of the <b>-p</b> flag (see `go help build').</p> <p><b>-run</b> <i>regexp</i></p> <p>Run only those tests, examples, and fuzz tests matching the regular expression. For tests, the regular expression is split by unbracketed slash (/) characters into a sequence of regular expressions, and each part of a test’s identifier must match the corresponding element in the sequence, if any. Note that possible parents of matches are run too, so that <b>-run</b>=<i>X</i>/Y matches and runs and reports the result of all tests matching X, even those without sub-tests matching Y, because it must run them to look for those sub-tests. See also <b>-skip</b>.</p> <p><b>-short</b></p> <p>Tell long-running tests to shorten their run time.</p>
<p>It is off by default but set during all.bash so that installing the Go tree can run a sanity check but not spend time running exhaustive tests.</p> <p><b>-shuffle</b> <i>off,on,N</i></p> <p>Randomize the execution order of tests and benchmarks.</p>
<p>It is off by default. If <b>-shuffle</b> is set to on, then it will seed the randomizer using the system clock. If <b>-shuffle</b> is set to an integer N, then N will be used as the seed value. In both cases, the seed will be reported for reproducibility.</p> <p><b>-skip</b> <i>regexp</i></p> <p>Run only those tests, examples, fuzz tests, and benchmarks that do not match the regular expression. Like for <b>-run</b> and <b>-bench</b>, for tests and benchmarks, the regular expression is split by unbracketed slash (/) characters into a sequence of regular expressions, and each part of a test’s identifier must match the corresponding element in the sequence, if any.</p> <p><b>-timeout</b> <i>d</i></p> <p>If a test binary runs longer than duration d, panic.</p>
<p>If d is 0, the timeout is disabled.</p>
<p>The default is 10 minutes (10m).</p> <p><b>-v</b></p> <p>Verbose output: log all tests as they are run. Also print all text from Log and Logf calls even if the test succeeds.</p> <p><b>-vet</b> <i>list</i></p> <p>Configure the invocation of “go vet” during “go test” to use the comma-separated list of vet checks. If list is empty, “go test” runs “go vet” with a curated list of checks believed to be always worth addressing. If list is “off”, “go test” does not run “go vet” at all.</p> <p>The following flags are also recognized by `go test' and can be used to profile the tests during execution:</p>
<p><b>-benchmem</b></p> <p>Print memory allocation statistics for benchmarks.</p>
<p>Allocations made in C or using C.malloc are not counted.</p> <p><b>-blockprofile</b> <i>block.out</i></p> <p>Write a goroutine blocking profile to the specified file when all tests are complete.</p>
<p>Writes test binary as <b>-c</b> would.</p> <p><b>-blockprofilerate</b> <i>n</i></p> <p>Control the detail provided in goroutine blocking profiles by calling runtime.SetBlockProfileRate with n.</p>
<p>See `go doc runtime.SetBlockProfileRate'.</p>
<p>The profiler aims to sample, on average, one blocking event every n nanoseconds the program spends blocked. By default, if <b>-test</b>.blockprofile is set without this flag, all blocking events are recorded, equivalent to <b>-test</b>.blockprofilerate=1.</p> <p><b>-coverprofile</b> <i>cover.out</i></p> <p>Write a coverage profile to the file after all tests have passed.</p>
<p>Sets <b>-cover</b>.</p> <p><b>-cpuprofile</b> <i>cpu.out</i></p> <p>Write a CPU profile to the specified file before exiting.</p>
<p>Writes test binary as <b>-c</b> would.</p> <p><b>-memprofile</b> <i>mem.out</i></p> <p>Write an allocation profile to the file after all tests have passed.</p>
<p>Writes test binary as <b>-c</b> would.</p> <p><b>-memprofilerate</b> <i>n</i></p> <p>Enable more precise (and expensive) memory allocation profiles by setting runtime.MemProfileRate. See `go doc runtime.MemProfileRate'. To profile all memory allocations, use <b>-test</b>.memprofilerate=1.</p> <p><b>-mutexprofile</b> <i>mutex.out</i></p> <p>Write a mutex contention profile to the specified file when all tests are complete.</p>
<p>Writes test binary as <b>-c</b> would.</p> <p><b>-mutexprofilefraction</b> <i>n</i></p> <p>Sample 1 in n stack traces of goroutines holding a contended mutex.</p> <p><b>-trace</b> <i>trace.out</i></p> <p>Write an execution trace to the specified file before exiting.</p> <p>Each of these flags is also recognized with an optional `test.' prefix, as in <b>-test</b>.v. When invoking the generated test binary (the result of `go test <b>-c</b>') directly, however, the prefix is mandatory.</p>
<p>The `go test' command rewrites or removes recognized flags, as appropriate, both before and after the optional package list, before invoking the test binary.</p>
<p>For instance, the command</p>
<dl> 
 
<dd> <pre>go-test -v -myflag testdata -cpuprofile=prof.out -x
    </pre> </dd>
</dl>
<p>will compile the test binary and then run it as</p>
<dl> 
 
<dd> <pre>pkg.test -test.v -myflag testdata
-test.cpuprofile=prof.out
    </pre> </dd>
</dl>
<p>(The <b>-x</b> flag is removed because it applies only to the go command’s execution, not to the test itself.)</p>
<p>The test flags that generate profiles (other than for coverage) also leave the test binary in pkg.test for use when analyzing the profiles.</p>
<p>When `go test' runs a test binary, it does so from within the corresponding package’s source code directory. Depending on the test, it may be necessary to do the same when invoking a generated test binary directly. Because that directory may be located within the module cache, which may be read-only and is verified by checksums, the test must not write to it or any other directory within the module unless explicitly requested by the user (such as with the <b>-fuzz</b> flag, which writes failures to testdata/fuzz).</p>
<p>The command-line package list, if present, must appear before any flag not known to the go test command. Continuing the example above, the package list would have to appear before <b>-myflag</b>, but could appear on either side of <b>-v</b>.</p>
<p>When `go test' runs in package list mode, `go test' caches successful package test results to avoid unnecessary repeated running of tests. To disable test caching, use any test flag or argument other than the cacheable flags. The idiomatic way to disable test caching explicitly is to use <b>-count</b>=<i>1</i>.</p>
<p>To keep an argument for a test binary from being interpreted as a known flag or a package name, use <b>-args</b> (see `go help test') which passes the remainder of the command line through to the test binary uninterpreted and unaltered.</p>
<p>For instance, the command</p>
<dl> 
 
<dd> <pre>go test -v -args -x -v
    </pre> </dd>
</dl>
<p>will compile the test binary and then run it as</p>
<dl> 
 
<dd> <pre>pkg.test -test.v -x -v
    </pre> </dd>
</dl>
<p>Similarly,</p>
<dl> 
 
<dd> <pre>go test -args math
    </pre> </dd>
</dl>
<p>will compile the test binary and then run it as</p>
<dl> 
 
<dd> <pre>pkg.test math
    </pre> </dd>
</dl>
<p>In the first example, the <b>-x</b> and the second <b>-v</b> are passed through to the test binary unchanged and with no effect on the go command itself. In the second example, the argument math is passed through to the test binary, instead of being interpreted as the package list.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
