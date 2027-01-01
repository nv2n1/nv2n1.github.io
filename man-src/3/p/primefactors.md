---
title: "primefactors(3)"
name: "primefactors"
section: "3"
letter: "p"
url: "/docs/linux/man/3-primefactors/"
description: "FBB::PrimeFactors – Performs the prime-number factorization of (BigInt) values"
---

<p>FBB::PrimeFactors – Performs the prime-number factorization of (BigInt) values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/primefactors&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Integral values fall into two categories: prime numbers, whose only integral divisors are their own values and 1, and composite numbers, which also have at least one other (prime number) integral divisor. All composite integral values can be factorized as the product of prime numbers. E.g., 6 can be factorized as 2 * 3; 8 can be factorized as 2 * 2 * 2. Finding these prime factors is called the prime number factorization, or `prime factorization’. When factorizing a value its prime factors may sometimes repeatedly be used as integral divisors: 8 is factorized as <i>pow(2, 3)</i>, and 36 is factorized as</p>
<pre>    36 = pow(2, 2) * pow(3, 2)
        </pre>

<p>The class <b>FBB::PrimeFactors</b> performs prime number factorizations of <i>FBB::BigInt</i> values. When factorizing a value prime numbers up to <i>sqrt(value)</i> must be available, as prime numbers up to <i>sqrt(value)</i> may be factors of <i>value</i>. Currently <i>PrimeFactors</i> uses the sieve of Eratosthenes to find these prime numbers. To find the next prime number beyond <i>lastPrime</i>, the sieve of Eratosthenes must be used repeatedly for <i>lastPrime += 2</i> until <i>lastPrime</i> is prime. Once determined, prime numbers can of course be used directly to determine the next prime number or to factorize an integral value. To accellerate prime number factorization and Eratosthenes’s sieve <b>PrimeFactors</b> saves all its computed prime numbers in either a <i>std::vector</i> or in a file. Once determined, these prime numbers may again be used when factorizing the next integral value.</p>
<p>After factorizing an integral value its prime number factors and associated powers are made available in a vector of (<i>PrimeFactors::PrimePower</i>) structs, containing the value’s sorted prime factors and associated powers.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>TYPEDEFS AND ENUMS</h2>
<dl> 
<dt>o</dt> 
<dd><b>struct PrimePower</b>: <br/> contains two fields: <pre>    struct PrimePower
    {
        BigInt prime;
        size_t power;
    };
        </pre> Here, <i>power</i> represents the number of times <i>prime</i> can be used as an integral divisor of the value that was factorized by <b>PrimeFactors</b>.</dd> 
<dt>o</dt> 
<dd><b>Factors</b>: <br/> is a synonym for <i>std::vector&lt;PrimePower</i>  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>PrimeFactors(BigIntVector &amp;primes)</b>: <br/> Prime numbers that were determined while factorizing values are collected in the <i>BigIntVector</i> that is passed as argument to this constructor.</dd> 
 
<dd>Initially the <i>BigIntVector</i> passed as argument may be empty or may contain at least two primes (which must be, respectively, 2 and 3). The prime numbers in <i>primes</i> must be sorted. The constructor does not verify whether the prime numbers are actually sorted, but if the <i>BigIntVector</i> contains primes it <i>does</i> check whether the first two prime numbers are indeed 2 and 3. An <i>FBB::Exception</i> is thrown if this condition is not met.</dd> 
 
<dd>While numbers are being factorized, new prime numbers may be added to <i>primes</i>, and <i>primes</i> can be reused by othher <i>PrimeFactors</i> objects.</dd> 
<dt>o</dt> 
<dd><b>PrimeFactors(std::string const &amp;name = &quot;~/.primes&quot;, size_t blockSize =</b> <b>1000)</b>: <br/> Prime numbers that are determined while factorizing values are collected on a stream whose name is passed as argument to this constructor. By default <i>~/.primes</i> is used. If <i>name</i> starts with `<i>~/</i>’, then this string is replaced by the user’s home directory.</dd> 
 
<dd>Primes are read from the named stream in blocks of at most <i>blockSize</i>, and new primes are flushed to this stream once <i>blockSize</i> new primes have been generated or when the <b>PrimeFactors</b> object (i.e., the last <b>PrimeFactors</b> object sharing the stream) ceases to exist.</dd> 
 
<dd>If the stream does not yet exist it is created by <b>PrimeFactors</b>. The stream may either be empty, or it must contain sorted and white-space delimited prime numbers (inserted as hexadecimal <i>BigInt</i> values). The first two primes on this file must be, respectively, 2 and 3. The constructor does not verify whether the prime numbers are actually sorted, but if the stream contains primes it <i>does</i> check whether the first two prime numbers are indeed 2 and 3. An <i>FBB::Exception</i> is thrown if this condition is not met.</dd> 
 
<dd>While numbers are being factorized, new prime numbers may be added to the stream, and the stream can be reused by other <i>PrimeFactors</i> objects.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p>
<p><b>FBB::PrimeFactor</b> objects created using the copy constructor or receiving their values using the copy assignment operator share the prime numbers storage device (the <i>BigIntVector</i> or the stream containing the primes) with their source objects.</p> <h2>MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>Factors const &amp;factorize(BigInt const &amp;value)</b>: <br/> The prime factors of <i>value</i> are determined and returned in the <i>PrimeFactors::Factors</i> vectors. While the prime factors of <i>value</i> are determined new prime numbers may be added to the <i>BigIntVector</i> or to the stream that is passed to the <b>PrimeFactors</b> object. The elements of <i>PrimeFactors::Factors</i> are sorted by their prime numbers. The first element contains the value’s smallest prime number factor.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/primefactors&gt;
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    PrimeFactors pf1(&quot;/tmp/primes&quot;);
    PrimeFactors::Factors const *factors = &amp;pf1.factorize(stoull(argv[1]));
    cout &lt;&lt; &quot;Using /tmp/primes:\n&quot;;
    for (auto &amp;factor: *factors)
        cout &lt;&lt; factor.prime &lt;&lt; &quot;**&quot; &lt;&lt; factor.power &lt;&lt; ’ ’;
    vector&lt;BigInt&gt; primes;
    PrimeFactors pf2(primes);
    factors = &amp;pf2.factorize(stoull(argv[1]));
    cout &lt;&lt; &quot;\n&quot;
            &quot;Using BigIntVector:\n&quot;;
    for (auto &amp;factor: *factors)
        cout &lt;&lt; factor.prime &lt;&lt; &quot;**&quot; &lt;&lt; factor.power &lt;&lt; ’ ’;
    cout &lt;&lt; &quot;\n&quot;
            &quot;Collected primes: &quot;;
    for (auto &amp;prime: primes)
        cout &lt;&lt; prime &lt;&lt; ’ ’;
    cout &lt;&lt; ’\n’;
}
</pre>

<p>If this program is run with argument 1950 it produces the following output:</p>
<pre>    Using /tmp/primes:
    2**1 3**1 5**2 13**1
    Using BigIntVector:
    2**1 3**1 5**2 13**1
    Collected primes: 2 3 5 7 11 13
        </pre>
 <h2>FILES</h2>
<p><i>bobcat/primefactors</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-bigint/">bigint</a></b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
