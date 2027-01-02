---
title: "Data::Serializer::Raw(3)"
name: "data-serializer-raw"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-serializer-raw/"
description: "Data::Serializer::Raw – Provides unified raw interface to perl serializers"
---

<p>Data::Serializer::Raw – Provides unified raw interface to perl serializers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Serializer::Raw;
                
  $obj = Data::Serializer::Raw-&gt;new();
                
  $obj = Data::Serializer::Raw-&gt;new(serializer =&gt; 'Storable');
  $serialized = $obj-&gt;serialize({a =&gt; [1,2,3],b =&gt; 5});
  $deserialized = $obj-&gt;deserialize($serialized);
  print "$deserialized-&gt;{b}\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides a unified interface to the various serializing modules currently available.</p>
<p>This is a straight pass through to the underlying serializer, nothing else is done. (no encoding, encryption, compression, etc)</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Please see <b>Data::Serializer::Cookbook</b>(3)</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - constructor</dt> 
<dd> <pre>  $obj = Data::Serializer::Raw-&gt;new();
  $obj = Data::Serializer::Raw-&gt;new(
                         serializer =&gt; 'Data::Dumper',
                           options  =&gt; {},
                        );
    </pre> <p><b>new</b> is the constructor object for Data::Serializer::Raw objects.</p> </dd>
</dl> <ul> <li>The default <i>serializer</i> is &quot;Data::Dumper&quot;</li> <li>The default <i>options</i> is &quot;{}&quot; (pass nothing on to serializer)</li>
</ul> 
<dl> 
<dt><b>serialize</b> - serialize reference</dt> 
<dd> <pre>  $serialized = $obj-&gt;serialize({a =&gt; [1,2,3],b =&gt; 5});
    </pre> <p>This is a straight pass through to the underlying serializer, nothing else is done. (no encoding, encryption, compression, etc)</p> </dd> 
<dt><b>deserialize</b> - deserialize reference</dt> 
<dd> <pre>  $deserialized = $obj-&gt;deserialize($serialized);
    </pre> <p>This is a straight pass through to the underlying serializer, nothing else is done. (no encoding, encryption, compression, etc)</p> </dd> 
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
<dt><b>options</b> - pass options through to underlying serializer</dt> 
<dd>Currently is only supported by <b>Config::General</b>(3), and <b>XML::Dumper</b>(3).  <pre>  my $obj = Data::Serializer::Raw-&gt;new(serializer =&gt; 'Config::General',
                                  options    =&gt; {
                                             -LowerCaseNames       =&gt; 1,
                                             -UseApacheInclude     =&gt; 1,
                                             -MergeDuplicateBlocks =&gt; 1,
                                             -AutoTrue             =&gt; 1,
                                             -InterPolateVars      =&gt; 1
                                                },
                                              ) or die &quot;$!\n&quot;;
  or
  my $obj = Data::Serializer::Raw-&gt;new(serializer =&gt; 'XML::Dumper',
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
<p>http://neil-neely.blogspot.com/</p> <h2>BUGS</h2>
<p>Please report all bugs here:</p>
<p>http://rt.cpan.org/Public/Dist/Display.html?Name=Data-Serializer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2011 Neil Neely. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
<p>See http://www.perl.com/language/misc/Artistic.html</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Peter Makholm took the time to profile <b>Data::Serializer</b>(3) and pointed out the value of having a very lean implementation that minimized overhead and just used the raw underlying serializers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Data::Serializer</b>(3).</p>
