---
title: "go-testfunc(7)"
name: "go-testfunc"
section: "7"
letter: "g"
url: "/docs/linux/man/7-go-testfunc/"
description: "testfunc – testing functions"
---

<p>testfunc – testing functions</p> <h2>DESCRIPTION</h2>
<p>The `go test' command expects to find test, benchmark, and example functions in the “*_test.go” files corresponding to the package under test.</p>
<p>A test function is one named TestXxx (where Xxx does not start with a lower case letter) and should have the signature,</p> <p>func TestXxx(t *testing.T) { ... }</p> <p>A benchmark function is one named BenchmarkXxx and should have the signature,</p> <p>func BenchmarkXxx(b *testing.B) { ... }</p> <p>A fuzz test is one named FuzzXxx and should have the signature,</p> <p>func FuzzXxx(f *testing.F) { ... }</p> <p>An example function is similar to a test function but, instead of using *testing.T to report success or failure, prints output to os.Stdout. If the last comment in the function starts with “Output:” then the output is compared exactly against the comment (see examples below). If the last comment begins with “Unordered output:” then the output is compared to the comment, however the order of the lines is ignored. An example with no such comment is compiled but not executed. An example with no text after “Output:” is compiled, executed, and expected to produce no output.</p>
<p>Godoc displays the body of ExampleXxx to demonstrate the use of the function, constant, or variable Xxx. An example of a method M with receiver type T or *T is named ExampleT_M. There may be multiple examples for a given function, constant, or variable, distinguished by a trailing _xxx, where xxx is a suffix not beginning with an upper case letter.</p>
<p>Here is an example of an example:</p>
<dl> 
 
<dd> <pre>func ExamplePrintln() {
        Println(&quot;The output of\nthis example.&quot;)
        // Output: The output of
        // this example.
}
    </pre> </dd>
</dl>
<p>Here is another example where the ordering of the output is ignored:</p>
<dl> 
 
<dd> <pre>func ExamplePerm() {
        for _, value := range Perm(4) {
                fmt.Println(value)
        }
        // Unordered output: 4
        // 2
        // 1
        // 3
        // 0
}
    </pre> </dd>
</dl>
<p>The entire test file is presented as the example when it contains a single example function, at least one other function, type, variable, or constant declaration, and no tests, benchmarks, or fuzz tests.</p>
<p>See the documentation of the testing package for more information.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
