---
title: "Digest::SHA3(3)"
name: "digest-sha3"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-sha3/"
description: "Digest::SHA3 – Perl extension for SHA-3"
---

<p>Digest::SHA3 – Perl extension for SHA-3</p> <h2>SYNOPSIS</h2>
<p>In programs:</p><pre><code>                # Functional interface
        use Digest::SHA3 qw(sha3_224 sha3_256_hex sha3_512_base64 ...);
        $digest = sha3_224($data);
        $digest = sha3_256_hex($data);
        $digest = sha3_384_base64($data);
        $digest = sha3_512($data);
                # Object-oriented
        use Digest::SHA3;
        $sha3 = Digest::SHA3-&gt;new($alg);
        $sha3-&gt;add($data);              # feed data into stream
        $sha3-&gt;addfile(*F);
        $sha3-&gt;addfile($filename);
        $sha3-&gt;add_bits($bits);
        $sha3-&gt;add_bits($data, $nbits);
        $digest = $sha3-&gt;digest;        # compute digest
        $digest = $sha3-&gt;hexdigest;
        $digest = $sha3-&gt;b64digest;
                # Compute extendable-length digest
        $sha3 = Digest::SHA3-&gt;new(128000)-&gt;add($data);  # SHAKE128
        $digest  = $sha3-&gt;squeeze;
        $digest .= $sha3-&gt;squeeze;
        ...
        $sha3 = Digest::SHA3-&gt;new(256000)-&gt;add($data);  # SHAKE256
        $digest  = $sha3-&gt;squeeze;
        $digest .= $sha3-&gt;squeeze;
        ...</code></pre><h2>ABSTRACT</h2>
<p>Digest::SHA3 is a complete implementation of the NIST SHA-3 cryptographic hash function, as specified in FIPS 202 (SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions).</p>
<p>The module gives Perl programmers a convenient way to calculate SHA3-224, SHA3-256, SHA3-384, and SHA3-512 message digests, as well as variable-length hashes using SHAKE128 and SHAKE256. Digest::SHA3 can handle all types of input, including partial-byte data.</p> <h2>DESCRIPTION</h2>
<p>Digest::SHA3 is written in C for speed. If your platform lacks a C compiler, perhaps you can find the module in a binary form compatible with your particular processor and operating system.</p>
<p>The programming interface is easy to use: it's the same one found in CPAN's Digest module. So, if your applications currently use Digest::SHA and you'd prefer the newer flavor of the NIST standard, it's a simple matter to convert them.</p>
<p>The interface provides two ways to calculate digests: all-at-once, or in stages. To illustrate, the following short program computes the SHA3-256 digest of &quot;hello world&quot; using each approach:</p>

<pre>        use Digest::SHA3 qw(sha3_256_hex);
        $data = &quot;hello world&quot;;
        @frags = split(//, $data);
        # all-at-once (Functional style)
        $digest1 = sha3_256_hex($data);
        # in-stages (OOP style)
        $state = Digest::SHA3-&gt;new(256);
        for (@frags) { $state-&gt;add($_) }
        $digest2 = $state-&gt;hexdigest;
        print $digest1 eq $digest2 ?
                &quot;that's the ticket!\n&quot; : &quot;oops!\n&quot;;
</pre>
<p>To calculate the digest of an n-bit message where <i>n</i> is not a multiple of 8, use the <b><i>add_bits()</i></b><i></i> method. For example, consider the 446-bit message consisting of the bit-string &quot;110&quot; repeated 148 times, followed by &quot;11&quot;. Here's how to display its SHA3-512 digest:</p>

<pre>        use Digest::SHA3;
        $bits = &quot;110&quot; x 148 . &quot;11&quot;;
        $sha3 = Digest::SHA3-&gt;new(512)-&gt;add_bits($bits);
        print $sha3-&gt;hexdigest, &quot;\n&quot;;
</pre>
<p>Note that for larger bit-strings, it's more efficient to use the two-argument version <i>add_bits($data, </i><i>$nbits</i><i>)</i>, where <i>$data</i><i></i> is in the customary packed binary format used for Perl strings.</p> <h2>UNICODE AND SIDE EFFECTS</h2>
<p>Perl supports Unicode strings as of version 5.6. Such strings may contain wide characters: namely, characters whose ordinal values are greater than 255. This can cause problems for digest algorithms such as SHA-3 that are specified to operate on sequences of bytes.</p>
<p>The rule by which Digest::SHA3 handles a Unicode string is easy to state, but potentially confusing to grasp: the string is interpreted as a sequence of byte values, where each byte value is equal to the ordinal value (viz. code point) of its corresponding Unicode character. That way, the Unicode string 'abc' has exactly the same digest value as the ordinary string 'abc'.</p>
<p>Since a wide character does not fit into a byte, the Digest::SHA3 routines croak if they encounter one. Whereas if a Unicode string contains no wide characters, the module accepts it quite happily. The following code illustrates the two cases:</p>

<pre>        $str1 = pack('U*', (0..255));
        print sha3_224_hex($str1);              # ok
        $str2 = pack('U*', (0..256));
        print sha3_224_hex($str2);              # croaks
</pre>
<p>Be aware that the digest routines silently convert UTF-8 input into its equivalent byte sequence in the native encoding (cf. utf8::downgrade). This side effect influences only the way Perl stores the data internally, but otherwise leaves the actual value of the data intact.</p> <h2>PADDING OF BASE64 DIGESTS</h2>
<p>By convention, CPAN Digest modules do <b>not</b> pad their Base64 output. Problems can occur when feeding such digests to other software that expects properly padded Base64 encodings.</p>
<p>For the time being, any necessary padding must be done by the user. Fortunately, this is a simple operation: if the length of a Base64-encoded digest isn't a multiple of 4, simply append &quot;=&quot; characters to the end of the digest until it is:</p>

<pre>        while (length($b64_digest) % 4) {
                $b64_digest .= '=';
        }
</pre>
<p>To illustrate, <i>sha3_256_base64(&quot;abc&quot;)</i> is computed to be</p>

<pre>        Ophdp0/iJbIEXBcta9OQvYVfCG4+nVJbRr/iRRFDFTI
</pre>
<p>which has a length of 43. So, the properly padded version is</p>

<pre>        Ophdp0/iJbIEXBcta9OQvYVfCG4+nVJbRr/iRRFDFTI=
</pre> <h2>EXPORT</h2>
<p>None by default.</p> <h2>EXPORTABLE FUNCTIONS</h2>
<p>Provided your C compiler supports a 64-bit type (e.g. the <i>long</i> <i>long</i> of C99, or <i>__int64</i> used by Microsoft C/C++), all of these functions will be available for use. Otherwise you won't be able to perform any of them.</p>
<p>In the interest of simplicity, maintainability, and small code size, it's unlikely that future versions of this module will support a 32-bit implementation. Older platforms using 32-bit-only compilers should continue to favor 32-bit hash implementations such as SHA-1, SHA-224, or SHA-256. The desire to use the SHA-3 hash standard, dating from 2015, should reasonably require that one's compiler adhere to programming language standards dating from at least 1999.</p>
<p><i>Functional style</i></p>
<dl> 
<dt><b>sha3_224($data, ...)</b></dt> 
 
<dt><b>sha3_256($data, ...)</b></dt> 
 
<dt><b>sha3_384($data, ...)</b></dt> 
 
<dt><b>sha3_512($data, ...)</b></dt> 
 
<dt><b>shake128($data, ...)</b></dt> 
 
<dt><b>shake256($data, ...)</b></dt> 
<dd>Logically joins the arguments into a single string, and returns its SHA3-0/224/256/384/512 digest encoded as a binary string. <p>The digest size for shake128 is 1344 bits (168 bytes); for shake256, it's 1088 bits (136 bytes). To obtain extendable-output from the SHAKE algorithms, use the object-oriented interface with repeated calls to the <i>squeeze</i> method.</p> </dd> 
<dt><b>sha3_224_hex($data, ...)</b></dt> 
 
<dt><b>sha3_256_hex($data, ...)</b></dt> 
 
<dt><b>sha3_384_hex($data, ...)</b></dt> 
 
<dt><b>sha3_512_hex($data, ...)</b></dt> 
 
<dt><b>shake128_hex($data, ...)</b></dt> 
 
<dt><b>shake256_hex($data, ...)</b></dt> 
<dd>Logically joins the arguments into a single string, and returns its SHA3-0/224/256/384/512 or SHAKE128/256 digest encoded as a hexadecimal string.</dd> 
<dt><b>sha3_224_base64($data, ...)</b></dt> 
 
<dt><b>sha3_256_base64($data, ...)</b></dt> 
 
<dt><b>sha3_384_base64($data, ...)</b></dt> 
 
<dt><b>sha3_512_base64($data, ...)</b></dt> 
 
<dt><b>shake128_base64($data, ...)</b></dt> 
 
<dt><b>shake256_base64($data, ...)</b></dt> 
<dd>Logically joins the arguments into a single string, and returns its SHA3-0/224/256/384/512 or SHAKE128/256 digest encoded as a Base64 string. <p>It's important to note that the resulting string does <b>not</b> contain the padding characters typical of Base64 encodings. This omission is deliberate, and is done to maintain compatibility with the family of CPAN Digest modules. See &quot;PADDING OF BASE64 DIGESTS&quot; for details.</p> </dd>
</dl>
<p><i>OOP style</i></p>
<dl> 
<dt><b>new($alg)</b></dt> 
<dd>Returns a new Digest::SHA3 object. Allowed values for <i>$alg</i><i></i> are 224, 256, 384, and 512 for the SHA3 algorithms; or 128000 and 256000 for SHAKE128 and SHAKE256, respectively. If the argument is missing, SHA3-224 will be used by default. <p>Invoking <i>new</i> as an instance method will not create a new object; instead, it will simply reset the object to the initial state associated with <i>$alg</i><i></i>. If the argument is missing, the object will continue using the same algorithm that was selected at creation.</p> </dd> 
<dt><b>reset($alg)</b></dt> 
<dd>This method has exactly the same effect as <i>new($alg)</i>. In fact, <i>reset</i> is just an alias for <i>new</i>.</dd> 
<dt><b>hashsize</b></dt> 
<dd>Returns the number of digest bits for this object. The values are 224, 256, 384, 512, 1344, and 1088 for SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHAKE128, and SHAKE256, respectively.</dd> 
<dt><b>algorithm</b></dt> 
<dd>Returns the digest algorithm for this object. The values are 224, 256, 384, 512, 128000, and 256000 for SHA3-224, SHA3-256, SHA3-384, SHA3-512, SHAKE128, and SHAKE256, respectively.</dd> 
<dt><b>clone</b></dt> 
<dd>Returns a duplicate copy of the object.</dd> 
<dt><b>add($data, ...)</b></dt> 
<dd>Logically joins the arguments into a single string, and uses it to update the current digest state. In other words, the following statements have the same effect:  <pre>        $sha3-&gt;add(&quot;a&quot;); $sha3-&gt;add(&quot;b&quot;); $sha3-&gt;add(&quot;c&quot;);
        $sha3-&gt;add(&quot;a&quot;)-&gt;add(&quot;b&quot;)-&gt;add(&quot;c&quot;);
        $sha3-&gt;add(&quot;a&quot;, &quot;b&quot;, &quot;c&quot;);
        $sha3-&gt;add(&quot;abc&quot;);
    </pre> <p>The return value is the updated object itself.</p> </dd> 
<dt><b>add_bits($data, </b><b>$nbits</b><b> [, </b><b>$lsb</b><b>])</b></dt> 
 
<dt><b>add_bits($bits)</b></dt> 
<dd>Updates the current digest state by appending bits to it. The return value is the updated object itself. <p>The first form causes the most-significant <i>$nbits</i><i></i> of <i></i><i>$data</i><i></i> to be appended to the stream. The <i></i><i>$data</i><i></i> argument is in the customary binary format used for Perl strings. Setting the optional <i></i><i>$lsb</i><i></i> flag to a true value indicates that the final (partial) byte of <i></i><i>$data</i><i></i> is aligned with the least-significant bit; by default it's aligned with the most-significant bit, as required by the parent Digest module.</p> <p>The second form takes an ASCII string of &quot;0&quot; and &quot;1&quot; characters as its argument. It's equivalent to</p>  <pre>        $sha3-&gt;add_bits(pack(&quot;B*&quot;, $bits), length($bits));
    </pre> <p>So, the following three statements do the same thing:</p>  <pre>        $sha3-&gt;add_bits(&quot;111100001010&quot;);
        $sha3-&gt;add_bits(&quot;\xF0\xA0&quot;, 12);
        $sha3-&gt;add_bits(&quot;\xF0\x0A&quot;, 12, 1);
    </pre> <p>SHA-3 uses least-significant-bit ordering for its internal operation. This means that</p>  <pre>        $sha3-&gt;add_bits(&quot;110&quot;);
    </pre> <p>is equivalent to</p>  <pre>        $sha3-&gt;add_bits(&quot;0&quot;)-&gt;add_bits(&quot;1&quot;)-&gt;add_bits(&quot;1&quot;);
    </pre> <p>Many public test vectors for SHA-3, such as the Keccak known-answer tests, are delivered in least-significant-bit format. Using the optional <i>$lsb</i><i></i> flag in these cases allows your code to be simpler and more efficient. See the test directory for examples.</p> <p>The fact that SHA-2 and SHA-3 employ opposite bit-ordering schemes has caused noticeable confusion in the programming community. Exercise caution if your code examines individual bits in data streams.</p> </dd> 
<dt><b>addfile(*FILE)</b></dt> 
<dd>Reads from <i>FILE</i> until EOF, and appends that data to the current state. The return value is the updated object itself.</dd> 
<dt><b>addfile($filename [, </b><b>$mode</b><b>])</b></dt> 
<dd>Reads the contents of <i>$filename</i><i></i>, and appends that data to the current state. The return value is the updated object itself. <p>By default, <i>$filename</i><i></i> is simply opened and read; no special modes or I/O disciplines are used. To change this, set the optional <i></i><i>$mode</i><i></i> argument to one of the following values:</p>  <pre>        &quot;b&quot;     read file in binary mode
        &quot;U&quot;     use universal newlines
        &quot;0&quot;     use BITS mode
    </pre> <p>The &quot;U&quot; mode is modeled on Python's &quot;Universal Newlines&quot; concept, whereby DOS and Mac OS line terminators are converted internally to UNIX newlines before processing. This ensures consistent digest values when working simultaneously across multiple file systems. <b>The &quot;U&quot; mode influences</b> <b>only text files</b>, namely those passing Perl's <i>-T</i> test; binary files are processed with no translation whatsoever.</p> <p>The BITS mode (&quot;0&quot;) interprets the contents of <i>$filename</i><i></i> as a logical stream of bits, where each ASCII '0' or '1' character represents a 0 or 1 bit, respectively. All other characters are ignored. This provides a convenient way to calculate the digest values of partial-byte data by using files, rather than having to write programs using the <i>add_bits</i> method.</p> </dd> 
<dt><b>digest</b></dt> 
<dd>Returns the digest encoded as a binary string. <p>Note that the <i>digest</i> method is a read-once operation. Once it has been performed, the Digest::SHA3 object is automatically reset in preparation for calculating another digest value. Call <i>$sha</i><i>-&gt;clone-&gt;digest</i> if it's necessary to preserve the original digest state.</p> </dd> 
<dt><b>hexdigest</b></dt> 
<dd>Returns the digest encoded as a hexadecimal string. <p>Like <i>digest</i>, this method is a read-once operation. Call <i>$sha</i><i>-&gt;clone-&gt;hexdigest</i> if it's necessary to preserve the original digest state.</p> </dd> 
<dt><b>b64digest</b></dt> 
<dd>Returns the digest encoded as a Base64 string. <p>Like <i>digest</i>, this method is a read-once operation. Call <i>$sha</i><i>-&gt;clone-&gt;b64digest</i> if it's necessary to preserve the original digest state.</p> <p>It's important to note that the resulting string does <b>not</b> contain the padding characters typical of Base64 encodings. This omission is deliberate, and is done to maintain compatibility with the family of CPAN Digest modules. See &quot;PADDING OF BASE64 DIGESTS&quot; for details.</p> </dd> 
<dt><b>squeeze</b></dt> 
<dd>Returns the next 168 (136) bytes of the SHAKE128 (SHAKE256) digest encoded as a binary string. The <i>squeeze</i> method may be called repeatedly to construct digests of any desired length. <p>This method is <b>applicable only to SHAKE128 and SHAKE256 objects</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Digest, Digest::SHA, Digest::Keccak</p>
<p>The FIPS 202 SHA-3 Standard can be found at:</p>
<p>&lt;http://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.202.pdf&gt;</p>
<p>The Keccak/SHA-3 specifications can be found at:</p>
<p>&lt;http://keccak.noekeon.org/Keccak-reference-3.0.pdf&gt; &lt;http://keccak.noekeon.org/Keccak-submission-3.pdf&gt;</p> <h2>AUTHOR</h2>
<pre>        Mark Shelor     &lt;mshelor@cpan.org&gt;
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>The author is particularly grateful to</p>

<pre>        Guido Bertoni
        Joan Daemen
        Michael Peeters
        Chris Skiscim
        Gilles Van Assche
</pre>
<p>&quot;Nothing is more fatiguing nor, in the long run, more exasperating than the daily effort to believe things which daily become more incredible. To be done with this effort is an indispensible condition of secure and lasting happiness.&quot; - Bertrand Russell</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012-2022 Mark Shelor</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>perlartistic</p>
