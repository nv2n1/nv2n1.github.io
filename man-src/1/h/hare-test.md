---
title: "hare-test(1)"
name: "hare-test"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-test/"
description: "hare-test – compile and run tests for Hare code"
---

<p>hare-test – compile and run tests for Hare code</p> <h2>SYNOPSIS</h2>
<pre><code>hare test [-hqv]
[-a arch]
[-D ident[:type]=value]
[-j jobs]
[-L libdir]
[-l libname]
[-o path]
[-R]
[-T tagset]
[path [tests...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare test</b> compiles and runs tests for a Hare program or module. The +test tag is added to the default build tags (see <b>BUILD TAGS</b> in <b>hare-module</b>(5)). If no <i>path</i> is given, all Hare modules in the current working directory are recursively discovered, built, and their tests made eligible for the test run. Otherwise, if a <i>path</i> is given, the source file or module is built and tested.</p>
<p>If no <i>tests</i> are supplied, all eligible tests are run. Otherwise, each argument is interpreted as a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern, giving the names of the tests to run.</p> <h2>OPTIONS</h2>
<p>Refer to <b>hare-build</b>(1).</p> <h2>ENVIRONMENT</h2>
<p>Refer to <b>hare-build</b>(1).</p> <h2>SEE ALSO</h2>
<p><b>hare-build</b>(1), <b>hare-run</b>(1), <b>hare-module</b>(5)</p>
