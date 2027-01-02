---
title: "Session::Token(3)"
name: "session-token"
section: "3"
letter: "s"
url: "/docs/linux/man/3-session-token/"
description: "Session::Token – Secure, efficient, simple random session token generation"
---

<p>Session::Token – Secure, efficient, simple random session token generation</p> <h2>SYNOPSIS</h2>
<h3>Simple 128-bit session token</h3><pre><code>    my $token = Session::Token-&gt;new-&gt;get;
    ## 74da9DABOqgoipxqQDdygw</code></pre><h3>Keep generator around</h3><pre><code>    my $generator = Session::Token-&gt;new;
    my $token = $generator-&gt;get;
    ## bu4EXqWt5nEeDjTAZcbTKY
    my $token2 = $generator-&gt;get;
    ## 4Vez56Zc7el5Ggx4PoXCNL</code></pre><h3>Custom minimum entropy in bits</h3><pre><code>    my $token = Session::Token-&gt;new(entropy =&gt; 256)-&gt;get;
    ## WdLiluxxZVkPUHsoqnfcQ1YpARuj9Z7or3COA4HNNAv</code></pre><h3>Custom alphabet and length</h3><pre><code>    my $token = Session::Token-&gt;new(alphabet =&gt; 'ACGT', length =&gt; 100_000_000)-&gt;get;
    ## AGTACTTAGCAATCAGCTGGTTCATGGTTGCCCCCATAG...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a secure, efficient, and simple interface for creating session tokens, password reset codes, temporary passwords, random identifiers, and anything else you can think of.</p>
<p>When a Session::Token object is created, 1024 bytes are read from &quot;/dev/urandom&quot; (Linux, Solaris, most BSDs), &quot;/dev/arandom&quot; (some older BSDs), or Crypt::Random::Source::Strong::Win32 (Windows). These bytes are used to seed the ISAAC-32 &lt;http://www.burtleburtle.net/bob/rand/isaacafa.html&gt; pseudo random number generator.</p>
<p>Once a generator is created, you can repeatedly call the &quot;get&quot; method on the generator object and it will return a new token each time.</p>
<p><b>IMPORTANT</b>: If your application calls &quot;fork&quot;, make sure that any generators are re-created in one of the processes after the fork since forking will duplicate the generator state and both parent and child processes will go on to produce identical tokens (just like perl's rand after it is seeded).</p>
<p>After the generator context is created, no system calls are used to generate tokens. This is one way that Session::Token helps with efficiency. However, this is only important for certain use cases (generally not web sessions).</p>
<p>ISAAC is a cryptographically secure PRNG that improves on the well-known RC4 algorithm in some important areas. For instance, it doesn't have short cycles or initial bias like RC4 does. A theoretical shortest possible cycle in ISAAC is &quot;2**40&quot;, although no cycles this short have ever been found (and probably don't exist at all). On average, ISAAC cycles are &quot;2**8295&quot;.</p> <h2>GENERATORS AND URANDOM</h2>
<p>Developers must choose whether a single token generator will be kept around and used to generate all tokens, or if a new Session::Token object will be created every time a token is needed. As mentioned above, this module accesses urandom in its constructor for seeding purposes, but not subsequently while generating tokens.</p>
<p>Generally speaking the generator should be kept around and re-used. Probably the most important reason for this is that generating a new token from an existing generator cannot fail due to a full file-descriptor table. Creating a new Session::Token object for every token can fail because, as described above, the constructor needs to open &quot;/dev/urandom&quot; and this will not succeed if all allotted descriptors are in use, or if the read is interrupted by a signal. In these events a perl exception will be thrown.</p>
<p>Programs that re-use a generator are more likely to be portable to &quot;chroot&quot;ed environments where &quot;/dev/urandom&quot; may not be present. Finally, accessing urandom frequently is inefficient because it requires making system calls and because (at least on linux) reading from urandom acquires a system-wide kernel lock.</p>
<p>On the other hand, re-using a generator may be undesirable because servers are typically started immediately after a system reboot and the kernel's randomness pool might be poorly seeded at that point. Similarly, when starting a virtual machine a previously used entropy pool state may be restored. In these cases all subsequently generated tokens will be derived from a weak/predictable seed. For this reason, you might choose to defer creating the generator until the first request actually comes in, periodically re-create the generator object, and/or manually handle seeding in some other way.</p>
<p>Programs that assume opening &quot;/dev/urandom&quot; will always succeed can return session tokens based only on the contents of nulled or uninitialised memory. This is not the case with Session::Token since its constructor will always throw an exception if it can't seed itself. Some modern systems provide system calls with fewer failure modes (ie `<b>getentropy</b>(2)` on OpenBSD and `<b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2)` on linux). Future versions of Session::Token will likely use these system calls when available.</p> <h2>CUSTOM ALPHABETS</h2>
<p>Being able to choose exactly which characters appear in your token is sometimes useful. This set of characters is called the <i>alphabet</i>. <b>The default alphabet size is 62 characters: uppercase letters, lowercase letters, and digits</b> (&quot;a-zA-Z0-9&quot;).</p>
<p>For some purposes, base-62 is a sweet spot. It is more compact than hexadecimal encoding which helps with efficiency because session tokens are usually transferred over the network many times during a session (often uncompressed in HTTP headers).</p>
<p>Also, base-62 tokens don't use &quot;wacky&quot; characters like base-64 encodings do. These characters sometimes cause encoding/escaping problems (ie when embedded in URLs) and are annoying because often you can't select tokens by double-clicking on them.</p>
<p>Although the default is base-62, there are all kinds of reasons for using another alphabet. One example is if your users are reading tokens from a print-out or SMS or whatever, you may choose to omit characters like &quot;o&quot;, &quot;O&quot;, and 0 that can easily be confused.</p>
<p>To set a custom alphabet, just pass in either a string or an array of characters to the &quot;alphabet&quot; parameter of the constructor:</p>

<pre>    Session::Token-&gt;new(alphabet =&gt; '01')-&gt;get;
    Session::Token-&gt;new(alphabet =&gt; ['0', '1'])-&gt;get; # same thing
    Session::Token-&gt;new(alphabet =&gt; ['a'..'z'])-&gt;get; # character range
</pre>
<p>Constructor args can be a hash-ref too:</p>

<pre>    Session::Token-&gt;new({ alphabet =&gt; ['a'..'z'] })-&gt;get;
</pre> <h2>ENTROPY</h2>
<p>There are two ways to specify the length of tokens. The most primitive is in terms of characters:</p>

<pre>    print Session::Token-&gt;new(length =&gt; 5)-&gt;get;
    ## -&gt; wpLH4
</pre>
<p>But the primary way is to specify their minimum entropy in terms of bits:</p>

<pre>    print Session::Token-&gt;new(entropy =&gt; 24)-&gt;get;
    ## -&gt; Fo5SX
</pre>
<p>In the above example, the resulting token contains at least 24 bits of entropy. Given the default base-62 alphabet, we can compute the exact entropy of a 5 character token as follows:</p>

<pre>    $ perl -E 'say 5 * log(62)/log(2)'
    29.7709815519344
</pre>
<p>So these tokens have about 29.8 bits of entropy. Note that if we removed one character from this token, it would bring it below our desired 24 bits of entropy:</p>

<pre>    $ perl -E 'say 4 * log(62)/log(2)'
    23.8167852415475
</pre>
<p><b>The default minimum entropy is 128 bits.</b> Default tokens are 22 characters long and therefore have about 131 bits of entropy:</p>

<pre>    $ perl -E 'say 22 * log(62)/log(2)'
    130.992318828511
</pre>
<p>An interesting observation is that in base-64 representation, 128-bit minimum tokens also require 22 characters and that these tokens contain only 1 more bit of entropy.</p>
<p>Another Session::Token design criterion is that all tokens should be the same length. The default token length is 22 characters and the tokens are always exactly 22 characters (no more, no less). Instead of tokens that are exactly &quot;N&quot; characters, some libraries that use arbitrary precision arithmetic end up creating tokens of <i>at most</i> &quot;N&quot; characters.</p>
<p>A fixed token length is nice because it makes writing matching regular expressions easier, simplifies storage (you never have to store length), causes various log files and things to line up neatly on your screen, and ensures that encrypted tokens won't leak token entropy due to length (see &quot;VARIABLE LENGTH TOKENS&quot;).</p>
<p>In summary, the default token length of exactly 22 characters is a consequence of these decisions: base-62 representation, 128 bit minimum token entropy, and fixed token length.</p> <h2>MOD BIAS</h2>
<p>Some token generation libraries that implement custom alphabets will generate a random value, compute its modulus over the size of an alphabet, and then use this modulus to index into the alphabet to determine an output character.</p>
<p>Assume we have a uniform random number source that generates values in the set &quot;[0,1,2,3]&quot; (most PRNGs provide sequences of bits, in other words power-of-2 size sets) and wish to use the alphabet &quot;abc&quot;.</p>
<p>If we use the naïve modulus algorithm described above then 0 maps to &quot;a&quot;, 1 maps to &quot;b&quot;, 2 maps to &quot;c&quot;, and 3 <i>also</i> maps to &quot;a&quot;. This results in the following biased distribution for each character in the token:</p>

<pre>    P(a) = 2/4 = 1/2
    P(b) = 1/4
    P(c) = 1/4
</pre>
<p>Of course in an unbiased distribution, each character would have the same chance:</p>

<pre>    P(a) = 1/3
    P(b) = 1/3
    P(c) = 1/3
</pre>
<p>Bias is undesirable because certain tokens are obvious starting points when token guessing and certain other tokens are very unlikely. Tokens that are unbiased are equally likely and therefore there is no obvious starting point with them.</p>
<p>Session::Token provides unbiased tokens regardless of the size of your alphabet (though see the &quot;INTRODUCING BIAS&quot; section for a mis-use warning). It does this in the same way that you might simulate producing unbiased random numbers from 1 to 5 given an unbiased 6-sided die: Re-roll every time a 6 comes up.</p>
<p>In the above example, Session::Token eliminates bias by only using values of 0, 1, and 2 (the &quot;t/no-mod-bias.t&quot; test contains some more notes on this topic).</p>
<p>Note that mod bias can be made arbitrarily small by increasing the amount of data consumed from a random number generator (provided that arbitrary precision modulus is available). Because this module fundamentally avoids mod bias, it can use each of the 4 bytes from an ISAAC-32 word for a separate character (excepting &quot;re-rolls&quot;).</p> <h2>EFFICIENCY OF RE-ROLLING</h2>
<p>Throwing away a portion of random data in order to avoid mod bias is slightly inefficient. How many bytes from ISAAC do we expect to consume for every character in the token? It depends on the size of the alphabet.</p>
<p>Session::Token masks off each byte using the smallest power of two greater than or equal to the alphabet size minus one so the probability that any particular byte can be used is:</p>

<pre>    P = alphabet_size / next_power_of_two(alphabet_size)
</pre>
<p>For example, with the default base-62 alphabet &quot;P&quot; is &quot;62/64&quot;.</p>
<p>In order to find the average number of bytes consumed for each character, calculate the expected value &quot;E&quot;. There is a probability &quot;P&quot; that the first byte will be used and therefore only one byte will be consumed, and a probability &quot;1 - P&quot; that &quot;1 + E&quot; bytes will be consumed:</p>

<pre>    E = P*1 + (1 - P)*(1 + E)
    E = P + 1 + E - P - P*E
    0 = 1 - P*E
    P*E = 1
    E = 1/P
</pre>
<p>So for the default base-62 alphabet, the average number of bytes consumed for each character in a token is:</p>

<pre>    E = 1/(62/64) = 64/62 ≅ 1.0323
</pre>
<p>Because of the next power of two masking optimisation described above, &quot;E&quot; will always be less than 2. In the worst case scenario of an alphabet with 129 characters, &quot;E&quot; is roughly 1.9845.</p>
<p>This minor inefficiency isn't an issue because the ISAAC implementation used is quite fast and this module is very thrifty in how it uses ISAAC's output.</p> <h2>INTRODUCING BIAS</h2>
<p>If your alphabet contains the same character two or more times, this character will be more biased than a character that only occurs once. You should be careful that your alphabets don't repeat in this way if you are trying to create random session tokens.</p>
<p>However, if you wish to introduce bias this library doesn't try to stop you. (Maybe it should print a warning?)</p>

<pre>    Session::Token-&gt;new(alphabet =&gt; '0000001', length =&gt; 5000)-&gt;get; # don't do this
    ## -&gt; 0000000000010000000110000000000000000000000100...
</pre>
<p>Due to a limitation discussed below, alphabets larger than 256 aren't currently supported so your bias can't get very granular.</p>
<p>Aside: If you have a constant-biased output stream like the above example produces then you can re-construct an un-biased bit sequence with the von neumann algorithm. This works by comparing pairs of bits. If the pair consists of identical bits, it is discarded. Otherwise the order of the different bits is used to determine an output bit, ie 00 and 11 are discarded but 01 and 10 are mapped to output bits of 0 and 1 respectively. This only works if the bias in each bit is constant (like all characters in a Session::Token are).</p> <h2>ALPHABET SIZE LIMITATION</h2>
<p>Due to a limitation in this module's code, alphabets can't be larger than 256 characters. Everywhere the above manual says &quot;characters&quot; it actually means bytes. This isn't a Unicode limitation per se, just the maximum size of the alphabet. If you like, you can map tokens onto new alphabets as long as they aren't more than 256 characters long. Here is how to generate a 128-bit minimum entropy token using the lowercase greek alphabet (note that both forms of lowercase sigma are included which may not be desirable):</p>

<pre>    use utf8;
    my $token = Session::Token-&gt;new(alphabet =&gt; [map {chr} 0..25])-&gt;get;
    $token = join '', map {chr} map {ord($_) + ord('α')} split //, $token;
    # ρφνδαπξδββφδοςλχτμγσψδψζειετ
</pre>
<p>Here's an interesting way to generate a uniform random integer between 0 to 999 inclusive:</p>

<pre>    0 + Session::Token-&gt;new(alphabet =&gt; ['0'..'9'], length =&gt; 3)-&gt;get
</pre>
<p>If you wanted to natively support high code points, there is no point in hard-coding a limitation on the size of Unicode or even the (higher) limitation of perl characters. Instead, arbitrary precision &quot;characters&quot; should be supported with bigint. Here's an example of something similar in lisp: isaac.lisp &lt;http://hcsw.org/downloads/isaac.lisp&gt;.</p>
<p>This module is not however designed to be the ultimate random number generator and at this time I think changing the design as described above would interfere with its goal of being secure, efficient, and simple.</p> <h2>TOKEN TEMPLATES</h2>
<p>String::Random has a method called &quot;randpattern&quot; where you provide a pattern that serves as a template when creating the token. You define the meaning of 1 or more template characters and each one that occurs in the pattern is replaced by a random character from a corresponding alphabet.</p>
<p>Andrew Beverley requested this feature for Session::Token and I suggested approximately the following:</p>

<pre>    use Session::Token;
    sub token_template {
      my (%m) = @_;
      %m = map { $_ =&gt; Session::Token-&gt;new(alphabet =&gt; $m{$_}, length =&gt; 1) } keys %m;
      return sub {
        my $v = shift;
        $v =~ s/(.)/exists $m{$1} ? $m{$1}-&gt;get : $1/eg;
        return $v;
      };
    }
</pre>
<p>In order to use &quot;token_template&quot; you should pass it key-vaue pairs of the different token characters and the alphabets they represent. It will return a sub that should be passed the template pattern and it will return the resulting random tokens.</p>
<p>For example, here is how to create UUID version 4 &lt;https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_4_.28random.29&gt; tokens:</p>

<pre>    sub uuid_v4_generator {
      my $t = token_template(
            x =&gt; [ 0..9, 'a'..'f' ],
            y =&gt; [ 8, 9, 'a', 'b' ],
          );
      return sub {
        return $t-&gt;('xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx');
      }
    }
</pre>
<p>&quot;uuid_v4_generator&quot; returns a generator function that will return tokens of the following form:</p>

<pre>    1b782499-9913-4726-a80a-25e7b2221a7c
    90f85a64-d826-43bf-98e7-94ba87406bfb
    b8b73175-3cce-4861-b43b-3dec5ed5d641
    3afb64ab-6de3-4647-bbff-eb94dfa7d4b0
    447d2001-2aec-4d32-9910-8c289ae34c48
</pre>
<p>Note that characters in the pattern which don't have template characters defined (&quot;-&quot; and 4 in the above example) are passed through to the output token.</p> <h2>SEEDING</h2>
<p>This module is designed to always seed itself from your kernel's secure random number source. You should never need to seed it yourself.</p>
<p>However if you know what you're doing you can pass in a custom seed as a 1024 byte long string. For example, here is how to create a &quot;null seeded&quot; generator:</p>

<pre>    my $gen = Session::Token(seed =&gt; &quot;\x00&quot; x 1024);
</pre>
<p>This is done in the test-suite to compare against Jenkins' reference ISAAC output, but obviously don't do this in regular applications because the generated tokens will be the same every time your program is run.</p>
<p>One valid reason for manually seeding is if you have some reason to believe that there isn't enough entropy in your kernel's randomness pool and therefore you don't trust &quot;/dev/urandom&quot;. In this case you should acquire your own seed data from somewhere trustworthy (maybe &quot;/dev/random&quot; or a previously stored trusted seed).</p> <h2>VARIABLE LENGTH TOKENS</h2>
<p>As mentioned above, all tokens produced by a Session::Token generator are the same length. If you prefer tokens of variable length, it is possible to post-process the tokens in order to achieve this so long as you keep some things in mind.</p>
<p>If you randomly truncate tokens created by Session::Token, be careful not to introduce bias. For example, if you choose the length of the token as a uniformly distributed random length between 8 and 10, then the output will be biased towards shorter token sizes. Length 8 tokens should appear less frequently than length 9 or 10 tokens because there are fewer of them.</p>
<p>Another approach is to eliminate leading characters of a given value in the same way as leading 0s are commonly eliminated from numeric representations. Although this approach doesn't introduce bias, the tokens 1 and 01 are not distinct so it does not increase token entropy given a fixed maximum token length which is the main reason for preferring variable length tokens. The ideal variable length algorithm would generate both 1 and 01 tokens (with identical frequency of course).</p>
<p>Implementing unbiased, variable-length tokens would complicate the Session::Token implementation especially since you should still be able to specify minimum entropy variable-length tokens. Minimum entropy is the primary input to Session::Token, not token length. This is the reason that the default token length of 22 isn't hard-coded anywhere in the Session::Token source code (but 128 is).</p>
<p>The final reason that Session::Token discourages variable length tokens is that they can leak token information through a side-channel. This could occur when a message is encrypted but the length of the original message can be inferred from the encrypted ciphertext.</p> <h2>BUGS</h2>
<p>Should check for biased alphabets and print warnings.</p>
<p>Would be cool if it could detect forks and warn or re-seed in the child process (without incurring &quot;getpid&quot; overhead).</p>
<p>There is currently no way to extract the seed from a Session::Token object. Note when implementing this: The saved seed must either store the current state of the ISAAC round as well as the 1024 byte &quot;randsl&quot; array or else do some kind of minimum fast forwarding in order to protect against a partially duplicated output-stream bug.</p>
<p>Doesn't work on perl 5.6 and below due to the use of &quot;:raw&quot; (thanks CPAN testers). It could probably use &quot;binmode&quot; instead, but meh.</p>
<p>On windows we use Crypt::Random::Source::Strong::Win32 which has a big dependency tree. We should instead use a slimmer module like Crypt::Random::Seed.</p> <h2>COMMAND-LINE APP</h2>
<p>There is a command-line application called App::Session::Token which is a convenience wrapper around Session::Token. You can generate session tokens by running the &quot;session-token&quot; binary:</p>

<pre>    $ echo &quot;Your password is `session-token`&quot;
    Your password is 8Yom6z4AeB1RXxCGzklJFt
</pre>
<p>It supports all the options of this module via command line parameters, and multiple session tokens can be generated with the &quot;--num&quot; (aka &quot;-n&quot;) switch. For example:</p>

<pre>    $ session-token --alphabet ABC --entropy 32 --num 5
    BACAACABCCCCAACBBBCAB
    BCBACACBBCACCBABABCBA
    ABBBCBABBACBBBCBBBCCA
    AACCBBBCCAAACBABACABC
    CCABCABBCCCAACAAACCAA
</pre> <h2>SEE ALSO</h2>
<p>The Session::Token github repo &lt;https://github.com/hoytech/Session-Token&gt;</p>
<p>App::Session::Token</p>
<p>Presentation for Toronto Perl Mongers &lt;https://www.youtube.com/watch?v=c2KZBTtrmZE?start=3705&gt;</p>
<p>There are lots of different modules for generating random data. If the characterisations of any of them below are inaccurate or out-of-date, please file a github issue and I will correct them.</p>
<p>Like this module, perl's rand() function implements a user-space PRNG seeded from &quot;/dev/urandom&quot;. However, perl's rand() is not secure. Perl doesn't specify a PRNG algorithm at all. On linux, whatever it is is seeded with a mere 4 bytes from &quot;/dev/urandom&quot;.</p>
<p>Data::Token is the first thing I saw when I looked around on CPAN. It has an inflexible and unspecified alphabet. It tries to get its source of unpredictability from UUIDs and then hashes these UUIDs with SHA-1. I think this is bad design because some standard UUID formats aren't designed to be unpredictable at all. This is acknowledged in RFC 4122 section 6: &quot;Do not assume that UUIDs are hard to guess; they should not be used as security capabilities (identifiers whose mere possession grants access).&quot; With certain UUIDs, knowing a target's MAC address or the rough time the token was issued may help you predict a reduced area of token-space to concentrate guessing attacks upon. I don't know if Data::Token uses these types of UUIDs or the potentially secure &quot;version 4&quot; UUIDs, but because this wasn't addressed in the documentation and because of an apparent misapplication of hash functions (if you really had an unpredictable UUID, there would be no need to hash), I don't feel good about using this module.</p>
<p>There are several decent random number generators like Math::Random::Secure and Crypt::URandom but they usually don't implement alphabets and some of them require you open or read from &quot;/dev/urandom&quot; for every chunk of random bytes. Note that Math::Random::Secure does prevent mod bias in its random integers and could be used to implement unbiased alphabets (slowly).</p>
<p>String::Random has a neat regexp-like language for specifying random tokens which is more flexible than alphabets. However, it uses perl's rand() and its documentation fails to discuss performance, bias, or security. See the &quot;TOKEN TEMPLATES&quot; section for a similar feature.</p>
<p>String::Urandom has alphabets, but it uses the flawed mod algorithm described above and opens &quot;/dev/urandom&quot; for every token.</p>
<p>There are other modules like Data::Random, App::Genpass, String::MkPasswd, Crypt::RandPasswd, Crypt::GeneratePassword, and Data::SimplePassword but they use insecure PRNGs such as rand() or mersenne twister, don't adequately deal with bias, and/or don't let you specify generic alphabets.</p>
<p>Bytes::Random::Secure has alphabets (aka &quot;bags&quot;), uses ISAAC, and avoids mod bias using the re-roll algorithm. It is much slower than Session::Token (even when using Math::Random::ISAAC::XS) but does support alphabets larger than 256 and might work in environments without XS.</p>
<p>Neil Bowers has conducted a 3rd party review &lt;http://neilb.org/reviews/passwords.html&gt; of various token/password generation modules including Session::Token.</p>
<p>Leo Zovic has created a Common Lisp implementation of session-token &lt;https://github.com/Inaimathi/session-token&gt;.</p> <h2>AUTHOR</h2>
<p>Doug Hoyte, &quot;&lt;doug@hcsw.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2016 Doug Hoyte.</p>
<p>This module is licensed under the same terms as perl itself.</p>
<p>ISAAC code:</p>

<pre>    By Bob Jenkins.  My random number generator, ISAAC.  Public Domain
</pre>
