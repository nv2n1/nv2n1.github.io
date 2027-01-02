---
title: "mceliece-test(1)"
name: "mceliece-test"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mceliece-test/"
description: "mceliece-test runs some tests of the correctness of the libmceliece implementation of the Classic McEliece cryptosystem."
---

<h3>NAME</h3>
<p>mceliece-test - run some libmceliece correctness tests</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>mceliece-test
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>mceliece-test runs some tests of the correctness of the libmceliece implementation of the Classic McEliece cryptosystem.</p>
<p>The mceliece-test output format is subject to change. As examples of the current format, the lines</p>
<dl> 
 
<dd> <pre>kem_6960119 offset 1
kem_6960119 selected implementation avx compiler clang -Wall -fPIC -fwrapv -Qunused-arguments -O2 -mmmx -msse -msse2 -msse3 -mssse3 -msse4.1 -msse4.2 -mavx -mbmi -mbmi2 -mpopcnt -mavx2 -mtune=haswell; Ubuntu clang version 14.0.0-1ubuntu1; Target: x86_64-pc-linux-gnu; Thread model: posix; InstalledDir: /usr/bin
    </pre> </dd>
</dl>
<p>mean that mceliece-test is testing the automatically selected avx implementation of the 6960119 parameter set with various arrays offset by 1 byte from being aligned, and a final line saying</p>
<dl> 
 
<dd> <pre>all tests succeeded
    </pre> </dd>
</dl>
<p>means that all tests passed.</p> <h3>SEE ALSO</h3>
<p><b>mceliece-fulltest</b>(1), <b>mceliece</b>(1), <b>mceliece</b>(3)</p>
