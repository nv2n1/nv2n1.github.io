---
title: "ntruprime-test(1)"
name: "ntruprime-test"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntruprime-test/"
description: "ntruprime-test runs some tests of the correctness of the libntruprime implementation of the Streamlined NTRU Prime cryptosystem."
---

<h3>NAME</h3>
<p>ntruprime-test - run some libntruprime correctness tests</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>ntruprime-test
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>ntruprime-test runs some tests of the correctness of the libntruprime implementation of the Streamlined NTRU Prime cryptosystem.</p>
<p>The ntruprime-test output format is subject to change. As examples of the current format, the lines</p>
<dl> 
 
<dd> <pre>kem_sntrup761 offset 1
kem_sntrup761 selected implementation factored compiler clang -Wall -fPIC -fwrapv -Qunused-arguments -O2; Ubuntu clang version 14.0.0-1ubuntu1.1; Target: x86_64-pc-linux-gnu; Thread model: posix; InstalledDir: /usr/bin
    </pre> </dd>
</dl>
<p>mean that ntruprime-test is testing the automatically selected factored implementation of the sntrup761 parameter set with various arrays offset by 1 byte from being aligned, and a final line saying</p>
<dl> 
 
<dd> <pre>all tests succeeded
    </pre> </dd>
</dl>
<p>means that all tests passed.</p> <h3>SEE ALSO</h3>
<p><b>ntruprime-fulltest</b>(1), <b>sntrup</b>(1), <b>sntrup</b>(3)</p>
