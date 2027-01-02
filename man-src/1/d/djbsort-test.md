---
title: "djbsort-test(1)"
name: "djbsort-test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djbsort-test/"
description: "djbsort-test runs some tests of the correctness of the djbsort library."
---

<h3>NAME</h3>
<p>djbsort-test - run some djbsort correctness tests</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>djbsort-test
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>djbsort-test runs some tests of the correctness of the djbsort library.</p>
<p>The djbsort-test output format is subject to change. As examples of the current format, the lines</p>
<dl> 
 
<dd> <pre>sort_int32 offset 1
sort_int32 selected implementation avx2 compiler clang -Wall -fPIC -fwrapv -Qunused-arguments -O2 -mmmx -msse -msse2 -msse3 -mssse3 -msse4.1 -msse4.2 -mavx -mbmi -mbmi2 -mpopcnt -mavx2 -mtune=haswell; Ubuntu clang version 18.1.3 (1ubuntu1); Target: x86_64-pc-linux-gnu; Thread model: posix; InstalledDir: /usr/bin
    </pre> </dd>
</dl>
<p>mean that djbsort-test is testing the automatically selected avx2 implementation of djbsort_int32 with an array offset by 1 word from being aligned, and a final line saying</p>
<dl> 
 
<dd> <pre>all tests succeeded
    </pre> </dd>
</dl>
<p>means that all tests passed.</p> <h3>SEE ALSO</h3>
<p><b>djbsort-fulltest</b>(1), <b>djbsort</b>(3)</p>
