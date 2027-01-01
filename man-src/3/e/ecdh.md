---
title: "ecdh(3)"
name: "ecdh"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecdh/"
description: "FBB::ECDH – Elliptic Curve Diffie-Hellman PKI, computing shared keys"
---

<p>FBB::ECDH – Elliptic Curve Diffie-Hellman PKI, computing shared keys</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/ecdh&gt;
Linking option: -lbobcat -lcrypto</code></pre><h2>DESCRIPTION</h2>
<p>The class <b>FBB::ECDH</b> computes shared keys (shared secrets) applying elliptic keys to the Diffie-Hellman (1976) algorithm. The Diffie-Hellman algorithm uses public and private information, providing a public key infrastructure (PKI). The public information consists of an elliptic curve specification and a public key, which may be shared over insecure media.</p>
<p>The Diffie-Hellman algorithm is commonly used to compute a shared key which is then used to encrypt information sent between two parties.</p>
<p>One party, which in this man-page is called the <i>initiator</i>, specifies at construction time an elliptic curve, constructs a public and private key, and writes the public key in hexadecimal big-endian form, followed by the name of the used elliptic curve to file. The initiator’s private key is separately written to file, as the private key is required for computating the shared key. Encryption may be used when writing the private key to file.</p>
<p>Next the initiator passes the file containing the initiator’s public key and the name of the used elliptic curve to the other party, which in this man-page is called the <i>peer</i>.</p>
<p>The peer, having received the initiator’s (public key) file constructs an <b>FBB::ECDH</b> object. The peer’s <i>ECDH</i> constructor computes the peer’s public and private key, writes the peer’s public key to file, and constructs the shared key. Once the peer’s <i>ECDH</i> object has been constructed the peer can write the shared key to file. The peer’s private key may optionally also be written to file, but that’s optional, as the peer’s private key is not required for subsequent computations. Encryption may also be used when writing the peer’s private key to file.</p>
<p>The file containing the peer’s public key is then sent to the initator. The initator constructs an <i>ECDH</i> object specifying the names of the used elliptic curve, of the file containing the initiator’s private key, and the name of the file containing the peer’s public key. Once this <i>ECDH</i> object has been constructed the peer may write the shared key to file.</p>
<p>The initiator and peer’s shared keys are identical and can be used for symmetric encryption of sensitive information shared between the initiator and the peer.</p>
<p><i>FBB::Exception</i>s are thrown if the <i>ECDH</i> constructors or members cannot complete their tasks.</p>
<p><b>Perfect Forward Secrecy and Ephemeral Diffie Hellman</b></p>
<p>The initiator and peer may decide not to save their private information once they have constructed their shared keys, resulting in <i>Perfect Forward</i> <i>Secrecy</i> and <i>Ephemeral Diffie Hellman</i>. Here, this procedure is applied as follows:</p>
<dl> 
<dt>o</dt> 
<dd>Initiator and peer have agreed upon and securely exchanged a long-lasting common secret, which may be used in combination with, e.g., symmetric encryption methods.</dd> 
<dt>o</dt> 
<dd>Applying the procedure described in the previous section, the private keys are not saved on files, and the process constructing the initiator’s <i>ECDH</i> object may not terminate, but must remain active until the peer’s public key has been received. Once the initiator’s process has constructed the public key that key is encrypted using the common secret, and is then sent to the peer. Alternatively, the initiator’s private key may temporarily be stored in shared memory or may temporarily be stored encrypted on file.</dd> 
<dt>o</dt> 
<dd>The peer, having received the initiator’s public key, constructs the shared secret, encrypts the peer’s public key, and sends the encrypted public key to the initiator.</dd> 
<dt>o</dt> 
<dd>The initiator upon receipt of the peer’s public key, computes the shared key, either by continuing the temporarily suspended construction process or by retrieving the shared key from memory or file, removing the storage (memory or file) thereafter.</dd> 
<dt>o</dt> 
<dd>Since the private keys and the public keys are not stored or kept on files the shared keys cannot be reconstructed, while a Man-In-The-Middle attack is prevented by only exchanging encrypted public information.</dd> 
<dt>o</dt> 
<dd>The shared key can now be used to encrypt a communication session  </dd>
</dl>
<p><b>Document encryption using Diffie Hellman</b></p>
<p>As with PKI in general, the Diffie Hellman key exchange method itself is normally not used for encrypting documents. Instead, it is used to obtain a key that is used for symmetric encryption methods like 3DES or CBC. These symmetric encryption methods are available through, e.g., Bobcats’ <i>ISymCryptStream</i> and <i>OSymCryptStream</i> classes.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>ENUMERATIONS</h2>
<p>The class <i>ECDH</i> defines two enumerations, each having one defined value. The enumberations are used to select specific overloaded versions of the <i>ECDH</i> constructors or <i>set</i> members:</p>
<dl> 
<dt>o</dt> 
<dd>The t(enum TheInitiator) has value <i>Initiator</i> and is used to select overloaded versions meant for the initiator;</dd> 
<dt>o</dt> 
<dd>The t(enum ThePeer) has value <i>Peer</i> and is used to select overloaded versions meant for the peer.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>ECDH()</b>: <br/> The default constructor is available merely constructing a valid object. It also prepares a map of all elliptic curves predefined by <i>openSSL</i>. As all other constructors use default constructor delegation the map is also available after calling the other constructors;</dd> 
<dt>o</dt> 
<dd><b>ECDH(TheInitiator init, std::string const &amp;curveName,</b> <b>std::string const &amp;initPubFname)</b>: <br/> This constructor initializes the <i>ECDH</i> object to be used by the initiator, constructing the initiator’s private and public keys using the elliptic curve specified by <i>curveName</i> (e.g., <i>secp384r1</i>, see also <i>operator&lt;&lt;</i> below). The initiator’s public key (in big-endian hexadecimal format) and <i>curveName</i> are written to <i>initPubFname</i>;</dd> 
 
<dd>This constructor should be called by the initiator to start the Diffie-Hellman shared key computation procedure;</dd> 
<dt>o</dt> 
<dd><b>ECDH(ThePeer peer, std::string const &amp;initPubFname,</b> <b>std::string const &amp;peerPubFname)</b>: <br/> This constructor is used by the peer, having received the initiator’s public info on the file <i>initPubFname</i>. It constructs the peer’s private and public keys as well as the shared key. The peer’s public key (in big-endian hexadecimal format) is written to <i>peerPubFname</i>, which file is then be sent to the initiator;</dd> 
<dt>o</dt> 
<dd><b>ECDH(std::string const &amp;curveName, std::string const &amp;peerPubFname,</b> <b>std::string const &amp;initSecFname,</b> <b>std::string const passphrase = &quot;&quot;)</b>: <br/> Once the initiator has received the peer’s public key (in the file <i>peerPubFname</i>) this constructor constructs the initiator’s version of the shared key. Here, the initiator has previously saved the initiator’s private key to <i>initSecFname</i>, optionally using encryption. If encryption was used then the then used passphrase must also be specified when using this constructor.  </dd>
</dl>
<p>The move constructor (and move assignment operator) is available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;curve() const</b>: <br/> The used elliptic curve is returned;</dd> 
<dt>o</dt> 
<dd><b>std::string privKey() const</b>: <br/> The big-endian hex-formatted private key is returned, prefixed by a line containing <i>hex</i>;</dd> 
<dt>o</dt> 
<dd><b>void privKey(std::string const &amp;privKeyFname,</b> <b>std::string passphrase) const</b>: <br/> The private private key is encrypted using the <i>AES-256-GCM</i> encryption algorithm, using passphrase <i>passphrase</i>. It is then written to <i>privKeyFname</i>, prefixed by a line containing <i>encrypted</i>. The string <i>passphrase</i> must consist of at least five characters, and may contain multiple words;</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;pubKey() const</b>: <br/> The public key is returned as a big-endian hexadecimal string;</dd> 
<dt>o</dt> 
<dd><b>void set(TheInitiator init, std::string const &amp;curveName,</b> <b>std::string const &amp;initPubFname)</b>: <br/> This member should be called by the initiator, constructing the initiator’s private and public keys using the elliptic curve specified by <i>curveName</i>. The initiator’s public key (in big-endian hexadecimal format) and <i>curveName</i> are written to <i>initPubFname</i>. This member is automatically called by the constructor having the same parameters, but it may also explicitly called after using the default constructor;</dd> 
<dt>o</dt> 
<dd><b>void set(ThePeer peer, std::string const &amp;initPubFname,</b> <b>std::string const &amp;peerPubFname)</b>: <br/> This member should be called by the peer, having received the initiator’s public info on the file <i>initPubFname</i>. It constructs the peer’s private and public keys as well as the shared key. The peer’s public key (in big-endian hexadecimal format) is written to <i>peerPubFname</i>, which file is then be sent to the initiator. This member is automatically called by the constructor having the same parameters, but it may also explicitly called after using the default constructor;</dd> 
<dt>o</dt> 
<dd><b>void set(std::string const &amp;curveName,</b> <b>std::string const &amp;peerPubFname,</b> <b>std::string const &amp;initSecFname,</b> <b>std::string const passphrase = &quot;&quot;)</b>: <br/> This member should be called by the initiator, once the peer’s public key (in the file <i>peerPubFname</i>) has been received. It computes the initiator’s version of the shared key. When using this member the initiator has previously saved the initiator’s private key to <i>initSecFname</i>, optionally using encryption. If encryption was used then the then used passphrase must also be specified as this member’s last argument.</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;sharedKey() const</b>: <br/> This member returns the computed shared key (in big-endian hexadecimal format);</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;sharedKey(std::string const &amp;peerPubFname)</b>: <br/> Instead of using the <i>set(std::string const &amp;curveName, ...)</i> member or the <i>ECDH(std::string const &amp;curveName, ...)</i> constructor, the initiator may also merely call the <i>set(TheInitiator init, ...)</i> member or the <i>ECDH(TheInitiator init, ...)</i> constructor, suspending the process in which they are called until the file containing the peer’s public key has been received. Then, this member can be called by the constructed <i>ECDH</i> object to obtain the initiator’s shared key. The advantage of using this member is that the initiator does not have to save the initiator’s private key.  </dd>
</dl> <h2>OVERLOADED OPERATOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(ostream &amp;out, ECDH const &amp;ecdh)</b>: <br/> The (alphabetically ordered) currently available elliptic curves and their associated comment is written to <i>out</i>, one elliptic curve on a separate line.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Start the program with one of the following arguments:</p>
<dl> 
<dt>o</dt> 
<dd>curves: show the available elliptic curves on <i>cout</i>;</dd> 
<dt>o</dt> 
<dd>init: compute the initiator’s public/secret keys writing them to <i>init.pub</i> and <i>init.sec</i>;</dd> 
<dt>o</dt> 
<dd>peer: compute the peer’s public/secret keys writing them to <i>peer.pub</i> and <i>peer.sec</i>, compute the peer’s shared key (<i>peer.shared</i>);</dd> 
<dt>o</dt> 
<dd>priv: compute the initiator’s shared key (<i>init.shared</i>) after making <i>peer.pub</i> available in a separate process, using a single initiator process.</dd> 
<dt>o</dt> 
<dd>shared: compute the initiator’s shared key (<i>init.shared</i>) using a separate initiator process.  </dd>
</dl>

<pre>#include &quot;main.ih&quot;
int main(int argc, char **argv)
try
{
    if (argc == 1)
    {
        usage(path{ argv[0] }.filename().string());
        return 0;
    }
    if (&quot;curves&quot;s == argv[1])           // show supported ECDH curves.
        cout &lt;&lt; ECDH{};
    else if (&quot;init&quot;s == argv[1])        // initiator key construction
    {
                                        // write the file containing
                                        // the curve + public key
        ECDH ecdh{ ECDH::Initiator, &quot;secp384r1&quot;, &quot;init.pub&quot; };
                                        // save the initiator’s 
                                       // private key
        ecdh.privKey(&quot;init.sec&quot;, &quot;use your passphrase&quot;);
            // not using encryption:
            // auto initSec = Exception::factory&lt;ofstream&gt;(&quot;init.sec&quot;);
            // initSec &lt;&lt; ecdh.privKey() &lt;&lt; ’\n’;
    }
    else if (&quot;priv&quot;s == argv[1])        // initiator key construction
    {
                                        // write the file containing
                                        // the curve + public key
        ECDH ecdh{ ECDH::Initiator, &quot;secp384r1&quot;, &quot;init.pub&quot; };
        cout &lt;&lt; &quot;wait for the peer’s public key. &quot;
                &quot;Press Enter to continue... &quot;;
        cin.ignore(100, ’\n’);
                                                    // written to file
        auto initShared = Exception::factory&lt;ofstream&gt;(&quot;init.shared&quot;);
        initShared &lt;&lt; ecdh.sharedKey(&quot;peer.pub&quot;) &lt;&lt; ’\n’;  
    }
    else if (&quot;peer&quot;s == argv[1])        // peer’s key construction
    {                                   
                                        // write the peer’s public key
        ECDH ecdh{ ECDH::Peer, &quot;init.pub&quot;, &quot;peer.pub&quot; }; 
                                        // save the peer’s private
                                        // key (although not needed)
        auto out = Exception::factory&lt;ofstream&gt;(&quot;peer.sec&quot;);
        out &lt;&lt; ecdh.privKey() &lt;&lt; ’\n’;
        out = Exception::factory&lt;ofstream&gt;(&quot;peer.shared&quot;);
        out &lt;&lt; ecdh.sharedKey() &lt;&lt; ’\n’;
    }
    else if (&quot;shared&quot;s == argv[1])      // the initiator’s shared key
    {                                   // construction
        ECDH ecdh{ &quot;secp384r1&quot;, &quot;peer.pub&quot;, &quot;init.sec&quot;, 
                                            &quot;use your passphrase&quot; };
        auto initShared = Exception::factory&lt;ofstream&gt;(&quot;init.shared&quot;);
        initShared &lt;&lt; ecdh.sharedKey() &lt;&lt; ’\n’;     // written to file
    }
    
    else 
    {
        usage(path{ argv[0] }.filename().string());
        return 1;
    }
}
catch (exception const &amp;exc)
{
    cerr &lt;&lt; &quot;Error: &quot; &lt;&lt; exc.what() &lt;&lt; ’\n’;
    return 1;
}
catch (...)                     // and handle an unexpected exception
{
    cerr &lt;&lt; &quot;unexpected exception\n&quot;;
    return 1;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/ecdh</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-bigint/">bigint</a></b>(3bobcat), <b>diffiehellman</b>(3bobcat), <b>isymcryptstream</b>(3bobcat), <b>osymcryptstream</b>(3bobcat)</p> <h2>BUGS</h2>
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
