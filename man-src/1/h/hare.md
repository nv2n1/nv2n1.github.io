---
title: "hare(1)"
name: "hare"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare/"
description: "hare – compile, run, test, and inspect Hare programs and modules"
---

<p>hare – compile, run, test, and inspect Hare programs and modules</p> <h2>SYNOPSIS</h2>
<p>hare -h</p><p>hare version [-hv]</p><p>hare command [arguments...]</p><h2>DESCRIPTION</h2>
<p><b>hare -h</b> prints help text.</p>
<p><b>hare version</b> prints version information for the <b>hare</b> program. If <b>-v</b> is supplied, it also prints information about the build parameters. If <b>-vv</b> is specified, detailed information about the version and build parameters is printed as shell environment variables in a format which is consistent between versions and suitable for machine reading.</p>
<p><b>hare-build</b>(1) compiles a Hare program or module.</p>
<p><b>hare-cache</b>(1) manages the build cache.</p>
<p><b>hare-deps</b>(1) displays the dependency tree of a Hare program or module.</p>
<p><b>hare-run</b>(1) compiles and runs a Hare program or module.</p>
<p><b>hare-test</b>(1) compiles and runs tests for Hare code.</p>
<p><b>hare-tool</b>(1) runs a third-party Hare tool.</p> <h2>BUGS</h2>
<p>The quality of error messages is poor.</p> <h2>SEE ALSO</h2>
<p><b>hare-module</b>(5), <b>haredoc</b>(1)</p>
<p>See <i>https://harelang.org/community/</i> for information on where to ask questions, send patches, submit bug reports, and chat with others in the community.</p>
<p>Documentation for the language itself can be found at <i>https://harelang.org/documentation/</i>.</p>
<p>The language specification is available at <i>https://harelang.org/specification/</i>.</p>
