---
title: "kcapi-rng(1)"
name: "kcapi-rng"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcapi-rng/"
description: "kcapi-rng – Kernel Crypto API Random Number Gatherer"
---

<p>kcapi-rng – Kernel Crypto API Random Number Gatherer</p> <h2>SYNOPSIS</h2>
<pre><code>kcapi-rng [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kcapi-rng</i> application provides tool to obtain random numbers from the Linux kernel crypto API via the command line. The tool is similar to reading <i>/dev/hwrand</i> with the difference that the used random number generators are fully deterministic - i.e. they are DRNGs.</p>
<p>Any potential seed data can be provided via STDIN. Some of the DRNGs require seeding as they do not seed themselves. The <i>kcapi-rng</i> tool ensures that the DRNGs are seeded by pulling the seed data from the <i>getrandom</i> system call (or <i>/dev/urandom</i> if <i>getrandom</i> is not available). The amount of seed data is defined by the DRNG itself and can be reviewed by assessing <i>/proc/crypto</i>. The seed provided via STDIN will be added to the internally-generated seed. The generated random numbers are written to STDOUT.</p>
<p>The following options are supported when invoking <i>kcapi-rng</i>:</p>
<dl> 
<dt><b>-b</b>, <b>--bytes </b><i>BYTES</i></dt> 
<dd>Generate <i>BYTES</i> number of random bytes.</dd> 
<dt><b>-n</b>, <b>--name </b><i>NAME</i></dt> 
<dd>The <i>NAME</i> argument specifies the random number generator implementation to be used. The allowed random number generators are defined by the Linux kernel. Currently registered ciphers can be reviewed at <i>/proc/crypto</i>. The content of this file, however, can change when new ciphers are registered. The <i>NAME</i> argument is given directly to the Linux kernel crypto API. The chosen cipher must be of type <i>rng</i> as marked in <i>/proc/crypto</i>. If this option is not used, the cipher <i>stdrng</i> is used as default.</dd> 
<dt><b>--hex</b></dt> 
<dd>The generated random numbers are print out in hexadecimal notation instead of as binary string.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable a verbose operation of <i>kcapi-rng</i>. Using this option multiple times increases the verbosity.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Prevent the generation of any log output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version number of the <i>kcapi-rng</i> application.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kcapi-enc</b>(1) <b>kcapi-dgst</b>(1) <b>kcapi-hasher</b>(1)</p>
