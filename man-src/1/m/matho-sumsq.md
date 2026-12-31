---

title: "matho-sumsq(1)"
name: "matho-sumsq"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matho-sumsq/"
description: "matho-sumsq – Find the minimum sum of the squares for integers"
---

<p>matho-sumsq – Find the minimum sum of the squares for integers</p>
 <h2>SYNOPSIS</h2>
<pre><code>matho-sumsq [numbers]</code></pre><h2>DESCRIPTION</h2>
<p>This command-line utility is optionally part of the <b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1) package. It finds the minimum number of positive integers that when squared and added together, equal the given number. There is a proof that no more than 4 squares summed together are required to represent any positive integer.</p>
<p>The command-line may contain positive integers to find the minimum squares of, they must be less than 2147483648 (2^31) on 32-bit systems or less than 9223372036854775808 (2^63) on 64-bit systems. If &quot;+&quot; is appended to the given number, the program counts up from the given number. If the minimum number of squares is 2, this program displays all possible combinations with 2 squares for the given number, otherwise it just displays the first combination it finds.</p>
<p>If no command-line arguments are given, the programs reads the numbers from standard input.</p>
 <h2>AUTHOR</h2>
<p>George Gesslein II (gesslein@mathomatic.org) at &quot;http://www.mathomatic.org&quot;.</p>
 <h2>REPORTING BUGS</h2>
<p>If you find a bug, please report it to the author or at &quot;https://launchpad.net/mathomatic&quot;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1), <b><a href="/docs/linux/man/1-matho-pascal/">matho-pascal</a></b>(1), <b><a href="/docs/linux/man/1-matho-primes/">matho-primes</a></b>(1)</p>
