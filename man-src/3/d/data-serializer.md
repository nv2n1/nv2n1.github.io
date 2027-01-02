---
title: "Data::Serializer(3)"
name: "data-serializer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-serializer/"
description: "Data::Serializer:: – Modules that serialize data structures"
---

<p>Data::Serializer:: – Modules that serialize data structures</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Serializer;
  
  $obj = Data::Serializer-&gt;new();
  $obj = Data::Serializer-&gt;new(
                          serializer =&gt; 'Storable',
                          digester   =&gt; 'MD5',
                          cipher     =&gt; 'DES',
                          secret     =&gt; 'my secret',
                          compress   =&gt; 1,
                        );
  $serialized = $obj-&gt;serialize({a =&gt; [1,2,3],b =&gt; 5});
  $deserialized = $obj-&gt;deserialize($serialized);
  print "$deserialized-&gt;{b}\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides a unified interface to the various serializing modules currently available. Adds the functionality of both compression and encryption.</p>
<p>By default <b>Data::Serializer</b>(3) adds minor metadata and encodes serialized data structures in it's own format. If you are looking for a simple unified pass through interface to the underlying serializers then look into <b>Data::Serializer::Raw</b>(3) that comes bundled with <b>Data::Serializer</b>(3).</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Please see <b>Data::Serializer::Cookbook</b>(3)</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - constructor</dt> 
<dd> <pre>  $obj = Data::Serializer-&gt;new();
  $obj = Data::Serializer-&gt;new(
                         serializer =&gt; 'Data::Dumper',
                         digester   =&gt; 'SHA-256',
                         cipher     =&gt; 'Blowfish',
                         secret     =&gt; undef,
                         portable   =&gt; '1',
                         compress   =&gt; '0',
                   serializer_token =&gt; '1',
                           options  =&gt; {},
                        );
    </pre> <p><b>new</b> is the constructor object for <b>Data::Serializer</b>(3) objects.</p> </dd>
</dl> <ul> <li>The default <i>serializer</i> is &quot;Data::Dumper&quot;</li> <li>The default <i>digester</i> is &quot;SHA-256&quot;</li> <li>The default <i>cipher</i> is &quot;Blowfish&quot;</li> <li>The default <i>secret</i> is &quot;undef&quot;</li> <li>The default <i>portable</i> is 1</li> <li>The default <i>encoding</i> is &quot;hex&quot;</li> <li>The default <i>compress</i> is 0</li> <li>The default <i>compressor</i> is &quot;Compress::Zlib&quot;</li> <li>The default <i>serializer_token</i> is 1</li> <li>The default <i>options</i> is &quot;{}&quot; (pass nothing on to serializer)</li>
</ul> 
<dl> 
<dt><b>serialize</b> - serialize reference</dt> 
<dd> <pre>  $serialized = $obj-&gt;serialize({a =&gt; [1,2,3],b =&gt; 5});
    </pre> <p>Serializes the reference specified.</p> <p>Will compress if compress is a true value.</p> <p>Will encrypt if secret is defined.</p> </dd> 
<dt><b>deserialize</b> - deserialize reference</dt> 
<dd> <pre>  $deserialized = $obj-&gt;deserialize($serialized);
    </pre> <p>Reverses the process of serialization and returns a copy of the original serialized reference.</p> </dd> 
<dt><b>freeze</b> - synonym for serialize</dt> 
<dd> <pre>  $serialized = $obj-&gt;freeze({a =&gt; [1,2,3],b =&gt; 5});
    </pre> </dd> 
<dt><b>thaw</b> - synonym for deserialize</dt> 
<dd> <pre>  $deserialized = $obj-&gt;thaw($serialized);
    </pre> </dd> 
<dt><b>raw_serialize</b> - serialize reference in raw form</dt> 
<dd> <pre>  $serialized = $obj-&gt;raw_serialize({a =&gt; [1,2,3],b =&gt; 5});
    </pre> <p>This is a straight pass through to the underlying serializer, nothing else is done. (no encoding, encryption, compression, etc)</p> <p>If you desire this functionality you should look at <b>Data::Serializer::Raw</b>(3) instead, it is faster and leaner.</p> </dd> 
<dt><b>raw_deserialize</b> - deserialize reference in raw form</dt> 
<dd> <pre>  $deserialized = $obj-&gt;raw_deserialize($serialized);
    </pre> <p>This is a straight pass through to the underlying serializer, nothing else is done. (no encoding, encryption, compression, etc)</p> <p>If you desire this functionality you should look at <b>Data::Serializer::Raw</b>(3) instead, it is faster and leaner.</p> </dd> 
<dt><b>secret</b> - specify secret for use with encryption</dt> 
<dd> <pre>  $obj-&gt;secret('mysecret');
    </pre> <p>Changes setting of secret for the <b>Data::Serializer</b>(3) object. Can also be set in the constructor. If specified than the object will utilize encryption.</p> </dd> 
<dt><b>portable</b> - encodes/decodes serialized data</dt> 
<dd>Uses <b>encoding</b> method to ascii armor serialized data <p>Aids in the portability of serialized data.</p> </dd> 
<dt><b>compress</b> - compression of data</dt> 
<dd>Compresses serialized data. Default is not to use it. Will compress if set to a true value <br/> $obj-&gt;<b><a href="/docs/linux/man/1-compress/">compress</a></b>(1);</dd> 
<dt><b>raw</b> - all calls to serializer and deserializer will automatically use raw mode</dt> 
<dd>Setting this to a true value will force serializer and deserializer to work in raw mode (see raw_serializer and raw_deserializer). The default is for this to be off. <p>If you desire this functionality you should look at <b>Data::Serializer::Raw</b>(3) instead, it is faster and leaner.</p> </dd> 
<dt><b>serializer</b> - change the serializer</dt> 
<dd>Currently supports the following serializers:</dd>
</dl> <dl> 
<dt><b>Bencode</b>(3)</dt> 
 
<dt><b>Convert::Bencode</b>(3)</dt> 
 
<dt><b>Convert::Bencode_XS</b>(3)</dt> 
 
<dt><b>Config::General</b>(3)</dt> 
 
<dt><b>Data::Denter</b>(3)</dt> 
 
<dt><b>Data::Dumper</b>(3)</dt> 
 
<dt><b>Data::Taxi</b>(3)</dt> 
 
<dt><b>FreezeThaw</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-json/">JSON</a></b>(3)</dt> 
 
<dt><b>JSON::Syck</b>(3)</dt> 
 
<dt><b>PHP::Serialization</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3)</dt> 
 
<dt><b>XML::Dumper</b>(3)</dt> 
 
<dt><b>XML::Simple</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-yaml/">YAML</a></b>(3)</dt> 
 
<dt><b>YAML::Syck</b>(3)</dt> 

</dl> <p>Default is to use Data::Dumper.</p>
<p>Each serializer has its own caveat's about usage especially when dealing with cyclical data structures or CODE references. Please see the appropriate documentation in those modules for further information.</p> <dl> 
<dt><b>cipher</b> - change the cipher method</dt> 
<dd>Utilizes <b>Crypt::CBC</b>(3) and can support any cipher method that it supports.</dd> 
<dt><b>digester</b> - change digesting method</dt> 
<dd>Uses <b><a href="/docs/linux/man/3-digest/">Digest</a></b>(3) so can support any digesting method that it supports. Digesting function is used internally by the encryption routine as part of data verification.</dd> 
<dt><b>compressor</b> - changes compresing module</dt> 
<dd>Currently <b>Compress::Zlib</b>(3) and <b>Compress::PPMd</b>(3) are the only options</dd> 
<dt><b>encoding</b> - change encoding method</dt> 
<dd>Encodes data structure in ascii friendly manner. Currently the only valid options are hex, or b64. <p>The b64 option uses Base64 encoding provided by <b>MIME::Base64</b>(3), but strips out newlines.</p> </dd> 
<dt><b>serializer_token</b> - add usage hint to data</dt> 
<dd><b>Data::Serializer</b>(3) prepends a token that identifies what was used to process its data. This is used internally to allow runtime determination of how to extract serialized data. Disabling this feature is not recommended. (Use <b>Data::Serializer::Raw</b>(3) instead).</dd> 
<dt><b>options</b> - pass options through to underlying serializer</dt> 
<dd>Currently is only supported by <b>Config::General</b>(3), and <b>XML::Dumper</b>(3).  <pre>  my $obj = Data::Serializer-&gt;new(serializer =&gt; 'Config::General',
                                  options    =&gt; {
                                             -LowerCaseNames       =&gt; 1,
                                             -UseApacheInclude     =&gt; 1,
                                             -MergeDuplicateBlocks =&gt; 1,
                                             -AutoTrue             =&gt; 1,
                                             -InterPolateVars      =&gt; 1
                                                },
                                              ) or die &quot;$!\n&quot;;
  or
  my $obj = Data::Serializer-&gt;new(serializer =&gt; 'XML::Dumper',
                                  options    =&gt; { dtd =&gt; 1, }
                                  ) or die &quot;$!\n&quot;;
    </pre> </dd> 
<dt><b>store</b> - serialize data and write it to a file (or file handle)</dt> 
<dd> <pre>  $obj-&gt;store({a =&gt; [1,2,3],b =&gt; 5},$file, [$mode, $perm]);
  or 
  $obj-&gt;store({a =&gt; [1,2,3],b =&gt; 5},$fh);
    </pre> <p>Serializes the reference specified using the <b>serialize</b> method and writes it out to the specified file or filehandle.</p> <p>If a file path is specified you may specify an optional mode and permission as the next two arguments. See IO::File for examples.</p> <p>Trips an exception if it is unable to write to the specified file.</p> </dd> 
<dt><b>retrieve</b> - read data from file (or file handle) and return it after deserialization</dt> 
<dd> <pre>  my $ref = $obj-&gt;retrieve($file);
  or 
  my $ref = $obj-&gt;retrieve($fh);
    </pre> <p>Reads first line of supplied file or filehandle and returns it deserialized.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Neil Neely &lt;<i>neil@neely.cx</i>&gt;.</p>
<p>Feature requests are certainly welcome.</p>
<p>http://neil-neely.blogspot.com/</p> <h2>BUGS</h2>
<p>Please report all bugs here:</p>
<p>http://rt.cpan.org/Public/Dist/Display.html?Name=Data-Serializer</p> <h2>TODO</h2>
<p>Extend the persistent framework. Perhaps <b>Persistent::Base</b>(3) framework would be useful to explore further. Volunteers for putting this together would be welcome.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2001-2020 Neil Neely. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
<p>See http://www.perl.com/language/misc/Artistic.html</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Gurusamy Sarathy and Raphael Manfredi for writing <b><a href="/docs/linux/man/3-mldbm/">MLDBM</a></b>(3), the module which inspired the creation of <b>Data::Serializer</b>(3).</p>
<p>And thanks to all of you who have provided the feedback that has improved this module over the years.</p>
<p>In particular I'd like to thank Florian Helmberger, for the numerous suggestions and bug fixes.</p> <h2>DEDICATION</h2>
<p>This module is dedicated to my beautiful wife Erica.</p> <h2>REPOSITORY</h2>
<p>&lt;http://github.com/neilneely/Data-Serializer/&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>Bencode</b>(3)</dt> 
 
<dt><b>Convert::Bencode</b>(3)</dt> 
 
<dt><b>Convert::Bencode_XS</b>(3)</dt> 
 
<dt><b>Config::General</b>(3)</dt> 
 
<dt><b>Data::Denter</b>(3)</dt> 
 
<dt><b>Data::Dumper</b>(3)</dt> 
 
<dt><b>Data::Taxi</b>(3)</dt> 
 
<dt><b>FreezeThaw</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-json/">JSON</a></b>(3)</dt> 
 
<dt><b>JSON::Syck</b>(3)</dt> 
 
<dt><b>PHP::Serialization</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3)</dt> 
 
<dt><b>XML::Dumper</b>(3)</dt> 
 
<dt><b>XML::Simple</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-yaml/">YAML</a></b>(3)</dt> 
 
<dt><b>YAML::Syck</b>(3)</dt> 
 
<dt><b>Compress::Zlib</b>(3)</dt> 
 
<dt><b>Compress::PPMd</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-digest/">Digest</a></b>(3)</dt> 
 
<dt><b>Digest::SHA</b>(3)</dt> 
 
<dt><b>Crypt::CBC</b>(3)</dt> 
 
<dt><b>MIME::Base64</b>(3)</dt> 
 
<dt><b>IO::File</b>(3)</dt> 
 
<dt><b>Data::Serializer::Config::Wrest</b>(3) - adds supports for <b>Config::Wrest</b>(3)</dt> 

</dl>
