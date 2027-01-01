---
title: "diffiehellman(3)"
name: "diffiehellman"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffiehellman/"
description: "FBB::DiffieHellman – Diffie-Hellman PKI, computing shared keys"
---

<p>FBB::DiffieHellman – Diffie-Hellman PKI, computing shared keys</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/diffiehellman&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p>The class <b>FBB::DiffieHellman</b> computes shared keys (shared secrets) using the Diffie-Hellman (1976) algorithm. The Diffie-Hellman algorithm uses public and private information, providing a public key infrastructure (PKI). The public information consists of a <i>prime</i> (e.g., a prime number consisting of 1024 bits), a <i>generator</i> (for which the value 5 is commonly used), and (using <i>**</i> to represent the power operator on integral values) the value <i>generator ** private mod prime</i>, where <i>private</i> is a randomly selected large number, which is the private information.</p>
<p>The Diffie-Hellman algorithm is commonly used to compute a shared key which can be used to encrypt information sent between two parties. One party, which in this man-page is called the <i>initiator</i>, computes the prime and defines the generator. The prime is computed by <b>FBB::DiffieHellman</b>’s first constructor, while the generator is passed to this constructor as one of its arguments. For the generator the value 5 is often used.</p>
<p>Next the initiator passes its public information, consisting of the prime, the generator, and the value <i>pow(generator, private) mod prime</i> to the other party, which in this man-page is called the <i>peer</i>. The public information is written in binairy, big-endian form to file using the member <i>save</i>. The initiator may optionally save the private information to a separate file as well.</p>
<p>The peer thereupon receives the initiator’s public information. The initialor’s public information is read by a <b>FBB::DiffieHellman</b> constructor either expecting the name of a file or a <i>std::istream</i> containining the initiator’s public information.</p>
<p>Having obtained the prime and generator, the peer’s public (and, optionally, private information) is saved by also calling <i>save</i>. This results, among other things, in the value <i>pow(generator, private) mod prime</i>, but now using the peer’s private information.</p>
<p>At this point the peer is already able to compute the shared key. The key is returned by calling the <i>key</i> member, which returns the shared key as a series of bytes stored in a <i>std::string</i>.</p>
<p>Before the initiator can compute the shared key the peer’s <i>generator ** private mod prime</i> value must be available. The peer sends the saved public data to the initiator. The initiator then passes the peer’s public data either by file name or by <i>std::istream</i> to the <i>key</i> member, returning the shared key.</p>
<p><b>Perfect Forward Secrecy and Ephemeral Diffie Hellman</b></p>
<p>If the initiator and peer decide not to save their private information <i>Perfect Forward Secrecy</i> and <i>Ephemeral Diffie Hellman</i> may be obtained. Here, the procedure is applied as follows:</p>
<dl> 
<dt>o</dt> 
<dd>Initiator and peer have agreed upon and securely exchanged a long-lasting common secret, which may be used in combination with, e.g., symmetric encryption methods.</dd> 
<dt>o</dt> 
<dd>Applying the abovementioned procedure, the private information is never saved on file. Consequently, the shared key, once computed, cannot be reconstructed anymore.</dd> 
<dt>o</dt> 
<dd>The value <i>generator ** private mod prime</i> is not sent to either peer or initiator `in the clear’, but encrypted using the long-lasting common secret. As the current implementation saves all public information on file, it’s probably easiest to encrypt the file containing the public information.</dd> 
<dt>o</dt> 
<dd>The recipients, having received the other party’s encrypted public information, decrypt it using the long-lasting shared secret and compute the the shared key.</dd> 
<dt>o</dt> 
<dd>As the secret information is not kept, the shared key cannot be reconstructed, while a Man-In-The-Middle attack is prevented by only exchanging encrypted public information.</dd> 
<dt>o</dt> 
<dd>The shared key can now be used to encrypt a communication session  </dd>
</dl>
<p><b>Document encryption using Diffie Hellman</b></p>
<p>As with PKI in general, the Diffie Hellman key exchange method itself is not normally used for encrypting documents. Instead, it is usually used to exchange the key that is used for symmetric encryption methods like 3DES and CBC. These symmetric encryption methods are available through, e.g., Bobcats’ <i>EncryptBuf, DecryptBuf,</i> and <i>ISymCryptStream</i> classes.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>DiffieHellman(size_t primeLength = 1024, size_t generator = 5,</b> <b>bool progress = false)</b>: <br/> This constructor computes a prime of the specified length, and initializes the public information with the indicated generator. The prime length must at least be 1024 or an <i>FBB::Exception</i> is thrown. If <i>progress</i> is <i>true</i>, the progress of the prime construction process is shown to <i>std::cout</i> by a series of dots, minuses and plusses. Generating a suitable prime may fail, resulting in an <i>FBB::Exception</i> being thrown. Unless the generator is specified as 2 or 5 the warning <i>cannot check the validity of generator ...</i> is inserted into the <b>mstream</b>(3bobcat)’s <i>wmsg</i> object. A warning is also inserted if the provided generator is not a generator for the computed prime.</dd> 
 
<dd>This constructor should be called by the initiator to start the Diffie-Hellman shared key computation procedure.</dd> 
<dt>o</dt> 
<dd><b>DiffieHellman(FBB::BigInt const &amp;prime, size_t generator = 5,</b> <b>bool progress = false)</b>: <br/> Alternatively, this constructor can be used by the initiator after separately having constructed the prime to use. The prime must at least be 1024 bits long.</dd> 
<dt>o</dt> 
<dd><b>DiffieHellman(std::string const &amp;initiatorPublicFileName)</b>: <br/> This constructor should be called by the peer, after having received the initiator’s public info. It makes the initiator’s public information available to the peer, after which the peer’s public and private information can be computed.</dd> 
<dt>o</dt> 
<dd><b>DiffieHellman(std::stream &amp;initiatorPublicStream)</b>: <br/> This constructor acts like the previous constructor, expecting a <i>std::istream</i> rather than a file name. It should be called by the peer, after having received the initiator’s public info. It makes the initiator’s public information available to the peer, after which the peer’s public and private information can be computed.</dd> 
<dt>o</dt> 
<dd><b>DiffieHellman(std::string const &amp;initiatorPublicFileName, std::string</b> <b>const &amp;initiatorPrivateFileName)</b>: <br/> Unless the initiator’s <i>DiffieHellman</i> object is still available, this constructor should again be called by the initiator, to load the initiator’s public and private data.</dd> 
<dt>o</dt> 
<dd><b>DiffieHellman(std::stream &amp;initiatorPublicStream, std::stream</b> <b>&amp;initiatorPrivateStream)</b>: <br/> This constructor acts like the previous constructor, expecting <i>std::istreams</i> rather than file names. It should be called by the initiator, to load the initiator’s public and private info.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string key() const</b>: <br/> This member should be called by the peer. It returns the shared key. If the key cannot be computed, or if the key is not resistant to the small group attack (i.e., if the key equals 1, or is at least equal to the public prime value, or if <i>key ** ((prime - 1) / 2) mod prime != 1</i>), then an <i>FBB::Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>std::string key(std::string const &amp;peerPublicFileName) const</b>: <br/> This member should be called by the initiator. It skips the data referring to the prime and generator found in <i>peerPublicFileName</i> and then reads the peer’s <i>generator ** private mod prime</i> value. If this value cannot be read or if the key is not resistant to the small group attack (cf. the description of the previous <i>key</i> member) then an <i>FBB::Exception</i> is thrown. It returns the shared key.</dd> 
<dt>o</dt> 
<dd><b>std::string key(std::istream const &amp;peerPublicStream) const</b>: <br/> This member should be called by the initiator. It acts like the previous <i>key</i> member, reading the peer’s <i>generator ** private mod prime</i> value from <i>peerPublicStream</i>. It returns the shared key.</dd> 
<dt>o</dt> 
<dd><b>void save(std::string const &amp;basename)</b>: <br/> This member should be called by the initiator. It saves the public information on the file <i>’basename’.pub</i>. The information is written in binary, big-endian format, using the following organization:</dd> 
 
<dd>- the size of the prime in bytes; <br/> - the prime’s bytes; <br/> - the size of the generator in bytes; <br/> - the generator’s bytes; <br/> - the size of the public info (<i>generator ** private mod prime</i>) in bytes; <br/> - the public info’s bytes.  </dd> 
 
<dd>In addition the private information is written to the file <i>’basename’.sec</i> in binary, big-endian format, using the following organization:</dd> 
 
<dd>- the size of the private information in bytes; <br/> - the private information bytes.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>When called without arguments, the example program generates Diffie-Hellman parameters writing the initiator’s public and private information to, respectively, <i>init.pub</i> and <i>init.sec</i>.</p>
<p>When called with one argument, <i>init.pub</i> is read, and the peer’s public and private information is written to, respectively, <i>peer.pub</i> and <i>peer.sec</i>. Next, the (peer’s) shared key is written to <i>peerkey</i>.</p>
<p>When called with two arguments, <i>init.pub</i> and <i>init.sec</i> are read, as well as the peer’s public information (on the file <i>peer.pub</i>). Next, the (initiator’s) shared key is written to <i>initkey</i>.</p>
<p>The files <i>peerkey</i> and <i>initkey</i> should be identical.</p>

<pre>#include &lt;fstream&gt;
#include &lt;iostream&gt;
#include &lt;bobcat/exception&gt;
#include &lt;bobcat/diffiehellman&gt;
using namespace FBB;
using namespace std;
int main(int argc, char **argv)
try
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;1: create prime and generator, write to ’params’\n&quot;
                &quot;2: create secret and public parts, arg 2: 0 or 1,\n&quot;
                &quot;   write secret and public parts to &lt;arg 2&gt;.sec and &quot;
                                                     &quot;&lt;arg 2&gt;.pub\n&quot;
                &quot;3: create common key arg 2: 0 or 1,\n&quot;
                &quot;   0: write common0 using 0.pub, 0.sec and 1.pub\n&quot;
                &quot;   1: write common1 using 1.pub, 1.sec and 0.pub\n&quot;
                ;
        return 0;
    }
    switch (*argv[1])                       // using generator == 5
    {
        case ’1’:
        {
            ofstream out = Exception::factory&lt;ofstream&gt;(&quot;params&quot;);
            out &lt;&lt; hex &lt;&lt; DiffieHellman::prime(1024, true, true) &lt;&lt; ’\n’;
        }
        break;
        case ’2’:
        {
            char *nr = argv[2];
            if (nr == 0 || &quot;01&quot;s.find(*nr) == string::npos)
                throw Exception{} &lt;&lt; &quot;mode ’2’ needs 0 or 1 as 2nd argument&quot;;
            ifstream in = Exception::factory&lt;ifstream&gt;(&quot;params&quot;);
            BigInt prime;
            in &gt;&gt; hex &gt;&gt; prime;
            DiffieHellman dh{ prime };
            dh.save(nr);
        }
        break;
        case ’3’:
        {
            char *nr = argv[2];
            if (nr == 0 || &quot;01&quot;s.find(*nr) == string::npos)
                throw Exception{} &lt;&lt; &quot;mode ’3’ needs 0 or 1 as 2nd argument&quot;;
            DiffieHellman dh{ nr + &quot;.pub&quot;s, nr + &quot;.sec&quot;s };
            cout &lt;&lt; &quot;common key computed by &quot; &lt;&lt; nr &lt;&lt; &quot;:\n&quot; &lt;&lt;
                hex &lt;&lt; dh.key((nr[0] == ’0’ ? ’1’ : ’0’) + &quot;.pub&quot;s) &lt;&lt; ’\n’;
        }
        break;
        default:
        throw Exception{} &lt;&lt; &quot;undefined action `&quot; &lt;&lt; *argv[1] &lt;&lt;’\’’;
    }
}
catch (std::exception const &amp;exc)
{
    std::cout &lt;&lt; exc.what() &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/diffiehellman</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-bigint/">bigint</a></b>(3bobcat), <b>ecdh</b>(3bobcat), <b>isymcryptstream</b>(3bobcat), <b>osymcryptstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
