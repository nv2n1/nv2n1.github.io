---
title: "Convert::PEM(3)"
name: "convert-pem"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-pem/"
description: "Convert::PEM – Read/write encrypted ASN.1 PEM files"
---

<p>Convert::PEM – Read/write encrypted ASN.1 PEM files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Convert::PEM;
    my $pem = Convert::PEM-&gt;new(
                   Name =&gt; "DSA PRIVATE KEY",
                   Macro =&gt; "DSAPrivateKey",
                   ASN =&gt; qq(
                       DSAPrivateKey SEQUENCE {
                           version INTEGER,
                           p INTEGER,
                           q INTEGER,
                           g INTEGER,
                           pub_key INTEGER,
                           priv_key INTEGER
                       }
                  ));
    my $keyfile = 'private-key.pem';
    my $pwd = 'foobar';
    my $pkey = $pem-&gt;read(
                   Filename =&gt; $keyfile,
                   Password =&gt; $pwd
             );
    $pem-&gt;write(
                   Content  =&gt; $pkey,
                   Password =&gt; $pwd,
                   Filename =&gt; $keyfile
             );</code></pre><h2>DESCRIPTION</h2>
<p><i>Convert::PEM</i> reads and writes PEM files containing ASN.1-encoded objects. The files can optionally be encrypted using a symmetric cipher algorithm, such as 3DES. An unencrypted PEM file might look something like this:</p>

<pre>    -----BEGIN DH PARAMETERS-----
    MB4CGQDUoLoCULb9LsYm5+/WN992xxbiLQlEuIsCAQM=
    -----END DH PARAMETERS-----
</pre>
<p>The string beginning &quot;MB4C...&quot; is the Base64-encoded, ASN.1-encoded &quot;object.&quot;</p>
<p>An encrypted file would have headers describing the type of encryption used, and the initialization vector:</p>

<pre>    -----BEGIN DH PARAMETERS-----
    Proc-Type: 4,ENCRYPTED
    DEK-Info: DES-EDE3-CBC,C814158661DC1449
    AFAZFbnQNrGjZJ/ZemdVSoZa3HWujxZuvBHzHNoesxeyqqidFvnydA==
    -----END DH PARAMETERS-----
</pre>
<p>The two headers (&quot;Proc-Type&quot; and &quot;DEK-Info&quot;) indicate information about the type of encryption used, and the string starting with &quot;AFAZ...&quot; is the Base64-encoded, encrypted, ASN.1-encoded contents of this &quot;object.&quot;</p>
<p>The initialization vector (&quot;C814158661DC1449&quot;) is chosen randomly.</p> <h2>USAGE</h2> <h3>$pem = Convert::PEM-&gt;new( %arg )</h3>
<p>Constructs a new <i>Convert::PEM</i> object designed to read/write an object of a specific type (given in <i>%arg</i><i></i>, see below). Returns the new object on success, &quot;undef&quot; on failure (see <i>ERROR HANDLING</i> for details).</p>
<p><i>%arg</i><i></i> can contain:</p>
<ul> <li>Name <p>The name of the object; when decoding a PEM-encoded stream, the name in the encoding will be checked against the value of <i>Name</i>. Similarly, when encoding an object, the value of <i>Name</i> will be used as the name of the object in the PEM-encoded content. For example, given the string &quot;FOO BAR&quot;, the output from <i>encode</i> will start with a header like:</p>  <pre>    -----BEGIN FOO BAR-----
    </pre> <p><i>Name</i> is a required argument.</p> </li> <li>ASN <p>An ASN.1 description of the content to be either encoded or decoded.</p> <p><i>ASN</i> is an optional argument.</p> </li> <li>Macro <p>If your ASN.1 description (in the <i>ASN</i> parameter) includes more than one ASN.1 macro definition, you will want to use the <i>Macro</i> parameter to specify which definition to use when encoding/decoding objects. For example, if your ASN.1 description looks like this:</p>  <pre>    Foo ::= SEQUENCE {
        x INTEGER,
        bar Bar
    }
    Bar ::= INTEGER
    </pre> <p>If you want to encode/decode a &quot;Foo&quot; object, you will need to tell <i>Convert::PEM</i> to use the &quot;Foo&quot; macro definition by using the <i>Macro</i> parameter and setting the value to &quot;Foo&quot;.</p> <p><i>Macro</i> is an optional argument when an ASN.1 description is provided.</p> </li> <li>InForm <p>Specify what type of file to expect when using the <i>read</i> method. Value may be either <b>PEM</b> or <b>DER</b>. Default is &quot;PEM&quot;.</p> <p>If &quot;DER&quot; is specified, encryption options are ignored when using the <i>read</i> method and file is read as an unencrypted blob. This option does not affect the <i>decode</i> behavior.</p> <p><i>InForm</i> is an optional argument.</p> </li> <li>OutForm <p>Specify what type of file the <i>write</i> method should output. Value may be either <b>PEM</b> or <b>DER</b>. Default is &quot;PEM&quot;.</p> <p>If &quot;DER&quot; is specified, encryption options are ignored when using the <i>write</i> method and the file is written as an uncrypted blob. This option does not affect the <i>encode</i> behavior.</p> <p><i>OutForm</i> is an optional argument.</p> </li>
</ul> <h3>$obj = $pem-&gt;decode(%args)</h3>
<p>Decodes, and, optionally, decrypts a PEM file, returning the object as decoded by <i>Convert::ASN1</i>. The difference between this method and <i>read</i> is that <i>read</i> reads the contents of a PEM file on disk; this method expects you to pass the PEM contents as an argument.</p>
<p>If an error occurs while reading the file or decrypting/decoding the contents, the function returns <i>undef</i>, and you should check the error message using the <i>errstr</i> method (below).</p>
<p><i>%args</i><i></i> can contain:</p>
<ul> <li>Content <p>The PEM contents.</p> </li> <li>Password <p>The password with which the file contents were encrypted.</p> <p>If the file is encrypted, this is a mandatory argument (well, it's not strictly mandatory, but decryption isn't going to work without it). Otherwise it's not necessary.</p> </li>
</ul> <h3>$blob = $pem-&gt;encode(%args)</h3>
<p>Constructs the contents for the PEM file from an object: ASN.1-encodes the object, optionally encrypts those contents.</p>
<p>Returns <i>undef</i> on failure (encryption failure, file-writing failure, etc.); in this case you should check the error message using the <i>errstr</i> method (below). On success returns the constructed PEM string.</p>
<p><i>%args</i><i></i> can contain:</p>
<ul> <li>Content <p>This method requires either Content or DER. An error will be generated if one of these arguments are not present.</p> <p>A hash reference that will be passed to <i>Convert::ASN1::encode</i>, and which should correspond to the ASN.1 description you gave to the <i>new</i> method. The hash reference should have the exact same format as that returned from the <i>read</i> method.</p> <p>This is required unless DER is specified.</p> </li> <li>DER <p>A string containing actual binary of the contents to be encoded. This bypasses ASN.1 encoding.</p> <p>May be used in lieu of Content. If specified, will override Content.</p> </li> <li>Password <p>A password used to encrypt the contents of the PEM file. This is an optional argument; if not provided the contents will be unencrypted.</p> </li> <li>Cipher <p>The Cipher to use if a password is provided. This is an optional argument; if not provided, the default of <b>DES-EDE3-CBC</b> will be used or the cipher configured is <b>$Convert::PEM::DefaultCipher</b><b></b>. See below for a list of supported ciphers.</p> </li>
</ul> <h3>$obj = $pem-&gt;read(%args)</h3>
<p>Reads, decodes, and, optionally, decrypts a PEM file, returning the object as decoded by <i>Convert::ASN1</i> (or binary blob if ASN.1 description was not provided). This is implemented as a wrapper around <i>decode</i>, with the bonus of reading the PEM file from disk for you.</p>
<p>If an error occurs while reading the file or decrypting/decoding the contents, the function returns <i>undef</i>, and you should check the error message using the <i>errstr</i> method (below).</p>
<p>In addition to the arguments that can be passed to the <i>decode</i> method (minus the <i>Content</i> argument), <i>%args</i><i></i> can contain:</p>
<ul> <li>Filename <p>The location of the PEM file that you wish to read.</p> </li> <li>InForm <p>Specify what file type to read. Description can be found under <i>new</i> method. If specified, will override InForm provided in <i>new</i> method.</p> </li>
</ul> <h3>$pem-&gt;write(%args)</h3>
<p>Constructs the contents for the PEM file from an object: ASN.1-encodes the object, optionally encrypts those contents; then writes the file to disk. This is implemented as a wrapper around <i>encode</i>, with the bonus of writing the file to disk for you.</p>
<p>Returns <i>undef</i> on failure (encryption failure, file-writing failure, etc.); in this case you should check the error message using the <i>errstr</i> method (below). On success returns the constructed PEM string.</p>
<p>In addition to the arguments for <i>encode</i>, <i>%args</i><i></i> can contain:</p>
<ul> <li>Filename <p>The location on disk where you'd like the PEM file written.</p> </li> <li>OutForm <p>Specify format to write out. Description can be found under <i>new</i> method. If specified, will override OutForm provided in <i>new</i> method.</p> </li>
</ul> <h3>$pem-&gt;from_der(%args)</h3>
<p>Method used internally, but may be accessed directly decode an ASN.1 string into a perl structure object. If the Convert::PEM object has no ASN.1 definition, this method has no effect.</p>
<ul> <li>DER <p>Binary string to convert to an object.</p> <p>This option is required.</p> </li> <li>Macro <p>If the object has an ASN definition, a Macro may be specified. If specified, it will override the object's Macro if one exists.</p> <p>Macro is an optional argument.</p> </li>
</ul> <h3>$pem-&gt;to_der(%args)</h3>
<p>Method used internally, but may be accessed directly to encode Content into binary data. If the Convert::PEM object has no ASN.1 definition, this method has no effect.</p>
<ul> <li>Content <p>An object to be ASN.1 encoded to a binary string.</p> </li> <li>Macro <p>If the object has an ASN definition, a Macro may be specified. If specified, it will override the object's Macro if one exists.</p> <p>Macro is an optional argument.</p> </li>
</ul> <h3>$pem-&gt;errstr</h3>
<p>Returns the value of the last error that occurred. This should only be considered meaningful when you've received <i>undef</i> from one of the functions above; in all other cases its relevance is undefined.</p> <h3>$pem-&gt;asn</h3>
<p>Returns the <i>Convert::ASN1</i> object used internally to decode and encode ASN.1 representations. This is useful when you wish to interact directly with that object; for example, if you need to call <i>configure</i> on that object to set the type of big-integer class to be used when decoding/encoding big integers:</p>

<pre>    $pem-&gt;asn-&gt;configure( decode =&gt; { bigint =&gt; 'Math::Pari' },
                          encode =&gt; { bigint =&gt; 'Math::Pari' } );
</pre> <h3>$pem-&gt;inform</h3>
<p>Retruns the <i>InForm</i> configured for the object.</p> <h3>$pem-&gt;outform</h3>
<p>Retruns the <i>OutForm</i> configured for the object.</p> <h3>$pem-&gt;cipher</h3>
<p>Returns the <i>Cipher</i> configured for the object.</p> <h3>$pem-&gt;name</h3>
<p>Returns the PEM <i>Name</i> of the object.</p> <h2>CONFIGURATION</h2>
<p>To support any encryption/decryption, the appropriate cipher module needs to be installed.</p>
<p>Some settings may be viewed or configured through variables or methods.</p>
<p>Configuration settings are global to the package. If a setting is changed, it affects all Convert::PEM objects.</p> <h3>$Convert::PEM::DefaultCipher <i>or</i> $OBJ-&gt;DefaultCipher(<i>[NEW_CIPHER]</i>)</h3>
<p>Used to configure a default cipher when writing to the disk. When using the method form &quot; $OBJ-&quot;DefaultCipher([NEW_CIPHER]) &gt;, if NEW_CIPHER is not specified, will return the current setting. If the specified cipher is not recognized/valid, an error will be raised.</p>
<p>To list supported ciphers, use &quot;Convert::PEM::list_ciphers&quot;. Here is a list of supported Ciphers:</p>
<ul> <li>DES-CBC</li> <li>DES-EDE3-CBC</li> <li>AES-128-CBC</li> <li>AES-192-CBC</li> <li>AES-256-CBC</li> <li>CAMELLIA-128-CBC</li> <li>CAMELLIA-192-CBC</li> <li>CAMELLIA-256-CBC</li> <li>IDEA-CBC</li> <li>SEED-CBC</li>
</ul> <h3>Convert::PEM-&gt;has_cipher(<i></i><i>$cipher_name</i><i></i>)</h3>
<p>Will see if the cipher is supported and is configured with an encryption module.</p> <h3>Convert::PEM-&gt;has_cipher_module(<i></i><i>$cipher_name</i><i></i>)</h3>
<p>Will see if the cipher is supported and if the configured encryption module is usable. If it is not usable, will return &quot;undef&quot;. If it is usable, will return the name of the cipher module.</p> <h3>Convert::PEM-&gt;set_cipher_module($cipher,$module[,$all])</h3>
<p>This function/method is used to specify a module name for a supported cipher. It accepts 2 or 3 arguments.</p>

<pre>    Convert::PEM-&gt;set_cipher_module(&lt;cipher_name&gt;, &lt;module_name&gt;[,0])
    or
    $OBJ-&gt;set_cipher_module(&lt;cipher_name&gt;, &lt;module_name&gt;[,0])
</pre>
<dl> 
<dt>&quot;cipher_name&quot;</dt> 
<dd>A supported cipher name. Use <b>Convert::PEM::list_ciphers()</b> to retrieve a list of supported ciphers.</dd> 
<dt>&quot;module_name&quot;</dt> 
<dd>A cipher module. The module must support the following methods:  <pre>    $cipher_object = Cipher-&gt;new($key)
    $cipher_object-&gt;encrypt($plaintext)
    $cipher_object-&gt;decrypt($ciphertext)
    $cipher_object-&gt;blocksize()
    </pre> </dd> 
<dt>&quot;all&quot;</dt> 
<dd>An optional boolean argument. If true will replace the modules for all supported ciphers matching the cipher being set. Default is true. If setting a cipher, only set this to false if it is desired to use a separate cipher for different key lengths of the same algorithm.</dd>
</dl> <h3>Convert::PEM-&gt;list_cipher_modules([$cipher_name])</h3>
<p>If a <i>cipher_name</i> is provided, will return the module configured for the matching cipher name or &quot;undef&quot; if cipher is not supported. If <i>cipher_name</i> is not provided, will return a list of modules names configured as an array in array context or as a colon separated list in scalar context.</p>
<p>Here is a list of the cipher modules used by default.</p>
<ul> <li>Crypt::DES</li> <li>Crypt::DES_EDE3</li> <li>Crypt::Rijndael - &quot;AES-128-CBC, AES-192-CBC and AES-256-CBC&quot;</li> <li>Crypt::Camellia - &quot;CAMELLIA-128-CBC, CAMELLIA-192-CBC and CAMELLIA-256-CBC&quot;</li> <li>Crypt::IDEA</li> <li>Crypt::SEED</li>
</ul> <h2>ERROR HANDLING</h2>
<p>If an error occurs in any of the above methods, the method will return &quot;undef&quot;. You should then call the method <i>errstr</i> to determine the source of the error:</p>

<pre>    $pem-&gt;errstr
</pre>
<p>In the case that you do not yet have a <i>Convert::PEM</i> object (that is, if an error occurs while creating a <i>Convert::PEM</i> object), the error can be obtained as a class method:</p>

<pre>    Convert::PEM-&gt;errstr
</pre>
<p>For example, if you try to decode an encrypted object, and you do not give a passphrase to decrypt the object:</p>

<pre>    my $obj = $pem-&gt;read( Filename =&gt; &quot;encrypted.pem&quot; )
        or die &quot;Decryption failed: &quot;, $pem-&gt;errstr;
</pre> <h2>LICENSE</h2>
<p>Convert::PEM is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>Except where otherwise noted, Convert::PEM is Copyright Benjamin Trott, cpan@stupidfool.org. All rights reserved.</p>
