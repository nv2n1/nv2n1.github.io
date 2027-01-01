---
title: "Test::TCP::CheckPort(3)"
name: "test-tcp-checkport"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tcp-checkport/"
description: "Test::TCP::CheckPort – check if a port is open from command line"
---

<p>Test::TCP::CheckPort – check if a port is open from command line</p> <h2>SYNOPSIS</h2>
<pre><code>  $^X -MTest::TCP::CheckPort -echeck_port 8080</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper for Net::EmptyPort which checks if a given port is open, from the command line argument (@ARGV). Because it works with port numbers in the argument list, you don't need to quote it when running with the perl executable.</p> <h2>SEE ALSO</h2>
<p>Test::TCP Net::EmptyPort</p>
