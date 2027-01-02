---
title: "djbsort-fulltest(1)"
name: "djbsort-fulltest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djbsort-fulltest/"
description: "djbsort-fulltest runs the full suite of conventional tests of the correctness of the djbsort library."
---

<h3>NAME</h3>
<p>djbsort-fulltest - run the full djbsort test suite</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>djbsort-fulltest
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>djbsort-fulltest runs the full suite of conventional tests of the correctness of the djbsort library. The library package also includes symbolic-execution tests, but those are not included in djbsort-fulltest.</p>
<p>The djbsort-fulltest output format is subject to change. A successful test prints a final line saying</p>
<dl> 
 
<dd> <pre>full tests succeeded
    </pre> </dd>
</dl>
<p>and exits 0. An unsuccessful test exits nonzero without printing that line.</p> <h3>SEE ALSO</h3>
<p><b>djbsort-test</b>(1), <b>djbsort</b>(3)</p>
