---
title: "Crypt::GCrypt::MPI(3)"
name: "crypt-gcrypt-mpi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-gcrypt-mpi/"
description: "Crypt::GCrypt::MPI – Perl interface to multi-precision integers from the GNU Cryptographic library"
---

<p>Crypt::GCrypt::MPI – Perl interface to multi-precision integers from the GNU Cryptographic library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::GCrypt::MPI;
  my $mpi = Crypt::GCrypt::MPI-&gt;new();</code></pre><h2>ABSTRACT</h2>
<p>Crypt::GCrypt::MPI provides an object interface to multi-precision integers from the C libgcrypt library.</p> <h2>BASIC OPERATIONS</h2> <h3><b>new()</b></h3>
<p>Create a new multi-precision integer.</p>

<pre>  my $mpi = Crypt::GCrypt::MPI::new(
    secure =&gt; 1,
    value =&gt; 20,
  );
</pre>
<p>No parameters are required. If only one parameter is given, it is treated as the &quot;value&quot; parameter. Available parameters:</p>
<dl> 
<dt>value</dt> 
<dd>The initial value of the MPI. This can be an integer, a string, or another Crypt::GCrypt::MPI. (It would also be nice to be able to initialize it with a Math::Int).</dd> 
<dt>secure</dt> 
<dd>If this parameter evaluates to non-zero, initialize the MPI using secure memory, if possible.</dd> 
<dt>format</dt> 
<dd>If the value is a string, the format parameter suggests how to convert the string. See CONVERSION FORMATS for the available formats. Defaults to Crypt::GCrypt::MPI::FMT_STD.</dd>
</dl> <h3><b>set()</b></h3>
<p>Copies the value of the other Crypt::GCrypt::MPI object.</p>

<pre>  $mpi-&gt;set($othermpi);
</pre> <h3><b>swap()</b></h3>
<p>Exchanges the value with the value of another Crypt::GCrpyt::MPI object:</p>

<pre>  $mpi-&gt;swap($othermpi);
</pre> <h3><b>is_secure()</b></h3>
<p>Returns true if the Crypt::GCrypt::MPI uses secure memory, where possible.</p> <h3>cmp($other)</h3>
<p>Compares this object against another Crypt::GCrypt::MPI object, returning 0 if the two values are equal, positive if this value is greater, negative if $other is greater.</p> <h3>mutually_prime($other)</h3>
<p>Compares this object against another Crypt::GCrypt::MPI object, returning true only if the two values share no factors in common other than 1.</p> <h3><b>copy()</b></h3>
<p>Returns a new Crypt::GCrypt::MPI object, with the contents identical to this one. This is different from using the assignment operator (=), which just makes two references to the same object. For example:</p>

<pre> $b = new Crypt::GCrypt::MPI(15);
 $a = $b;
 $b-&gt;add(1); # $a points to the same object,
             # so both $a and $b contain 16.
 $a = $b-&gt;copy(); # $a and $b are both 16, but
                  # different objects; no risk of
                  # double-free.
 $b-&gt;add(1); # $a == 16, $b == 17
</pre>
<p>If $b is a Crypt::GCrypt::MPI object, then &quot;$a = $b-&gt;<b>copy()</b>;&quot; is identical to &quot;$a = Crypt::GCrypt::MPI-&gt;new($b);&quot;</p> <h2>CALCULATIONS</h2>
<p>All calculation operations modify the object they are called on, and return the same object, so you can chain them like this:</p>

<pre> $g-&gt;addm($a, $m)-&gt;mulm($b, $m)-&gt;gcd($x);
</pre>
<p>If you don't want an operation to affect the initial object, use the <b>copy()</b> operator:</p>

<pre> $h = $g-&gt;copy()-&gt;addm($a, $m)-&gt;mulm($b, $m)-&gt;gcd($x);
</pre> <h3>add($other)</h3>
<p>Adds the value of $other to this MPI.</p> <h3>addm($other, $modulus)</h3>
<p>Adds the value of $other to this MPI, modulo the value of $modulus.</p> <h3>sub($other)</h3>
<p>Subtracts the value of $other from this MPI.</p> <h3>subm($other, $modulus)</h3>
<p>Subtracts the value of $other from this MPI, modulo the value of $modulus.</p> <h3>mul($other)</h3>
<p>Multiply this MPI by the value of $other.</p> <h3>mulm($other, $modulus)</h3>
<p>Multiply this MPI by the value of $other, modulo the value of $modulus.</p> <h3>mul_2exp($e)</h3>
<p>Multiply this MPI by 2 raised to the power of $e (this is a leftward bitshift)</p> <h3>div($other)</h3>
<p>Divide this MPI by the value of $other, leaving the integer quotient. (This is integer division)</p> <h3>mod($other)</h3>
<p>Divide this MPI by the value of $other, leaving the integer remainder. (This is the modulus operation)</p> <h3>powm($other, $modulus)</h3>
<p>Raise this MPI to the power of $other, modulo the value of $modulus.</p> <h3>invm($modulus)</h3>
<p>Find the multiplicative inverse of this MPI, modulo $modulus.</p> <h3>gcd($other)</h3>
<p>Find the greatest common divisor of this MPI and $other.</p> <h2>OUTPUT AND DEBUGGING</h2> <h3><b>dump()</b></h3>
<p>Send the MPI to the libgcrypt debugging stream.</p> <h3>print($format)</h3>
<p>Return a string with the data of this MPI, in a given format. See CONVERSION FORMATS for the available formats.</p> <h2>CONVERSION FORMATS</h2>
<p>The available printing and scanning formats are all in the Crypt::GCrypt::MPI namespace, and have the same meanings as in gcrypt.</p> <h3>FMT_STD</h3>
<p>Two's complement representation.</p> <h3>FMT_PGP</h3>
<p>Same as FMT_STD, but with two-byte length header, as used in OpenPGP. (Only works for non-negative values)</p> <h3>FMT_SSH</h3>
<p>Same as FMT_STD, but with four-byte length header, as used by OpenSSH.</p> <h3>FMT_HEX</h3>
<p>Hexadecimal string in ASCII.</p> <h3>FMT_USG</h3>
<p>Simple unsigned integer.</p> <h2>BUGS AND FEEDBACK</h2>
<p>Crypt::GCrypt::MPI does not currently auto-convert to and from Math::BigInt objects, even though it should.</p>
<p>Other than that, here are no known bugs. You are very welcome to write mail to the maintainer (aar@cpan.org) with your contributions, comments, suggestions, bug reports or complaints.</p> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p>Daniel Kahn Gillmor &lt;dkg@fifthhorseman.net&gt;</p>
<p>Alessandro Ranellucci &lt;aar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © Daniel Kahn Gillmor. Crypt::GCrypt::MPI is free software, you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was initially inspired by the GCrypt.pm bindings made by Robert Bihlmeyer in 2002. Thanks to users who give feedback and submit patches (see Changelog).</p> <h2>DISCLAIMER</h2>
<p>This software is provided by the copyright holders and contributors ``as is'' and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. In no event shall the regents or contributors be liable for any direct, indirect, incidental, special, exemplary, or consequential damages (including, but not limited to, procurement of substitute goods or services; loss of use, data, or profits; or business interruption) however caused and on any theory of liability, whether in contract, strict liability, or tort (including negligence or otherwise) arising in any way out of the use of this software, even if advised of the possibility of such damage.</p>
