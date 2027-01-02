---
title: "bup-random(1)"
name: "bup-random"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-random/"
description: "bup-random – generate a stream of random output"
---

<p>bup-random – generate a stream of random output</p> <h2>SYNOPSIS</h2>
<pre><code>bup random [-S seed] [-fv] &lt;numbytes&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup random produces a stream of pseudorandom output bytes to stdout. Note: the bytes are <i>not</i> generated using a cryptographic algorithm and should never be used for security.</p>
<p>Note that the stream of random bytes will be identical every time bup random is run, unless you provide a different seed value. This is intentional: the purpose of this program is to be able to run repeatable tests on large amounts of data, so we want identical data every time.</p>
<p>bup random generates about 240 megabytes per second on a modern test system (Intel Core2), which is faster than you could achieve by reading data from most disks. Thus, it can be helpful when running microbenchmarks.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;numbytes&gt;</dt> 
<dd>the number of bytes of data to generate. Can be used with the suffices k, M, or G to indicate kilobytes, megabytes, or gigabytes, respectively.</dd> 
<dt>-S, --seed=<i>seed</i></dt> 
<dd>use the given value to seed the pseudorandom number generator. The generated output stream will be identical for every stream seeded with the same value. The default seed is 1. A seed value of 0 is equivalent to 1.</dd> 
<dt>-f, --force</dt> 
<dd>generate output even if stdout is a tty. (Generating random data to a tty is generally considered ill-advised, but you can do if you really want.)</dd> 
<dt>-v, --verbose</dt> 
<dd>print a progress message showing the number of bytes that has been output so far.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup random 1k | sha1sum
2108c55d0a2687c8dacf9192677c58437a55db71  -
$ bup random -S1 1k | sha1sum
2108c55d0a2687c8dacf9192677c58437a55db71  -
$ bup random -S2 1k | sha1sum
f71acb90e135d98dad7efc136e8d2cc30573e71a  -
$ time bup random 1G &gt;/dev/null
Random: 1024 Mbytes, done.
real   0m4.261s
user   0m4.048s
sys    0m0.172s
$ bup random 1G | bup split -t --bench
Random: 1024 Mbytes, done.
bup: 1048576.00kbytes in 18.59 secs = 56417.78 kbytes/sec
1092599b9c7b2909652ef1e6edac0796bfbfc573
    </pre> </dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
