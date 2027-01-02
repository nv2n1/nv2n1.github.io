---
title: "Crypt::Util(3)"
name: "crypt-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-util/"
description: "Crypt::Util – A lightweight Crypt/Digest convenience API"
---

<p>Crypt::Util – A lightweight Crypt/Digest convenience API</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Util; # also has a Sub::Exporter to return functions wrapping a default instance
        my $util = Crypt::Util-&gt;new;
        $util-&gt;default_key("my secret");
        # MAC or cipher+digest based tamper resistent encapsulation
        # (uses Storable on $data if necessary)
        my $tamper_resistent_string = $util-&gt;tamper_proof( $data );
        my $verified = $util-&gt;thaw_tamper_proof( $untrusted_string, key =&gt; "another secret" );
        # If the encoding is unspecified, base32 is used
        # (hex if base32 is unavailable)
        my $encoded = $util-&gt;encode_string( $bytes );
        my $hash = $util-&gt;digest( $bytes, digest =&gt; "md5" );
        die "baaaad" unless $util-&gt;verify_hash(
                hash   =&gt; $hash,
                data   =&gt; $bytes,
                digest =&gt; "md5",
        );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an easy, intuitive and forgiving API for wielding crypto-fu.</p>
<p>The API is designed as a cascade, with rich features built using simpler ones. this means that the option processing is uniform throughout, and the behaviors are generally predictable.</p>
<p>Note that Crypt::Util doesn't do any crypto on its own, but delegates the actual work to the various other crypto modules on the CPAN. Crypt::Util merely wraps these modules, providing uniform parameters, and building on top of their polymorphism with higher level features.</p> <h3>Priorities</h3>
<dl> 
<dt>Ease of use</dt> 
<dd>This module is designed to have an easy API to allow easy but responsible use of the more low level Crypt:: and Digest:: modules on CPAN. Therefore, patches to improve ease-of-use are very welcome.</dd> 
<dt>Pluggability</dt> 
<dd>Dependency hell is avoided using a fallback mechanism that tries to choose an algorithm based on an overridable list. <p>For &quot;simple&quot; use install Crypt::Util and your favourite digest, cipher and cipher mode (CBC, CFB, etc).</p> <p>To ensure predictable behavior the fallback behavior can be disabled as necessary.</p> </dd>
</dl> <h3>Interoperability</h3>
<p>To ensure that your hashes and strings are compatible with Crypt::Util deployments on other machines (where different Crypt/Digest modules are available, etc) you should use &quot;disable_fallback&quot;.</p>
<p>Then either set the default ciphers, or always explicitly state the cipher.</p>
<p>If you are only encrypting and decrypting with the same installation, and new cryptographic modules are not being installed, the hashes/ciphertexts should be compatible without disabling fallback.</p> <h2>EXPORTED API</h2>
<p><b>NOTE</b>: nothing is exported by default.</p>
<p>Crypt::Util also presents an optional exported api using Sub::Exporter.</p>
<p>Unlike typical exported APIs, there is no class level default instance shared by all the importers, but instead every importer gets its own instance.</p>
<p>For example:</p>

<pre>    package A;
    use Crypt::Util qw/:all/;
    default_key(&quot;moose&quot;);
    my $ciphertext = encrypt_string($plain);
    package B;
    use Crypt::Util qw/:all/;
    default_key(&quot;elk&quot;);
    my $ciphertext = encrypt_string($plain);
</pre>
<p>In this example every importing package has its own implicit instance, and the &quot;default_key&quot; function will in fact not share the value.</p>
<p>You can get the instance using the &quot;exported_instance&quot; function, which is just the identity method.</p>
<p>The export tags supported are: &quot;crypt&quot; (encryption and tamper proofing related functions), &quot;digest&quot; (digest and MAC related functions), &quot;encoding&quot; (various encoding and decoding functions), and &quot;params&quot; which give you functions for handling default values.</p> <h2>METHODS</h2>
<dl> 
<dt>tamper_proof( [ $data ], %params )</dt> 
 
<dt>thaw_tamper_proof( [ $string ], %params )</dt> 
 
<dt>tamper_proof_string( $string, %params )</dt> 
 
<dt>thaw_tamper_proof_string( $string, %params )</dt> 
 
<dt>aead_tamper_proof_string( [ $string ], %params )</dt> 
 
<dt>mac_tamper_proof_string( [ $string ], %params )</dt> 
<dd>The &quot;tamper_proof&quot; method is in an intermittent state, in that the &quot;data&quot; parameter's API is not completely finalized. <p>It is safer to use &quot;tamper_proof_string&quot;; its API is expected to remain the same in future versions as well.</p> <p>See &quot;TODO&quot; for more information about the data types that will be supported in the future.</p> <p>When thawing, the &quot;authenticated_decrypt_string&quot; or &quot;verify_mac&quot; methods will be used, with &quot;fatal&quot; defaulting to on unless explicitly disabled in the parameters.</p> </dd>
</dl> 
<p>This method accepts the following parameters:</p><p>* encrypt</p>
<p>By default this parameter is true, unless default_tamper_proof_unencrypted(), has been enabled.</p>
<p>A true value implies that all the parameters which are available to authenticated_encrypt_string() are also available. If a negative value is specified, MAC mode is used, and the additional parameters of mac_digest_string() may also be specified to this method.</p>
<p>* data</p>
<p>The data to encrypt. If this is a reference Storable will be used to serialize the data.</p>
<p>See &quot;pack_data&quot; for details.</p> <p>If the string is encrypted then all the parameters of &quot;encrypt_string&quot; and &quot;digest_string&quot; are also available.</p>
<p>If the string is not encrypted, then all the parameters of &quot;mac_digest_string&quot; are also available.</p> <dl> 
<dt>encrypt_string( [ $string ], %params )</dt> 
 
<dt>decrypt_string( [ $string ], %params )</dt> 
 
<dt>authenticated_encrypt_string( [ $string ], %params )</dt> 
 
<dt>authenticated_decrypt_string( [ $string ], %params )</dt> 
<dd>All of the parameters which may be supplied to process_key(), &quot;cipher_object&quot; and &quot;maybe_encode&quot; are also available to these methods. <p>The &quot;authenticated&quot; variants ensure that an authenticated encryption mode (such as EAX) is used.</p> <p>The following parameters may be used:</p> </dd>
</dl> <ul> <li>string <p>The string to be en/decrypted can either be supplied first, creating an odd number of arguments, or as a named parameter.</p> </li> <li>nonce <p>The cryptographic nonce to use. Only necessary for encryption, will be packed in the string as part of the message if applicable.</p> </li> <li>header <p>Not yet supported.</p> <p>In the future this will include a header for AEAD (the &quot;associated data&quot; bit of AEAD).</p> </li>
</ul> 
<dl> 
<dt>process_key( [ $key ], %params )</dt> 
<dd>The following arguments may be specified:</dd>
</dl> <ul> <li>literal_key <p>This disables mungung. See also &quot;default_use_literal_key&quot;.</p> </li> <li>key_size <p>Can be used to force a key size, even if the cipher specifies another size.</p> <p>If not specified, the key size chosen will depend</p> </li> <li>cipher <p>Used to determine the key size.</p> </li>
</ul> 
<dl> 
<dt>process_nonce( [ $nonce ], %params )</dt> 
<dd>If a nonce is explicitly specified this method returns that, and otherwise uses Data::GUID to generate a unique binary string for use as a nonce/IV.</dd> 
<dt>pack_data( [ $data ], %params )</dt> 
 
<dt>unpack_data( [ $data ], %params )</dt> 
<dd>Uses Storable and &quot;pack&quot; to create a string out of data. <p>MooseX::Storage support will be added in the future.</p> <p>The format itself is versioned in order to facilitate future proofing and backwards compatibility.</p> <p>Note that it is not safe to call &quot;unpack_data&quot; on an untrusted string, use &quot;thaw_tamper_proof&quot; instead (it will authenticate the data and only then perform the potentially unsafe routines).</p> </dd> 
<dt>cipher_object( %params )</dt> 
<dd>Available parameters are:</dd>
</dl> <ul> <li>cipher <p>The cipher algorithm to use, e.g. &quot;Rijndael&quot;, &quot;Twofish&quot; etc.</p> </li> <li>mode <p>The mode of operation. This can be real (&quot;cbc&quot;, &quot;cfb&quot;, &quot;ctr&quot;, &quot;ofb&quot;, &quot;eax&quot;) or symbolic (&quot;authenticated&quot;, &quot;block&quot;, &quot;stream&quot;).</p> <p>See &lt;http://en.wikipedia.org/wiki/Block_cipher_modes_of_operation&gt; for an explanation of this.</p> </li>
</ul> 
<dl> 
<dt>cipher_object_eax( %params )</dt> 
<dd>Used by &quot;cipher_object&quot; but accepts additional parameters:</dd>
</dl> <ul> <li>nonce <p>The nonce is a value that should be unique in order to protect against replay attacks. It also ensures that the same plain text with the same key will produce different ciphertexts.</p> <p>The nonce is not included in the output ciphertext. See &quot;authenticated_encrypt_string&quot; for a convenience method that does include the nonce.</p> </li> <li>header <p>This is additional data to authenticate but not encrypt.</p> <p>See Crypt::EAX for more details.</p> <p>The header will not be included in the output ciphertext.</p> </li>
</ul> 
<dl> 
<dt>digest_string( [ $string ], %params )</dt> 
<dd>Delegates to &quot;digest_object&quot;. All parameters which can be used by &quot;digest_object&quot; may also be used here. <p>The following arguments are available:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>string <p>The string to be digested can either be supplied first, creating an odd number of arguments, or as a named parameter.</p> </dd>
</dl> 
<dl> 
<dt>verify_digest( %params )</dt> 
<dd>Delegates to &quot;digest_object&quot;. All parameters which can be used by &quot;digest_object&quot; may also be used here. <p>The following parameters are accepted:</p> </dd>
</dl> <ul> <li>hash <p>A string containing the hash to verify.</p> </li> <li>string <p>The digested string.</p> </li> <li>fatal <p>If true, errors will be fatal. The default is false, which means that failures will return undef.</p> </li>
</ul> <p>In addition, the parameters which can be supplied to digest_string() may also be supplied to this method.</p> <dl> 
<dt>digest_object( %params )</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>digest <p>The digest algorithm to use.</p> </dd>
</dl> <p>Returns an object using Digest.</p> <dl> 
<dt>encode_string( [ $string ], %params )</dt> 
 
<dt>decode_string( [ $string ], %params )</dt> 
<dd>The following parameters are accepted:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>encoding <p>The encoding may be a symbolic type (uri, printable) or a concrete type (none, hex, base64, base32).</p> </dd>
</dl> 
<dl> 
<dt>mac_digest_string( [ $string ], %param )</dt> 
<dd>Delegates to &quot;mac_object&quot;. All parameters which can be used by &quot;mac_object&quot; may also be used here.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>string</dd>
</dl> 
<dl> 
<dt>verify_mac( %params )</dt> 
<dd>Delegates to &quot;mac_object&quot;. All parameters which can be used by &quot;mac_object&quot; may also be used here. <p>The following additional arguments are allowed:</p> </dd>
</dl> <ul> <li>hash <p>The MAC string to verify.</p> </li> <li>string <p>The digested string.</p> </li> <li>fatal <p>If true, errors will be fatal. The default is false, which means that failures will return undef.</p> </li>
</ul> 
<dl> 
<dt>mac_object( %params )</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>mac <p>The MAC algorithm to use. Currently &quot;hmac&quot; and &quot;cmac&quot; are supported.</p> </dd>
</dl> 
<dl> 
<dt>maybe_encode</dt> 
 
<dt>maybe_decode</dt> 
<dd>This method has no external API but is documented for the sake of its shared options. <p>It is delegated to by the various encryption and digest method.</p> </dd>
</dl> <ul> <li>encode <p>Expects a bool.</p> </li> <li>encoding <p>Expects an algorithm name (symbolic (e.g. &quot;uri&quot;, &quot;alphanumeric&quot;), or concrete (e.g. &quot;base64&quot;, &quot;hex&quot;)).</p> </li>
</ul> <p>If &quot;encode&quot; is explicitly supplied it will always determine whether or not the string will be encoded. Otherwise, if &quot;encoding&quot; is explicitly supplied then the string will always be encoded using the specified algorithm. If neither is supplied &quot;default_encode&quot; will be checked to determine whether or not to encode, and &quot;default_encoding&quot; or &quot;fallback_encoding&quot; will be used to determine the algorithm to use (see &quot;HANDLING OF DEFAULT VALUES&quot;).</p> <dl> 
<dt>encode_string_alphanumerical( $string )</dt> 
 
<dt>decode_string_alphanumerical( $string )</dt> 
 
<dt>encode_string_uri( $string )</dt> 
 
<dt>decode_string_uri( $string )</dt> 
 
<dt>encode_string_printable( $string )</dt> 
 
<dt>decode_string_printable( $string )</dt> 
<dd>The above methods encode based on a fallback list (see &quot;HANDLING OF DEFAULT VALUES&quot;). <p>The variations denote types of formats: &quot;alphanumerical&quot; is letters and numbers only (case insensitive), &quot;uri&quot; is safe for inclusions in URIs (without further escaping), and &quot;printable&quot; contains no control characters or whitespace.</p> </dd> 
<dt>encode_string_hex( $string )</dt> 
 
<dt>decode_string_hex( $string )</dt> 
<dd>Big endian hexadecimal (&quot;H*&quot; pack format).</dd> 
<dt>encode_string_uri_escape( $string )</dt> 
 
<dt>decode_string_uri_escape( $string )</dt> 
<dd>URI::Escape based encoding.</dd> 
<dt>encode_string_base64( $string )</dt> 
 
<dt>decode_string_base64( $string )</dt> 
 
<dt>encode_string_base64_wrapped( $string )</dt> 
<dd>Requires MIME::Base64. <p>The &quot;wrapped&quot; variant will introduce line breaks as per the MIME::Base64 default&gt;.</p> </dd> 
<dt>encode_string_uri_base64</dt> 
 
<dt>decode_string_uri_base64</dt> 
<dd>Requires MIME::Base64. <p>Implements the Base64 for URIs. See &lt;http://en.wikipedia.org/wiki/Base64#URL_Applications&gt;.</p> </dd> 
<dt>encode_string_base32( $string )</dt> 
 
<dt>decode_string_base32( $string )</dt> 
<dd>Requires MIME::Base32. <p>(note- unlike MIME::Base32 this is case insensitive).</p> </dd>
</dl> <h2>HANDLING OF DEFAULT VALUES</h2>
<dl> 
<dt><b>disable_fallback()</b></dt> 
<dd>When true only the first item from the fallback list will be tried, and if it can't be loaded there will be a fatal error. <p>Enable this to ensure portability.</p> </dd>
</dl>
<p>For every parameter, there are several methods, where PARAMETER is replaced with the parameter name:</p>
<ul> <li><b>default_PARAMETER()</b> <p>This accessor is available for the user to override the default value.</p> <p>If set to undef, then &quot;fallback_PARAMETER&quot; will be consulted instead.</p> <p><b>ALL</b> the default values are set to undef unless changed by the user.</p> </li> <li><b>fallback_PARAMETER()</b> <p>Iterates the &quot;fallback_PARAMETER_list&quot;, choosing the first value that is usable (it's provider is available).</p> <p>If &quot;disable_fallback&quot; is set to a true value, then only the first value in the fallback list will be tried.</p> </li> <li><b>fallback_PARAMETER_list()</b> <p>An ordered list of values to try and use as fallbacks.</p> <p>&quot;fallback_PARAMETER&quot; iterates this list and chooses the first one that works.</p> </li>
</ul>
<p>Available parameters are as follows:</p>
<ul> <li>cipher <p>The fallback list is &quot;Rijndael&quot;, &quot;Serpent&quot;, &quot;Twofish&quot;, &quot;RC6&quot;, &quot;Blowfish&quot; and &quot;RC5&quot;.</p> <p>Crypt::Rijndael is the AES winner, the next three are AES finalists, and the last two are well known and widely used.</p> </li> <li>mode <p>The mode in which to use the cipher.</p> <p>The fallback list is &quot;CFB&quot;, &quot;CBC&quot;, &quot;Ctr&quot;, and &quot;OFB&quot;.</p> </li> <li>digest <p>The fallback list is &quot;SHA-1&quot;, &quot;SHA-256&quot;, &quot;RIPEMD160&quot;, &quot;Whirlpool&quot;, &quot;MD5&quot;, and &quot;Haval256&quot;.</p> </li> <li>encoding <p>The fallback list is &quot;hex&quot; (effectively no fallback).</p> </li> <li>alphanumerical_encoding <p>The fallback list is &quot;base32&quot; and &quot;hex&quot;.</p> <p>MIME::Base32 is required for &quot;base32&quot; encoding.</p> </li> <li>uri_encoding <p>The fallback list is &quot;uri_base64&quot;.</p> </li> <li>printable_encoding <p>The fallback list is &quot;base64&quot;</p> </li>
</ul> <h3>Defaults with no fallbacks</h3>
<p>The following parameters have a &quot;default_&quot; method, as described in the previous section, but the &quot;fallback_&quot; methods are not applicable.</p>
<ul> <li>encode <p>Whether or not to encode by default (applies to digests and encryptions).</p> </li> <li>key <p>The key to use. Useful for when you are repeatedly encrypting.</p> </li> <li>nonce <p>The nonce/IV to use for cipher modes that require it.</p> <p>Defaults to the empty string, but note that some methods will generate a nonce for you (e.g. &quot;authenticated_encrypt_string&quot;) if none was provided.</p> </li> <li>use_literal_key <p>Whether or not to not hash the key by default. See &quot;process_key&quot;.</p> </li> <li>tamper_proof_unencrypted <p>Whether or not tamper resistent strings are by default unencrypted (just MAC).</p> </li>
</ul> <h3>Subclassing</h3>
<p>You may safely subclass and override &quot;default_PARAMETER&quot; and &quot;fallback_PARAMETER_list&quot; to provide values from configurations.</p> <h2>TODO</h2>
<ul> <li>Crypt::SaltedHash support</li> <li>EMAC (maybe, the modules are not OO and require refactoring) message authentication mode</li> <li>Bruce Schneier Fact Database &lt;http://geekz.co.uk/lovesraymond/archive/bruce-schneier-facts&gt;. <p>WWW::SchneierFacts</p> </li> <li>Entropy fetching (get N weak/strong bytes, etc) from e.g. OpenSSL bindings, /dev/*random, and EGD.</li> <li>Additional data formats (streams/iterators, filehandles, generalized storable data/string handling for all methods, not just tamper_proof). <p>Streams should also be able to used via a simple push api.</p> </li> <li>IV/nonce/salt support for the various cipher modes, not just EAX (CBC, CCM, GCM, etc)</li> <li>Crypt::Rijndael can do its own cipher modes</li>
</ul> <h2>SEE ALSO</h2>
<p>Digest, Crypt::CBC, Crypt::CFB, &lt;http://en.wikipedia.org/wiki/Block_cipher_modes_of_operation&gt;.</p> <h2>VERSION CONTROL</h2>
<p>This module is maintained using Darcs. You can get the latest version from &lt;http://nothingmuch.woobling.org/Crypt-Util/&gt;, and use &quot;darcs send&quot; to commit changes.</p> <h2>AUTHORS</h2>
<p>Yuval Kogman, &lt;nothingmuch@woobling.org&gt; Ann Barcomb</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2008 by Yuval Kogman &lt;nothingmuch@woobling.org&gt;, Ann Barcomb</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1163:</dt> 
<dd>You can't have =items (as at line 1167) unless the first thing after the =over is an =item</dd> 
<dt>Around line 1520:</dt> 
<dd>You forgot a '=back' before '=head1'</dd> 
<dt>Around line 1580:</dt> 
<dd>Expected '=item *'</dd> 
<dt>Around line 1589:</dt> 
<dd>Expected '=item *'</dd> 
<dt>Around line 1642:</dt> 
<dd>=back without =over</dd> 
<dt>Around line 1684:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
