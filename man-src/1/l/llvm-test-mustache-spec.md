---
title: "llvm-test-mustache-spec(1)"
name: "llvm-test-mustache-spec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-test-mustache-spec/"
description: "llvm-test-mustache-spec – LLVM tool to test Mustache library compliance"
---

<p>llvm-test-mustache-spec – LLVM tool to test Mustache library compliance</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-test-mustache-spec [inputs…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-test-mustache-spec</b> tests the mustache spec conformance of the LLVM mustache library. The spec can be found here: &lt;https://github.com/mustache/spec&gt;</p>
<p>To test against the spec, simply download the spec and pass the test JSON files to the driver. Each spec file should have a list of tests for compliance with the spec. These are loaded as test cases, and rendered with our Mustache implementation, which is then compared against the expected output from the spec.</p>
<p>The current implementation only supports non-optional parts of the spec, so we do not expect any of the dynamic-names, inheritance, or lambda tests to pass. Additionally, Triple Mustache is not supported. Unsupported tests are marked as XFail and are removed from the XFail list as they are fixed.</p>
<p>The tool prints the number of test failures and successes in each of the test files to standard output.</p> <h2>EXAMPLE</h2> 
<pre>$ llvm-test-mustache-spec path/to/specs/\*.json
</pre>
<h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
