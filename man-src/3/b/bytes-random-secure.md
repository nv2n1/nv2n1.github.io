---
title: "Bytes::Random::Secure(3)"
name: "bytes-random-secure"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bytes-random-secure/"
description: "Bytes::Random::Secure – Perl extension to generate cryptographically-secure random bytes."
---

<p>Bytes::Random::Secure – Perl extension to generate cryptographically-secure random bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bytes::Random::Secure qw(
        random_bytes random_bytes_base64 random_bytes_hex
    );
    my $bytes = random_bytes(32); # A string of 32 random bytes.
    my $bytes = random_string_from( 'abcde', 10 ); # 10 random a,b,c,d, and e's.
    my $bytes_as_base64 = random_bytes_base64(57); # Base64 encoded rand bytes.
    my $bytes_as_hex = random_bytes_hex(8); # Eight random bytes as hex digits.
    my $bytes_as_quoted_printable = random_bytes_qp(100); # QP encoded bytes.
    my $random = Bytes::Random::Secure-&gt;new(
        Bits        =&gt; 64,
        NonBlocking =&gt; 1,
    ); # Seed with 64 bits, and use /dev/urandom (or other non-blocking).
    my $bytes = $random-&gt;bytes(32); # A string of 32 random bytes.
    my $long  = $random-&gt;irand;     # 32-bit random integer.</code></pre><h2>DESCRIPTION</h2>
<p>Bytes::Random::Secure provides two interfaces for obtaining crypto-quality random bytes. The simple interface is built around plain functions. For greater control over the Random Number Generator's seeding, there is an Object Oriented interface that provides much more flexibility.</p>
<p>The &quot;functions&quot; interface provides functions that can be used any time you need a string of a specific number of random bytes. The random bytes are available as simple strings, or as hex-digits, Quoted Printable, or MIME Base64. There are equivalent methods available from the OO interface, plus a few others.</p>
<p>This module can be a drop-in replacement for Bytes::Random, with the primary enhancement of using a cryptographic-quality random number generator to create the random data. The &quot;random_bytes&quot; function emulates the user interface of Bytes::Random's function by the same name. But with Bytes::Random::Secure the random number generator comes from Math::Random::ISAAC, and is suitable for cryptographic purposes. The harder problem to solve is how to seed the generator. This module uses Crypt::Random::Seed to generate the initial seeds for Math::Random::ISAAC.</p>
<p>In addition to providing random_bytes(), this module also provides several functions not found in Bytes::Random: &quot;random_string_from&quot;, random_bytes_base64(), &quot;random_bytes_hex&quot;, and &quot;random_bytes_qp&quot;.</p>
<p>And finally, for those who need finer control over how Crypt::Random::Seed generates its seed, there is an object oriented interface with a constructor that facilitates configuring the seeding process, while providing methods that do everything the &quot;functions&quot; interface can do (truth be told, the functions interface is just a thin wrapper around the OO version, with some sane defaults selected). The OO interface also provides an &quot;irand&quot; method, not available through the functions interface.</p> <h2>RATIONALE</h2>
<p>There are many uses for cryptographic quality randomness. This module aims to provide a generalized tool that can fit into many applications while providing a minimal dependency chain, and a user interface that is simple. You're free to come up with your own use-cases, but there are several obvious ones:</p>
<ul> <li>Creating temporary passphrases (random_string_from()).</li> <li>Generating per-account random salt to be hashed along with passphrases (and stored alongside them) to prevent rainbow table attacks.</li> <li>Generating a secret that can be hashed along with a cookie's session content to prevent cookie forgeries.</li> <li>Building raw cryptographic-quality pseudo-random data sets for testing or sampling.</li> <li>Feeding secure key-gen utilities.</li>
</ul>
<p>Why use this module? This module employs several well-designed CPAN tools to first generate a strong random seed, and then to instantiate a high quality random number generator based on the seed. The code in this module really just glues together the building blocks. However, it has taken a good deal of research to come up with what I feel is a strong tool-chain that isn't going to fall back to a weak state on some systems. The interface is designed with simplicity in mind, to minimize the potential for misconfiguration.</p> <h2>EXPORTS</h2>
<p>By default &quot;random_bytes&quot; is the only function exported. Optionally &quot;random_string_from&quot;, &quot;random_bytes_base64&quot;, &quot;random_bytes_hex&quot;, and &quot;random_bytes_qp&quot; may be exported.</p> <h2>FUNCTIONS</h2>
<p>The <b>functions interface</b> seeds the ISAAC generator on first use with a 256 bit seed that uses Crypt::Random::Seed's default configuration as a strong random seed source.</p> <h3>random_bytes</h3>
<pre>    my $random_bytes = random_bytes( 512 );
</pre>
<p>Returns a string containing as many random bytes as requested. Obviously the string isn't useful for display, as it can contain any byte value from 0 through 255.</p>
<p>The parameter is a byte-count, and must be an integer greater or equal to zero.</p> <h3>random_string_from</h3>
<pre>    my $random_bytes = random_string_from( $bag, $length );
    my $random_bytes = random_string_from( 'abc', 50 );
</pre>
<p>$bag is a string of characters from which &quot;random_string_from&quot; may choose in building a random string. We call it a 'bag', because it's permissible to have repeated chars in the bag (if not, we could call it a set). Repeated digits get more weight. For example, &quot;random_string_from( 'aab', 1 )&quot; would have a 66.67% chance of returning an 'a', and a 33.33% chance of returning a 'b'. For unweighted distribution, ensure there are no duplicates in $bag.</p>
<p>This <i>isn't</i> a &quot;draw and discard&quot;, or a permutation algorithm; each character selected is independent of previous or subsequent selections; duplicate selections are possible by design.</p>
<p>Return value is a string of size $length, of characters chosen at random from the 'bag' string.</p>
<p>It is perfectly legal to pass a Unicode string as the &quot;bag&quot;, and in that case, the yield will include Unicode characters selected from those passed in via the bag string.</p>
<p>This function is useful for random string generation such as temporary random passwords.</p> <h3>random_bytes_base64</h3>
<pre>    my $random_bytes_b64           = random_bytes_base64( $num_bytes );
    my $random_bytes_b64_formatted = random_bytes_base64( $num_bytes, $eol );
</pre>
<p>Returns a MIME Base64 encoding of a string of $number_of_bytes random bytes. Note, it should be obvious, but is worth mentioning that a base64 encoding of base256 data requires more digits to represent the bytes requested. The actual number of digits required, including padding is 4(n/3). Furthermore, the Base64 standard is to add padding to the end of any string for which &quot;length % 57&quot; is a non-zero value.</p>
<p>If an $eol is specified, the character(s) specified will be used as line delimiters after every 76th character. The default is &quot;qq{\n}&quot;. If you wish to eliminate line-break insertions, specify an empty string: &quot;q{}&quot;.</p> <h3>random_bytes_hex</h3>
<pre>    my $random_bytes_as_hex = random_bytes_hex( $num_bytes );
</pre>
<p>Returns a string of hex digits representing the string of $number_of_bytes random bytes.</p>
<p>It's worth mentioning that a hex (base16) representation of base256 data requires two digits for every byte requested. So &quot;length( random_bytes_hex( 16 ) )&quot; will return 32, as it takes 32 hex digits to represent 16 bytes. Simple stuff, but better to mention it now than forget and set a database field that's too narrow.</p> <h3>random_bytes_qp</h3>
<pre>    my $random_bytes_qp           = random_bytes_qp( $num_bytes );
    my $random_bytes_qp_formatted = random_bytes_qp( $num_bytes, $eol );
</pre>
<p>Produces a string of $num_bytes random bytes, using MIME Quoted Printable encoding (as produced by MIME::QuotedPrint's &quot;encode_qp&quot; function. The default configuration uses &quot;\n&quot; as a line break after every 76 characters, and the &quot;binmode&quot; setting is used to guarantee a lossless round trip. If no line break is wanted, pass an empty string as $eol.</p> <h2>METHODS</h2>
<p>The <b>Object Oriented interface</b> provides methods that mirror the &quot;functions&quot; interface. However, the OO interface offers the advantage that the user can control how many bits of entropy are used in seeding, and even how Crypt::Random::Seed is configured.</p> <h3>new</h3>
<pre>    my $random = Bytes::Random::Secure-&gt;new( Bits =&gt; 512 );
    my $bytes  = $random-&gt;bytes( 32 );
</pre>
<p>The constructor is used to specify how the ISAAC generator is seeded. Future versions may also allow for alternate CSPRNGs to be selected. If no parameters are passed the default configuration specifies 256 bits for the seed. The rest of the default configuration accepts the Crypt::Random::Seed defaults, which favor the strongest operating system provided entropy source, which in many cases may be &quot;blocking&quot;.</p>
<p><i>CONSTRUCTOR PARAMETERS</i></p>
<p>Bits</p>

<pre>    my $random = Bytes::Random::Secure-&gt;new( Bits =&gt; 128 );
</pre>
<p>The &quot;Bits&quot; parameter specifies how many bits (rounded up to nearest multiple of 32) will be used in seeding the ISAAC random number generator. The default is 256 bits of entropy. But in some cases it may not be necessary, or even wise to pull so many bits of entropy out of &quot;/dev/random&quot; (a blocking source).</p>
<p>Any value between 64 and 8192 will be accepted. If an out-of-range value is specified, or a value that is not a multiple of 32, a warning will be generated and the parameter will be rounded up to the nearest multiple of 32 within the range of 64 through 8192 bits. So if 16384 is specified, you will get 8192. If 33 is specified, you will get 64.</p>
<p><b>Note:</b> In the Perlish spirit of &quot;<i>no arbitrary limits</i>&quot;, the maximum number of bits this module accepts is 8192, which is the maximum number that ISAAC can utilize. But just because you <i>can</i> specify a seed of 8192 bits doesn't mean you ought to, much less need to. And if you do, you probably want to use the &quot;NonBlocking&quot; option, discussed below. 8192 bits is a lot to ask from a blocking source such as &quot;/dev/random&quot;, and really anything beyond 512 bits in the seed is probably wasteful.</p>
<p>PRNG</p>
<p>Reserved for future use. Eventually the user will be able to select other RNGs aside from Math::Random::ISAAC.</p>
<p>Unique</p>
<p>Reserved for future use.</p>
<p>Other Crypt::Random::Seed Configuration Parameters</p>
<p>For additional seeding control, refer to the POD for Crypt::Random::Seed. By supplying a Crypt::Random::Seed parameter to Bytes::Random::Secure's constructor, it will be passed through to Crypt::Random::Seed. For example:</p>

<pre>    my $random = Bytes::Random::Secure-&gt;new( NonBlocking =&gt; 1, Bits =&gt; 64 );
</pre>
<p>In this example, &quot;Bits&quot; is used internally, while &quot;NonBlocking&quot; is passed through to Crypt::Random::Seed.</p> <h3>bytes</h3>
<pre>    my $random_bytes = $random-&gt;bytes(1024);
</pre>
<p>This works just like the &quot;random_bytes&quot; function.</p> <h3>string_from</h3>
<pre>    my $random_string = $random-&gt;string_from( 'abcdefg', 10 );
</pre>
<p>Just like &quot;random_string_from&quot;: Returns a string of random octets selected from the &quot;Bag&quot; string (in this case ten octets from 'abcdefg').</p> <h3>bytes_hex</h3>
<pre>    my $random_hex = $random-&gt;bytes_hex(12);
</pre>
<p>Identical in function to &quot;random_bytes_hex&quot;.</p> <h3>bytes_base64</h3>
<pre>    my $random_base64 = $random-&gt;bytes_base64( 32, EOL =&gt; &quot;\n&quot; );
</pre>
<p>Identical in function to &quot;random_bytes_base64&quot;.</p> <h3>bytes_qp</h3>
<pre>    my $random_qp = $random-&gt;bytes_qp( 80 );
</pre>
<p>You guessed it: Identical in function to &quot;random_bytes_qp&quot;.</p> <h3>irand</h3>
<pre>    my $unsigned_long = $random-&gt;irand;
</pre>
<p>Returns a random 32-bit unsigned integer. The value will satisfy &quot;0 &lt;= x &lt;= 2**32-1&quot;. This functionality is only available through the OO interface.</p> <h3>shuffle</h3>
<pre>    my $aref_shuffled = $random-&gt;shuffle($aref);
</pre>
<p>Shuffles the contents of a reference to an array in sitiu, and returns the same reference.</p>
<p>List::Util, which ships with Perl, includes &quot;shuffle&quot; function. But that function is flawed in two ways. First, from a cryptographic standpoint, it uses Perl's &quot;rand&quot;, which is not a CSPRNG, and therefore is inadequate.</p>
<p>Second, because Perl's rand has an internal state of just 32 bits, it cannot possibly generate all permutations of arrays containing 13 or more elements.</p>
<p>This module's &quot;shuffle&quot; uses a CSPRNG, and also benefits from large seeds and a huge internal state. ISAAC can be seeded with up to 8192 bits, yielding 2^8192 possible initial states, and 2^8288 possible internal states. A seed of 8192 bits will assure that for arrays of up to 966 elements every permutation is accessible.</p> <h2>CONFIGURATION</h2>
<p>Bytes::Random::Secure's interface tries to <i>keep it simple</i>. There is generally nothing to configure. This design, eliminates much of the potential for diminishing the quality of the random byte stream through misconfiguration. The ISAAC algorithm is used as our factory, seeded with a strong source.</p>
<p>There may be times when the default seed characteristics carry too heavy a burden on system resources. The default seed for the functions interface is 256 bits of entropy taken from /dev/random (a blocking source on many systems), or via API calls on Windows. The default seed size for the OO interface is also 256 bits. If /dev/random should become depleted at the time that this module attempts to seed the ISAAC generator, there could be delay while additional system entropy is generated. If this is a problem, it is possible to override the default seeding characteristics using the OO interface instead of the functions interface. However, under most circumstances, this capability may be safely ignored.</p>
<p>Beginning with Bytes::Random::Secure version 0.20, Crypt::Random::Seed provides our strong seed (previously it was Crypt::Random::Source). This module gives us excellent &quot;strong source&quot; failsafe behavior, while keeping the non-core dependencies to a bare minimum. Best of all, it performs well across a wide variety of platforms, and is compatible with Perl versions back through 5.6.0.</p>
<p>And as mentioned earlier in this document, there may be circumstances where the performance of the operating system's strong random source is prohibitive from using the module's default seeding configuration. Use the OO interface instead, and read the documentation for Crypt::Random::Seed to learn what options are available.</p>
<p>Prior to version 0.20, a heavy dependency chain was required for reliably and securely seeding the ISAAC generator. Earlier versions required Crypt::Random::Source, which in turn required Any::Moose. Thanks to Dana Jacobsen's new Crypt::Random::Seed module, this situation has been resolved. So if you're looking for a secure random bytes solution that &quot;just works&quot; portably, and on Perl versions as far back as 5.6.0, you've come to the right place. Users of older versions of this module are encouraged to update to version 0.20 or higher to benefit from the improved user interface and lighter dependency chain.</p> <h3>OPTIONAL (RECOMMENDED) DEPENDENCY</h3>
<p>If performance is a consideration, you may also install Math::Random::ISAAC::XS. Bytes::Random::Secure's random number generator uses Math::Random::ISAAC. That module implements the ISAAC algorithm in pure Perl. However, if you install Math::Random::ISAAC::XS, you get the same algorithm implemented in C/XS, which will provide better performance. If you need to produce your random bytes more quickly, simply installing Math::Random::ISAAC::XS will result in it automatically being used, and a pretty good performance improvement will coincide.</p> <h2>CAVEATS</h2> <h3>FORK AND THREAD SAFETY</h3>
<p>When programming for parallel computation, avoid the &quot;functions&quot; interface <b>do</b> use the Object Oriented interface, and create a unique &quot;Bytes::Random::Secure&quot; object within each process or thread. Bytes::Random::Secure uses a CSPRNG, and sharing the same RNG between threads or processes will share the same seed and the same starting point. This is probably not what one would want to do. By instantiating the B::R::S object after forking or creating threads, a unique randomness stream will be created per thread or process.</p> <h3>STRONG RANDOMNESS</h3>
<p>It's easy to generate weak pseudo-random bytes. It's also easy to think you're generating strong pseudo-random bytes when really you're not. And it's hard to test for pseudo-random cryptographic acceptable quality. There are many high quality random number generators that are suitable for statistical purposes, but not necessarily up to the rigors of cryptographic use.</p>
<p>Assuring strong (ie, secure) random bytes in a way that works across a wide variety of platforms is also challenging. A primary goal for this module is to provide cryptographically secure pseudo-random bytes. A secondary goal is to provide a simple user experience (thus reducing the propensity for getting it wrong). A tertiary goal is to minimize the dependencies required to achieve the primary and secondary goals, to the extent that is practical.</p> <h3>ISAAC</h3>
<p>The ISAAC algorithm is considered to be a cryptographically strong pseudo-random number generator. There are 1.0e2466 initial states. The best known attack for discovering initial state would theoretically take a complexity of approximately 4.67e1240, which has no practical impact on ISAAC's security. Cycles are guaranteed to have a minimum length of 2**40, with an average cycle of 2**8295. Because there is no practical attack capable of discovering initial state, and because the average cycle is so long, it's generally unnecessary to re-seed a running application. The results are uniformly distributed, unbiased, and unpredictable unless the seed is known.</p>
<p>To confirm the quality of the CSPRNG, this module's test suite implements the FIPS-140-1 &lt;http://csrc.nist.gov/publications/fips/fips1401.htm&gt; tests for strong random number generators. See the comments in &quot;t/27-fips140-1.t&quot; for details.</p> <h3>DEPENDENCIES</h3>
<p>To keep the dependencies as light as possible this module uses some ideas from Math::Random::Secure. That module is an excellent resource, but implements a broader range of functionality than is needed here. So we just borrowed from it.</p>
<p>The primary source of random data in this module comes from the excellent Math::Random::ISAAC. To be useful and secure, even Math::Random::ISAAC needs a cryptographically sound seed, which we derive from Crypt::Random::Seed. There are no known weaknesses in the ISAAC algorithm. And Crypt::Random::Seed does a very good job of preventing fall-back to weak seed sources.</p>
<p>This module requires Perl 5.6 or newer. The module also uses a number of core modules, some of which require newer versions than those contemporary with 5.6. Unicode support in &quot;random_string_from&quot; is best with Perl 5.8.9 or newer. See the INSTALLATION section in this document for details.</p>
<p>If Test::Warn is installed, test coverage is 100%. For those who don't want to bother installing Test::Warn, you can just take our word for it. It's an optional installation dependency.</p> <h3>BLOCKING ENTROPY SOURCE</h3>
<p>It is possible (and has been seen in testing) that the system's random entropy source might not have enough entropy in reserve to generate the seed requested by this module without blocking. If you suspect that you're a victim of blocking from reads on &quot;/dev/random&quot;, one option is to manipulate the random seed configuration by using the object oriented interface.</p>
<p>This module seeds as lazily as possible so that using the module, and even instantiating a Bytes::Random::Secure object will not trigger reads from &quot;/dev/random&quot;. Only the first time the object is used to deliver random bytes will the RNG be seeded. Long-running scripts may prefer to force early seeding as close to start-up time as possible, rather than allowing it to happen later in a program's run-time. This can be achieved simply by invoking any of the functions or methods that return a random byte. As soon as a random byte is requested for the first time, the CSPRNG will be seeded.</p> <h3>UNICODE SUPPORT</h3>
<p>The &quot;random_string_from&quot; function, and &quot;string_from&quot; method permit the user to pass a &quot;bag&quot; (or source) string containing Unicode characters. For any modern Perl version, this will work just as you would hope. But some versions of Perl older than 5.8.9 exhibited varying degrees of bugginess in their handling of Unicode. If you're depending on the Unicode features of this module while using Perl versions older than 5.8.9 be sure to test thoroughly, and don't be surprised when the outcome isn't as expected. ...this is to be expected. Upgrade.</p>
<p>No other functions or methods in this module get anywhere near Perl's Unicode features. So as long as you're not passing Unicode source strings to &quot;random_string_from&quot;, you have nothing to worry about, even if you're using Perl 5.6.0.</p> <h3>MODULO BIAS</h3>
<p>Care is taken so that there is no modulo bias in the randomness returned either by &quot;random_bytes&quot; or its siblings, nor by &quot;random_string_from&quot;. As a matter if fact, this is exactly <i>why</i> the &quot;random_string_from&quot; function is useful. However, the algorithm to eliminate modulo bias can impact the performance of the &quot;random_string_from&quot; function. Any time the length of the bag string is significantly less than the nearest greater or equal factor of 2**32, performance will degrade. Unfortunately there is no known algorithm that improves upon this situation. Fortunately, for sanely sized strings, it's a minor issue. To put it in perspective, even in the case of passing a &quot;bag&quot; string of length 2**31 (which is huge), the expected time to return random bytes will only double. Given that the entire Unicode range is just over a million possible code-points, it seems unlikely that the normal use case would ever have to be concerned with the performance of the &quot;random_string_from&quot; function.</p> <h2>INSTALLATION</h2>
<p>This module should install without any fuss on modern versions of Perl. For older Perl versions (particularly 5.6 and early 5.8.x's), it may be necessary to update your CPAN installer to a more modern version before installing this this module.</p>
<p>Another alternative for those with old Perl versions who don't want to update their CPAN installer (You must know you're crazy, right?): Review &quot;Makefile.PL&quot; and assure that you've got the dependencies listed under &quot;PREREQ_PM&quot; and &quot;BUILD_REQUIRES&quot;, in at least the minimum versions specified. Then proceed as usual.</p>
<p>This module only has two non-Core dependencies. But it does expect that some of the Core dependencies are newer than those supplied with 5.6 or early 5.8's. If you keep your CPAN installer up-to-date, you shouldn't have to think about this, as it will usually just &quot;do the right thing&quot;, pulling in newer dependency versions as directed by the module's META files.</p>
<p>Test coverage for Bytes::Random::Secure is 100% (per Devel::Cover) on any system that has Test::Warn installed. But to keep the module light-weight, Test::Warn is not dragged in by default at installation time.</p> <h2>SEE ALSO</h2>
<p>Math::Random::Secure and Crypt::Random provide strong CSPRINGs and even more configuration options, but come with hefty toolchains.</p>
<p>Bytes::Random::Secure::Tiny is a stand-alone adaptation of Bytes::Random::Secure with no dependencies. It will, however, detect if Math::Random::ISAAC, Math::Random::ISAAC::XS, and Crypt::Random::Seed are installed on the target system, and if they are, it quietly upgrades to using them.</p> <h2>AUTHOR</h2>
<p>David Oswald &quot;&lt;davido [at] cpan (dot) org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-bytes-random-secure at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Bytes-Random-Secure&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Bytes::Random::Secure
</pre>
<p>You can also look for information at:</p>
<ul> <li>Github Repo: &lt;https://github.com/daoswald/Bytes-Random-Secure&gt;</li> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Bytes-Random-Secure&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Bytes-Random-Secure&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Bytes-Random-Secure&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Bytes-Random-Secure/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Dana Jacobsen ( <i>&lt;dana@acm.org&gt;</i> ) for his work that led to Crypt::Random::Seed, thereby significantly reducing the dependencies while improving the portability and backward compatibility of this module. Also for providing a patch to this module that greatly improved the performance of &quot;random_bytes&quot;.</p>
<p>Dana Jacosen also provided extensive input, code reviews, and testing that helped to guide the direction this module has taken. The code for the FIPS-140-1 tests was taken directly from Crypt::Random::TESHA2. Thanks!</p>
<p>Bytes::Random for implementing a nice, simple interface that this module patterns itself after.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 David Oswald.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
