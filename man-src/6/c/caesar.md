---
title: "caesar(6)"
name: "caesar"
section: "6"
letter: "c"
url: "/docs/linux/man/6-caesar/"
description: "caesar, rot13 – decrypt caesar ciphers"
---

<p><code>caesar</code>, <code>rot13</code> – decrypt caesar ciphers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>caesar</code></td> <td>[<var>rotation</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>caesar</code> utility attempts to decrypt caesar ciphers using English letter frequency statistics. <code>caesar</code> reads from the standard input and writes to the standard output.</p>
<p>The optional numerical argument <var>rotation</var> may be used to specify a specific rotation value.</p>
<p>The frequency (from most common to least) of English letters is as follows:</p>
<p>ETAONRISHDLFCMUGPYWBVKXJQZ</p>
<p>Their frequencies as a percentage are as follows:</p>
<p>E(13), T(10.5), A(8.1), O(7.9), N(7.1), R(6.8), I(6.3), S(6.1), H(5.2), D(3.8), L(3.4), F(2.9), C(2.7), M(2.5), U(2.4), G(2), P(1.9), Y(1.9), W(1.5), B(1.4), V(.9), K(.4), X(.15), J(.13), Q(.11), Z(.07).</p>
<p>Rotated postings to USENET and some of the databases used by the <a href="/docs/linux/man/6-fortune/">fortune</a>(6) program are rotated by 13 characters.</p>
