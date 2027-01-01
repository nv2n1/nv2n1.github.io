---
title: "Crypt::CBC(3)"
name: "crypt-cbc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-cbc/"
description: "Crypt::CBC – Encrypt Data with Cipher Block Chaining Mode"
---

<p>Crypt::CBC – Encrypt Data with Cipher Block Chaining Mode</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::CBC;
  $cipher = Crypt::CBC-&gt;new( -pass   =&gt; 'my secret password',
                             -cipher =&gt; 'Cipher::AES'
                            );
  # one shot mode
  $ciphertext = $cipher-&gt;encrypt("This data is hush hush");
  $plaintext  = $cipher-&gt;decrypt($ciphertext);
  # stream mode
  $cipher-&gt;start('encrypting');
  open(F,"./BIG_FILE");
  while (read(F,$buffer,1024)) {
      print $cipher-&gt;crypt($buffer);
  }
  print $cipher-&gt;finish;
  # do-it-yourself mode -- specify key &amp;&amp; initialization vector yourself
  $key    = Crypt::CBC-&gt;random_bytes(8);  # assuming a 8-byte block cipher
  $iv     = Crypt::CBC-&gt;random_bytes(8);
  $cipher = Crypt::CBC-&gt;new(-pbkdf       =&gt; 'none',
                            -header      =&gt; 'none',
                            -key         =&gt; $key,
                            -iv          =&gt; $iv);
  $ciphertext = $cipher-&gt;encrypt("This data is hush hush");
  $plaintext  = $cipher-&gt;decrypt($ciphertext);
  # encrypting via a filehandle (requires Crypt::FileHandle&gt;
  $fh = Crypt::CBC-&gt;filehandle(-pass =&gt; 'secret');
  open $fh,'&gt;','encrypted.txt" or die $!
  print $fh "This will be encrypted\n";
  close $fh;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a Perl-only implementation of the cryptographic cipher block chaining mode (CBC). In combination with a block cipher such as AES or Blowfish, you can encrypt and decrypt messages of arbitrarily long length. The encrypted messages are compatible with the encryption format used by the <b>OpenSSL</b> package.</p>
<p>To use this module, you will first create a Crypt::CBC cipher object with <b>new()</b>. At the time of cipher creation, you specify an encryption key to use and, optionally, a block encryption algorithm. You will then call the <b>start()</b> method to initialize the encryption or decryption process, <b>crypt()</b> to encrypt or decrypt one or more blocks of data, and lastly <b>finish()</b>, to pad and encrypt the final block. For your convenience, you can call the <b>encrypt()</b> and <b>decrypt()</b> methods to operate on a whole data value at once.</p> <h3><b>new()</b></h3>
<pre>  $cipher = Crypt::CBC-&gt;new( -pass   =&gt; 'my secret key',
                             -cipher =&gt; 'Cipher::AES',
                           );
  # or (for compatibility with versions prior to 2.0)
  $cipher = new Crypt::CBC('my secret key' =&gt; 'Cipher::AES');
</pre>
<p>The <b>new()</b> method creates a new Crypt::CBC object. It accepts a list of -argument =&gt; value pairs selected from the following list:</p>

<pre>  Argument        Description
  --------        -----------
  -pass,-key      The encryption/decryption passphrase. These arguments
                     are interchangeable, but -pass is preferred
                     (&quot;key&quot; is a misnomer, as it is not the literal 
                     encryption key).
  -cipher         The cipher algorithm (defaults to Crypt::Cipher:AES), or
                     a previously created cipher object reference. For 
                     convenience, you may omit the initial &quot;Crypt::&quot; part
                     of the classname and use the basename, e.g. &quot;Blowfish&quot;
                     instead of &quot;Crypt::Blowfish&quot;.
  -keysize        Force the cipher keysize to the indicated number of bytes. This can be used
                     to set the keysize for variable keylength ciphers such as AES.
  -chain_mode     The block chaining mode to use. Current options are:
                     'cbc'  -- cipher-block chaining mode [default]
                     'pcbc' -- plaintext cipher-block chaining mode
                     'cfb'  -- cipher feedback mode 
                     'ofb'  -- output feedback mode
                     'ctr'  -- counter mode
  -pbkdf         The passphrase-based key derivation function used to derive
                    the encryption key and initialization vector from the
                    provided passphrase. For backward compatibility, Crypt::CBC
                    will default to &quot;opensslv1&quot;, but it is recommended to use
                    the standard &quot;pbkdf2&quot;algorithm instead. If you wish to interoperate
                    with OpenSSL, be aware that different versions of the software
                    support a series of derivation functions.
                    'none'       -- The value provided in -pass/-key is used directly.
                                      This is the same as passing true to -literal_key.
                                      You must also manually specify the IV with -iv.
                                      The key and the IV must match the keylength
                                      and blocklength of the chosen cipher.
                    'randomiv'   -- Use insecure key derivation method found
                                     in prehistoric versions of OpenSSL (dangerous)
                    'opensslv1'  -- [default] Use the salted MD5 method that was default
                                     in versions of OpenSSL through v1.0.2.
                    'opensslv2'  -- [better] Use the salted SHA-256 method that was
                                     the default in versions of OpenSSL through v1.1.0.
                    'pbkdf2'     -- [best] Use the PBKDF2 method that was first
                                     introduced in OpenSSL v1.1.1.
                     More derivation functions may be added in the future. To see the
                     supported list, use the command 
                       perl -MCrypt::CBC::PBKDF -e 'print join &quot;\n&quot;,Crypt::CBC::PBKDF-&gt;list'
  -iter           If the 'pbkdf2' key derivation algorithm is used, this specifies the number of
                     hashing cycles to be applied to the passphrase+salt (longer is more secure).
                     [default 10,000] 
  -hasher         If the 'pbkdf2' key derivation algorithm is chosen, you can use this to provide
                     an initialized Crypt::PBKDF2::Hash object. 
                     [default HMACSHA2 for OpenSSL compatability]
  -header         What type of header to prepend to the ciphertext. One of
                    'salt'     -- use OpenSSL-compatible salted header (default)
                    'randomiv' -- Randomiv-compatible &quot;RandomIV&quot; header
                    'none'     -- prepend no header at all 
                                  (compatible with prehistoric versions
                                   of OpenSSL)
  -iv             The initialization vector (IV). If not provided, it will be generated
                      by the key derivation function.
  -salt           The salt passed to the key derivation function. If not provided, will be
                      generated randomly (recommended).
  -padding        The padding method, one of &quot;standard&quot; (default),
                     &quot;space&quot;, &quot;oneandzeroes&quot;, &quot;rijndael_compat&quot;,
                     &quot;null&quot;, or &quot;none&quot; (default &quot;standard&quot;).
  -literal_key    [deprected, use -pbkdf=&gt;'none']
                      If true, the key provided by &quot;-key&quot; or &quot;-pass&quot; is used 
                      directly for encryption/decryption without salting or
                      hashing. The key must be the right length for the chosen
                      cipher. 
                      [default false)
  -pcbc           [deprecated, use -chaining_mode=&gt;'pcbc']
                    Whether to use the PCBC chaining algorithm rather than
                    the standard CBC algorithm (default false).
  -add_header     [deprecated; use -header instead]
                   Whether to add the salt and IV to the header of the output
                    cipher text.
  -regenerate_key [deprecated; use -literal_key instead]
                  Whether to use a hash of the provided key to generate
                    the actual encryption key (default true)
  -prepend_iv     [deprecated; use -header instead]
                  Whether to prepend the IV to the beginning of the
                    encrypted stream (default true)
</pre>
<p>Crypt::CBC requires three pieces of information to do its job. First it needs the name of the block cipher algorithm that will encrypt or decrypt the data in blocks of fixed length known as the cipher's &quot;blocksize.&quot; Second, it needs an encryption/decryption key to pass to the block cipher. Third, it needs an initialization vector (IV) that will be used to propagate information from one encrypted block to the next. Both the key and the IV must be exactly the same length as the chosen cipher's blocksize.</p>
<p>Crypt::CBC can derive the key and the IV from a passphrase that you provide, or can let you specify the true key and IV manually. In addition, you have the option of embedding enough information to regenerate the IV in a short header that is emitted at the start of the encrypted stream, or outputting a headerless encryption stream. In the first case, Crypt::CBC will be able to decrypt the stream given just the original key or passphrase. In the second case, you will have to provide the original IV as well as the key/passphrase.</p>
<p>The <b>-cipher</b> option specifies which block cipher algorithm to use to encode each section of the message. This argument is optional and will default to the secure Crypt::Cipher::AES algorithm. You may use any compatible block encryption algorithm that you have installed. Currently, this includes Crypt::Cipher::AES, Crypt::DES, Crypt::DES_EDE3, Crypt::IDEA, Crypt::Blowfish, Crypt::CAST5 and Crypt::Rijndael. You may refer to them using their full names (&quot;Crypt::IDEA&quot;) or in abbreviated form (&quot;IDEA&quot;).</p>
<p>Instead of passing the name of a cipher class, you may pass an already-created block cipher object. This allows you to take advantage of cipher algorithms that have parameterized <b>new()</b> methods, such as Crypt::Eksblowfish:</p>

<pre>  my $eksblowfish = Crypt::Eksblowfish-&gt;new(8,$salt,$key);
  my $cbc         = Crypt::CBC-&gt;new(-cipher=&gt;$eksblowfish);
</pre>
<p>The <b>-pass</b> argument provides a passphrase to use to generate the encryption key or the literal value of the block cipher key. If used in passphrase mode (which is the default), <b>-pass</b> can be any number of characters; the actual key will be derived by passing the passphrase through a series of hashing operations. To take full advantage of a given block cipher, the length of the passphrase should be at least equal to the cipher's blocksize. For backward compatibility, you may also refer to this argument using <b>-key</b>.</p>
<p>To skip this hashing operation and specify the key directly, provide the actual key as a string to <b>-key</b> and specify a key derivation function of &quot;none&quot; to the <b>-pbkdf</b> argument. Alternatively, you may pass a true value to the <b>-literal_key</b> argument. When you manually specify the key in this way, should choose a key of length exactly equal to the cipher's key length. You will also have to specify an IV equal in length to the cipher's blocksize. These choices imply a header mode of &quot;none.&quot;</p>
<p>If you pass an existing Crypt::* object to <b>new()</b>, then the <b>-pass</b>/<b>-key</b> argument is ignored and the module will generate a warning.</p>
<p>The <b>-pbkdf</b> argument specifies the algorithm used to derive the true key and IV from the provided passphrase (PBKDF stands for &quot;passphrase-based key derivation function&quot;). Valid values are:</p>

<pre>   &quot;opensslv1&quot; -- [default] A fast algorithm that derives the key by 
                  combining a random salt values with the passphrase via
                  a series of MD5 hashes.
   &quot;opensslv2&quot; -- an improved version that uses SHA-256 rather
                  than MD5, and has been OpenSSL's default since v1.1.0. 
                  However, it has been deprecated in favor of pbkdf2 
                  since OpenSSL v1.1.1.
   &quot;pbkdf2&quot;    -- a better algorithm implemented in OpenSSL v1.1.1,
                  described in RFC 2898 L&lt;https://tools.ietf.org/html/rfc2898&gt;
   &quot;none&quot;      -- don't use a derivation function, but treat the passphrase
                  as the literal key. This is the same as B&lt;-literal_key&gt; true.
   &quot;nosalt&quot;    -- an insecure key derivation method used by prehistoric versions
                  of OpenSSL, provided for backward compatibility. Don't use.
</pre>
<p>&quot;opensslv1&quot; was OpenSSL's default key derivation algorithm through version 1.0.2, but is susceptible to dictionary attacks and is no longer supported. It remains the default for Crypt::CBC in order to avoid breaking compatibility with previously-encrypted messages. Using this option will issue a deprecation warning when initiating encryption. You can suppress the warning by passing a true value to the <b>-nodeprecate</b> option.</p>
<p>It is recommended to specify the &quot;pbkdf2&quot; key derivation algorithm when compatibility with older versions of Crypt::CBC is not needed. This algorithm is deliberately computationally expensive in order to make dictionary-based attacks harder. As a result, it introduces a slight delay before an encryption or decryption operation starts.</p>
<p>The <b>-iter</b> argument is used in conjunction with the &quot;pbkdf2&quot; key derivation option. Its value indicates the number of hashing cycles used to derive the key. Larger values are more secure, but impose a longer delay before encryption/decryption starts. The default is 10,000 for compatibility with OpenSSL's default.</p>
<p>The <b>-hasher</b> argument is used in conjunction with the &quot;pbkdf2&quot; key derivation option to pass the reference to an initialized Crypt::PBKDF2::Hash object. If not provided, it defaults to the OpenSSL-compatible hash function HMACSHA2 initialized with its default options (SHA-256 hash).</p>
<p>The <b>-header</b> argument specifies what type of header, if any, to prepend to the beginning of the encrypted data stream. The header allows Crypt::CBC to regenerate the original IV and correctly decrypt the data without your having to provide the same IV used to encrypt the data. Valid values for the <b>-header</b> are:</p>

<pre> &quot;salt&quot; -- Combine the passphrase with an 8-byte random value to
           generate both the block cipher key and the IV from the
           provided passphrase. The salt will be appended to the
           beginning of the data stream allowing decryption to
           regenerate both the key and IV given the correct passphrase.
           This method is compatible with current versions of OpenSSL.
 &quot;randomiv&quot; -- Generate the block cipher key from the passphrase, and
           choose a random 8-byte value to use as the IV. The IV will
           be prepended to the data stream. This method is compatible
           with ciphertext produced by versions of the library prior to
           2.17, but is incompatible with block ciphers that have non
           8-byte block sizes, such as Rijndael. Crypt::CBC will exit
           with a fatal error if you try to use this header mode with a
           non 8-byte cipher. This header type is NOT secure and NOT 
           recommended.
 &quot;none&quot;   -- Do not generate a header. To decrypt a stream encrypted
           in this way, you will have to provide the true key and IV
           manually.
</pre>
<p><b>The &quot;salt&quot; header is now the default as of Crypt::CBC version 2.17. In</b> <b>all earlier versions &quot;randomiv&quot; was the default.</b></p>
<p>When using a &quot;salt&quot; header, you may specify your own value of the salt, by passing the desired 8-byte character string to the <b>-salt</b> argument. Otherwise, the module will generate a random salt for you. Crypt::CBC will generate a fatal error if you specify a salt value that isn't exactly 8 bytes long. For backward compatibility reasons, passing a value of &quot;1&quot; will generate a random salt, the same as if no <b>-salt</b> argument was provided.</p>
<p>The <b>-padding</b> argument controls how the last few bytes of the encrypted stream are dealt with when they not an exact multiple of the cipher block length. The default is &quot;standard&quot;, the method specified in PKCS#5.</p>
<p>The <b>-chaining_mode</b> argument will select among several different block chaining modes. Values are:</p>

<pre>  'cbc'  -- [default] traditional Cipher-Block Chaining mode. It has
              the property that if one block in the ciphertext message
              is damaged, only that block and the next one will be
              rendered un-decryptable.
  'pcbc' -- Plaintext Cipher-Block Chaining mode. This has the property
              that one damaged ciphertext block will render the 
              remainder of the message unreadable
  'cfb'  -- Cipher Feedback Mode. In this mode, both encryption and decryption
              are performed using the block cipher's &quot;encrypt&quot; algorithm.
              The error propagation behaviour is similar to CBC's.
  'ofb'  -- Output Feedback Mode. Similar to CFB, the block cipher's encrypt
              algorithm is used for both encryption and decryption. If one bit
              of the plaintext or ciphertext message is damaged, the damage is
              confined to a single block of the corresponding ciphertext or 
              plaintext, and error correction algorithms can be used to reconstruct
              the damaged part.
   'ctr' -- Counter Mode. This mode uses a one-time &quot;nonce&quot; instead of
              an IV. The nonce is incremented by one for each block of
              plain or ciphertext, encrypted using the chosen
              algorithm, and then applied to the block of text. If one
              bit of the input text is damaged, it only affects 1 bit
              of the output text. To use CTR mode you will need to
              install the Perl Math::Int128 module. This chaining method
              is roughly half the speed of the others due to integer
              arithmetic.
</pre>
<p>Passing a <b>-pcbc</b> argument of true will have the same effect as -chaining_mode=&gt;'pcbc', and is included for backward compatibility. [deprecated].</p>
<p>For more information on chaining modes, see &lt;http://www.crypto-it.net/eng/theory/modes-of-block-ciphers.html&gt;.</p>
<p>The <b>-keysize</b> argument can be used to force the cipher's keysize. This is useful for several of the newer algorithms, including AES, ARIA, Blowfish, and CAMELLIA. If -keysize is not specified, then Crypt::CBC will use the value returned by the cipher's <b>max_keylength()</b> method. Note that versions of CBC::Crypt prior to 2.36 could also allow you to set the blocksize, but this was never supported by any ciphers and has been removed.</p>
<p>For compatibility with earlier versions of this module, you can provide <b>new()</b> with a hashref containing key/value pairs. The key names are the same as the arguments described earlier, but without the initial hyphen. You may also call <b>new()</b> with one or two positional arguments, in which case the first argument is taken to be the key and the second to be the optional block cipher algorithm.</p> <h3><b>start()</b></h3>
<pre>   $cipher-&gt;start('encrypting');
   $cipher-&gt;start('decrypting');
</pre>
<p>The <b>start()</b> method prepares the cipher for a series of encryption or decryption steps, resetting the internal state of the cipher if necessary. You must provide a string indicating whether you wish to encrypt or decrypt. &quot;E&quot; or any word that begins with an &quot;e&quot; indicates encryption. &quot;D&quot; or any word that begins with a &quot;d&quot; indicates decryption.</p> <h3><b>crypt()</b></h3>
<pre>   $ciphertext = $cipher-&gt;crypt($plaintext);
</pre>
<p>After calling <b>start()</b>, you should call <b>crypt()</b> as many times as necessary to encrypt the desired data.</p> <h3><b>finish()</b></h3>
<pre>   $ciphertext = $cipher-&gt;finish();
</pre>
<p>The CBC algorithm must buffer data blocks internally until they are even multiples of the encryption algorithm's blocksize (typically 8 bytes). After the last call to <b>crypt()</b> you should call <b>finish()</b>. This flushes the internal buffer and returns any leftover ciphertext.</p>
<p>In a typical application you will read the plaintext from a file or input stream and write the result to standard output in a loop that might look like this:</p>

<pre>  $cipher = new Crypt::CBC('hey jude!');
  $cipher-&gt;start('encrypting');
  print $cipher-&gt;crypt($_) while &lt;&gt;;
  print $cipher-&gt;finish();
</pre> <h3><b>encrypt()</b></h3>
<pre>  $ciphertext = $cipher-&gt;encrypt($plaintext)
</pre>
<p>This convenience function runs the entire sequence of <b>start()</b>, <b>crypt()</b> and <b>finish()</b> for you, processing the provided plaintext and returning the corresponding ciphertext.</p> <h3><b>decrypt()</b></h3>
<pre>  $plaintext = $cipher-&gt;decrypt($ciphertext)
</pre>
<p>This convenience function runs the entire sequence of <b>start()</b>, <b>crypt()</b> and <b>finish()</b> for you, processing the provided ciphertext and returning the corresponding plaintext.</p> <h3><b>encrypt_hex()</b>, <b>decrypt_hex()</b></h3>
<pre>  $ciphertext = $cipher-&gt;encrypt_hex($plaintext)
  $plaintext  = $cipher-&gt;decrypt_hex($ciphertext)
</pre>
<p>These are convenience functions that operate on ciphertext in a hexadecimal representation. <b>encrypt_hex($plaintext)</b> is exactly equivalent to <b>unpack('H*',encrypt($plaintext))</b>. These functions can be useful if, for example, you wish to place the encrypted in an email message.</p> <h3><b>filehandle()</b></h3>
<p>This method returns a filehandle for transparent encryption or decryption using Christopher Dunkle's excellent Crypt::FileHandle module. This module must be installed in order to use this method.</p>
<p><b>filehandle()</b> can be called as a class method using the same arguments as <b>new()</b>:</p>

<pre>  $fh = Crypt::CBC-&gt;filehandle(-cipher=&gt; 'Blowfish',
                               -pass  =&gt; &quot;You'll never guess&quot;);
</pre>
<p>or on a previously-created Crypt::CBC object:</p>

<pre>   $cbc = Crypt::CBC-&gt;new(-cipher=&gt; 'Blowfish',
                          -pass  =&gt; &quot;You'll never guess&quot;);
   $fh  = $cbc-&gt;filehandle;
</pre>
<p>The filehandle can then be opened using the familiar <b>open()</b> syntax. Printing to a filehandle opened for writing will encrypt the data. Filehandles opened for input will be decrypted.</p>
<p>Here is an example:</p>

<pre>  # transparent encryption
  open $fh,'&gt;','encrypted.out' or die $!;
  print $fh &quot;You won't be able to read me!\n&quot;;
  close $fh;
  # transparent decryption
  open $fh,'&lt;','encrypted.out' or die $!;
  while (&lt;$fh&gt;) { print $_ }
  close $fh;
</pre> <h3><b>get_initialization_vector()</b></h3>
<pre>  $iv = $cipher-&gt;get_initialization_vector()
</pre>
<p>This function will return the IV used in encryption and or decryption. The IV is not guaranteed to be set when encrypting until <b>start()</b> is called, and when decrypting until <b>crypt()</b> is called the first time. Unless the IV was manually specified in the <b>new()</b> call, the IV will change with every complete encryption operation.</p> <h3><b>set_initialization_vector()</b></h3>
<pre>  $cipher-&gt;set_initialization_vector('76543210')
</pre>
<p>This function sets the IV used in encryption and/or decryption. This function may be useful if the IV is not contained within the ciphertext string being decrypted, or if a particular IV is desired for encryption. Note that the IV must match the chosen cipher's blocksize bytes in length.</p> <h3><b>iv()</b></h3>
<pre>  $iv = $cipher-&gt;iv();
  $cipher-&gt;iv($new_iv);
</pre>
<p>As above, but using a single method call.</p> <h3><b>key()</b></h3>
<pre>  $key = $cipher-&gt;key();
  $cipher-&gt;key($new_key);
</pre>
<p>Get or set the block cipher key used for encryption/decryption. When encrypting, the key is not guaranteed to exist until <b>start()</b> is called, and when decrypting, the key is not guaranteed to exist until after the first call to <b>crypt()</b>. The key must match the length required by the underlying block cipher.</p>
<p>When salted headers are used, the block cipher key will change after each complete sequence of encryption operations.</p> <h3><b>salt()</b></h3>
<pre>  $salt = $cipher-&gt;salt();
  $cipher-&gt;salt($new_salt);
</pre>
<p>Get or set the salt used for deriving the encryption key and IV when in OpenSSL compatibility mode.</p> <h3><b>passphrase()</b></h3>
<pre>  $passphrase = $cipher-&gt;passphrase();
  $cipher-&gt;passphrase($new_passphrase);
</pre>
<p>This gets or sets the value of the <b>passphrase</b> passed to <b>new()</b> when <b>literal_key</b> is false.</p> <h3>$data = random_bytes($numbytes)</h3>
<p>Return $numbytes worth of random data, using Crypt::URandom, which will read data from the system's source of random bytes, such as <i>/dev/urandom</i>.</p> <h3><b>cipher()</b>, <b>pbkdf()</b>, <b>padding()</b>, <b>keysize()</b>, <b>blocksize()</b>, <b>chain_mode()</b></h3>
<p>These read-only methods return the identity of the chosen block cipher algorithm, the key derivation function (e.g. &quot;opensslv1&quot;), padding method, key and block size of the chosen block cipher, and what chaining mode (&quot;cbc&quot;, &quot;ofb&quot; ,etc) is being used.</p> <h3>Padding methods</h3>
<p>Use the 'padding' option to change the padding method.</p>
<p>When the last block of plaintext is shorter than the block size, it must be padded. Padding methods include: &quot;standard&quot; (i.e., PKCS#5), &quot;oneandzeroes&quot;, &quot;space&quot;, &quot;rijndael_compat&quot;, &quot;null&quot;, and &quot;none&quot;.</p>

<pre>   standard: (default) Binary safe
      pads with the number of bytes that should be truncated. So, if 
      blocksize is 8, then &quot;0A0B0C&quot; will be padded with &quot;05&quot;, resulting
      in &quot;0A0B0C0505050505&quot;. If the final block is a full block of 8 
      bytes, then a whole block of &quot;0808080808080808&quot; is appended.
   oneandzeroes: Binary safe
      pads with &quot;80&quot; followed by as many &quot;00&quot; necessary to fill the
      block. If the last block is a full block and blocksize is 8, a
      block of &quot;8000000000000000&quot; will be appended.
   rijndael_compat: Binary safe, with caveats
      similar to oneandzeroes, except that no padding is performed if
      the last block is a full block. This is provided for
      compatibility with Crypt::Rijndael's buit-in MODE_CBC. 
      Note that Crypt::Rijndael's implementation of CBC only
      works with messages that are even multiples of 16 bytes.
   null: text only
      pads with as many &quot;00&quot; necessary to fill the block. If the last 
      block is a full block and blocksize is 8, a block of
      &quot;0000000000000000&quot; will be appended.
   space: text only
      same as &quot;null&quot;, but with &quot;20&quot;.
   none:
      no padding added. Useful for special-purpose applications where
      you wish to add custom padding to the message.
</pre>
<p>Both the standard and oneandzeroes paddings are binary safe. The space and null paddings are recommended only for text data. Which type of padding you use depends on whether you wish to communicate with an external (non Crypt::CBC library). If this is the case, use whatever padding method is compatible.</p>
<p>You can also pass in a custom padding function. To do this, create a function that takes the arguments:</p>

<pre>   $padded_block = function($block,$blocksize,$direction);
</pre>
<p>where $block is the current block of data, $blocksize is the size to pad it to, $direction is &quot;e&quot; for encrypting and &quot;d&quot; for decrypting, and $padded_block is the result after padding or depadding.</p>
<p>When encrypting, the function should always return a string of &lt;blocksize&gt; length, and when decrypting, can expect the string coming in to always be that length. See <b>_standard_padding()</b>, <b>_space_padding()</b>, <b>_null_padding()</b>, or <b>_oneandzeroes_padding()</b> in the source for examples.</p>
<p>Standard and oneandzeroes padding are recommended, as both space and null padding can potentially truncate more characters than they should.</p> <h2>Comparison to Crypt::Mode::CBC</h2>
<p>The CryptX modules Crypt::Mode::CBC, Crypt::Mode::OFB, Crypt::Mode::CFB, and Crypt::Mode::CTR provide fast implementations of the respective cipherblock chaining modes (roughly 5x the speed of Crypt::CBC). Crypt::CBC was designed to encrypt and decrypt messages in a manner compatible with OpenSSL's &quot;enc&quot; function. Hence it handles the derivation of the key and IV from a passphrase using the same conventions as OpenSSL, and it writes out an OpenSSL-compatible header in the encrypted message in a manner that allows the key and IV to be regenerated during decryption.</p>
<p>In contrast, the CryptX modules do not automatically derive the key and IV from a passphrase or write out an encrypted header. You will need to derive and store the key and IV by other means (e.g. with CryptX's Crypt::KeyDerivation module, or with Crypt::PBKDF2).</p> <h2>EXAMPLES</h2>
<p>Three examples, aes.pl, des.pl and idea.pl can be found in the eg/ subdirectory of the Crypt-CBC distribution. These implement command-line DES and IDEA encryption algorithms using default parameters, and should be compatible with recent versions of OpenSSL. Note that aes.pl uses the &quot;pbkdf2&quot; key derivation function to generate its keys. The other two were distributed with pre-PBKDF2 versions of Crypt::CBC, and use the older &quot;opensslv1&quot; algorithm.</p> <h2>LIMITATIONS</h2>
<p>The encryption and decryption process is about a tenth the speed of the equivalent OpenSSL tool and about a fifth of the Crypt::Mode::CBC module (both which use compiled C).</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, lstein@cshl.org</p> <h2>LICENSE</h2>
<p>This module is distributed under the ARTISTIC LICENSE v2 using the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), CryptX, Crypt::FileHandle, Crypt::Cipher::AES, Crypt::Blowfish, Crypt::CAST5, Crypt::DES, Crypt::IDEA, Crypt::Rijndael</p>
