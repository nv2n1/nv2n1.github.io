---

title: "matho-primes(1)"
name: "matho-primes"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matho-primes/"
description: "matho-primes – generate consecutive prime numbers"
---

<p>matho-primes – generate consecutive prime numbers</p>
 <h2>SYNOPSIS</h2>
<pre><code>matho-primes [start [stop] or "all"] ["twin"] ["pal" [base]]
matho-primes [-htuv] [-c count] [-m number] [-p base] [start [stop]]</code></pre><h2>DESCRIPTION</h2>
<p>This command-line utility is optionally part of the <b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1) package. It quickly computes any number of consecutive prime numbers using a windowing, memory efficient sieve of Eratosthenes algorithm, dumping them to standard output. They are displayed one prime per line in ascending order, unless the &quot;twin&quot; option is specified, which displays only twin primes, two primes per line.</p>
<p>Generates up to 18 decimal digit primes, or whatever is the number of digits of precision for a floating point <b>long double</b> in the C compiler used to compile this utility. Note that this utility might be compiled to use only double precision floating point, if long double precision is not fully supported by the C compiler or hardware, allowing at most 15 decimal digit primes in that case.</p>
<p>Ways to verify that this utility is working are to pipe the output into the Unix &quot;factor&quot; utility, or compare the output with the BSD Games &quot;primes&quot; utility, using the supplied shell script: <b>examples/testprimes.</b></p>
<p>All numbers displayed by this utility are decimal (base 10) prime numbers. A prime number is an integer that cannot be factored.</p>
<p>A range may be specified on the command line, otherwise the starting number and the number of primes to output is prompted for. The range is <b>start</b> to <b>stop</b> inclusive, and <b>stop</b> must be greater than or equal to <b>start.</b></p>
<p>If the <b>-c</b> option is specified, the number of lines of primes displayed is limited to the decimal count that follows this option.</p>
<p>If the <b>-t</b> or &quot;twin&quot; option is specified on the command line, only <b>twin primes</b> will be displayed. Twin primes are two primes that differ in value by 2. Each twin pair is displayed together on the same line separated by a space character.</p>
<p>If the <b>-p</b> or &quot;pal&quot; option is specified on the command line, only <b>palindromic primes</b> are displayed. Palindromes are symmetrical, they read exactly the same forward and backward. The palindromic number <b>base</b> may be specified, the default is base 10. The <b>base</b> can be any integer greater than 1. Primes are always displayed in decimal (base 10).</p>
<p>The version number and short help on the allowed command-line parameters and usage information are displayed when given the <b>-h</b> option.</p>
<p>With the <b>-u</b> option, all output (standard output and standard error output) is set to be unbuffered, making all output happen immediately, instead of when the output buffer is full or when the program terminates or waits for input.</p>
<p>The <b>-m</b> option changes the memory size of the prime number sieve window. It is followed by a decimal, floating point number which is a multiplier of the default window size (2 megabytes). It is possible that changing the memory size may speed up the total run time a bit; otherwise there is no reason to use this option, and its use is not recommended.</p>
<p>The <b>-v</b> option simply displays the program name and version number, and then exits successfully.</p>
 <h2>AUTHOR</h2>
<p>George Gesslein II (gesslein@mathomatic.org) at &quot;http://www.mathomatic.org&quot;.</p>
 <h2>REPORTING BUGS</h2>
<p>If you find a bug, please report it to the author or at &quot;https://launchpad.net/mathomatic&quot;.</p>
 <h2>SEE ALSO</h2>
<p><b>rmath</b>(1), <b><a href="/docs/linux/man/1-mathomatic/">mathomatic</a></b>(1), <b><a href="/docs/linux/man/1-primorial/">primorial</a></b>(1), <b><a href="/docs/linux/man/1-matho-mult/">matho-mult</a></b>(1), <b><a href="/docs/linux/man/1-matho-sum/">matho-sum</a></b>(1), <b><a href="/docs/linux/man/1-matho-pascal/">matho-pascal</a></b>(1), <b><a href="/docs/linux/man/1-matho-sumsq/">matho-sumsq</a></b>(1)</p>
