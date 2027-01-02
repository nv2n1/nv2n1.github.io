---
title: "primes(6)"
name: "primes"
section: "6"
letter: "p"
url: "/docs/linux/man/6-primes/"
description: "primes – generate primes"
---

<p><code>primes</code> – generate primes</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>primes</code></td> <td>[<code>-dh</code>] [<var>start</var> [<var>stop</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>primes</code> utility prints primes in ascending order, one per line, starting at or above <var>start</var> and continuing until, but not including <var>stop</var>. The <var>start</var> value must be at least 0 and not greater than <var>stop</var>. The <var>stop</var> value must not be greater than 3825123056546413050. The default value of <var>stop</var> is 3825123056546413050.</p>
<p>When the <code>primes</code> utility is invoked with no arguments, <var>start</var> is read from standard input and <var>stop</var> is taken to be 3825123056546413050. The <var>start</var> value may be preceded by a single ‘+’. The <var>start</var> value is terminated by a non-digit character (such as a newline). The input line must not be longer than 255 characters.</p>
<p>When given the <code>-d</code> argument, <code>primes</code> prints the difference between the current and the previous prime.</p>
<p>When given the <code>-h</code> argument, <code>primes</code> prints the prime numbers in hexadecimal.</p> <h2>DIAGNOSTICS</h2>
<p>Out of range or invalid input results in an appropriate error message to standard error.</p> <h2>AUTHORS</h2>
<p>Originally by Landon Curt Noll, extended to some 64-bit primes by Colin Percival.</p> <h2>BUGS</h2>
<p>This <code>primes</code> program won't get you a world record.</p>
