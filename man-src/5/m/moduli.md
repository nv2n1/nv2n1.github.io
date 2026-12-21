---
title: "moduli(5)"
name: "moduli"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduli/"
description: "moduli – Diffie-Hellman moduli"
---

<p><code>moduli</code> – Diffie-Hellman moduli</p> <h2>DESCRIPTION</h2>
<p>The /etc/ssh/moduli file contains prime numbers and generators for use by <a href="/docs/linux/man/8-sshd/">sshd</a>(8) in the Diffie-Hellman Group Exchange key exchange method.</p>
<p>New moduli may be generated with <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) using a two-step process. An initial <i>candidate generation</i> pass, using <code>ssh-keygen -M generate</code>, calculates numbers that are likely to be useful. A second <i>primality testing</i> pass, using <code>ssh-keygen -M screen</code>, provides a high degree of assurance that the numbers are prime and are safe for use in Diffie-Hellman operations by <a href="/docs/linux/man/8-sshd/">sshd</a>(8). This <code>moduli</code> format is used as the output from each pass.</p>
<p>The file consists of newline-separated records, one per modulus, containing seven space-separated fields. These fields are as follows:</p> <dl> 
<dt>timestamp</dt> 
<dd>The time that the modulus was last processed as YYYYMMDDHHMMSS.</dd> 
<dt>type</dt> 
<dd>Decimal number specifying the internal structure of the prime modulus. Supported types are:  <dl> 
<dt>0</dt> 
<dd>Unknown, not tested.</dd> 
<dt>2</dt> 
<dd>&quot;Safe&quot; prime; (p-1)/2 is also prime.</dd> 
<dt>4</dt> 
<dd>Sophie Germain; 2p+1 is also prime.</dd> </dl> <p>Moduli candidates initially produced by <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) are Sophie Germain primes (type 4). Further primality testing with <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) produces safe prime moduli (type 2) that are ready for use in <a href="/docs/linux/man/8-sshd/">sshd</a>(8). Other types are not used by OpenSSH.</p> </dd> 
<dt>tests</dt> 
<dd>Decimal number indicating the type of primality tests that the number has been subjected to represented as a bitmask of the following values:  <dl> 
<dt>0x00</dt> 
<dd>Not tested.</dd> 
<dt>0x01</dt> 
<dd>Composite number – not prime.</dd> 
<dt>0x02</dt> 
<dd>Sieve of Eratosthenes.</dd> 
<dt>0x04</dt> 
<dd>Probabilistic Miller-Rabin primality tests.</dd> </dl> <p>The <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) moduli candidate generation uses the Sieve of Eratosthenes (flag 0x02). Subsequent <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) primality tests are Miller-Rabin tests (flag 0x04).</p> </dd> 
<dt>trials</dt> 
<dd>Decimal number indicating the number of primality trials that have been performed on the modulus.</dd> 
<dt>size</dt> 
<dd>Decimal number indicating the size of the prime in bits.</dd> 
<dt>generator</dt> 
<dd>The recommended generator for use with this modulus (hexadecimal).</dd> 
<dt>modulus</dt> 
<dd>The modulus itself in hexadecimal.</dd>
</dl> <p>When performing Diffie-Hellman Group Exchange, <a href="/docs/linux/man/8-sshd/">sshd</a>(8) first estimates the size of the modulus required to produce enough Diffie-Hellman output to sufficiently key the selected symmetric cipher. <a href="/docs/linux/man/8-sshd/">sshd</a>(8) then randomly selects a modulus from <var>/etc/ssh/moduli</var> that best meets the size requirement.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>STANDARDS</h2>
<p><cite>M. Friedl, N. Provos, and W. Simpson, Diffie-Hellman Group Exchange for the Secure Shell (SSH) Transport Layer Protocol, RFC 4419, March 2006.</cite></p>
