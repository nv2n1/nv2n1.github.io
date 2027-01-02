---
title: "Data::Serializer::Cookbook(3)"
name: "data-serializer-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-serializer-cookbook/"
description: "Cookbook – Examples of how to use Data::Serializer"
---

<p>Cookbook – Examples of how to use Data::Serializer</p> <h2>DESCRIPTION</h2>
<p><b>Data::Serializer::Cookbook</b> is a collection of solutions for using <b>Data::Serializer</b>.</p> <h2>CONVENTIONS</h2>
<p>Unless otherwise specified, all examples can be assumed to begin with:</p>

<pre>  use Data::Serializer;
  my $serializer = Data::Serializer-&gt;new();
</pre>
<p>Some examples will show different arguments to the <b>new</b> method, where specified simply use that line instead of the simple form above.</p> <h2>CONVENTIONS for Raw Access</h2>
<p>Fort hose who want a straight pass through to the underlying serializer, where nothing else is done (no encoding, encryption, compression, etc) there is <b>Data::Serializer::Raw</b>(3).</p>
<p>These begin like this:</p>

<pre>  use Data::Serializer::Raw;
  my $raw_serializer = Data::Serializer::Raw-&gt;new();
</pre> <h2>Encrypting your data</h2>
<p>You wish to encrypt your data structure, so that it can only be decoded by someone who shares the same key.</p> <h3>Solution</h3>
<pre>  $serializer-&gt;secret('mysecret');
  my $encrypted_hashref = $serializer-&gt;serializer($hash);
  ... (in other program) ...
  $serializer-&gt;secret('mysecret');
  my $clear_hash = $serializer-&gt;deserializer($encrypted_hash);
</pre>
<p>Note: You will have to have the Crypt::CBC module installed for this to work.</p> <h2>Compressing your data</h2>
<p>You wish to compress your data structure to cut down on how much disk space it will take up.</p> <h3>Solution</h3>
<pre>  $serializer-&gt;compress(1);
  my $compressed_hashref = $serializer-&gt;serializer($hash);
  ... (in other program) ...
  my $clear_hash = $serializer-&gt;deserializer($compressed_hash);
</pre>
<p>Note: You will have to have the Compress::Zlib module installed for this to work. Your mileage will vary dramatically depending on what serializer you use. Some serializers are already fairly compact.</p> <h2>You want to read in data serialized outside of Data::Serializer</h2>
<p>You need to write a program that can read in data serialized in a format other than Data::Serializer. For example you need to be able to be able to process data serialized by XML::Dumper.</p> <h3>Solution</h3>
<pre>  use Data::Serializer::Raw;
  my $xml_raw_serializer = Data::Serializer::Raw-&gt;(serializer =&gt; 'XML::Dumper');
  my $hash_ref = $xml_raw_serializer-&gt;deserialize($xml_data);
</pre> <h2>You want to write serialized data in a form understood outside of Data::Serializer</h2>
<p>You need to write a program that can write out data in a format other than Data::Serializer. Or said more generically you need to write out data in the format native to the underlying serializer. For our example we will be exporting data using XML::Dumper format.</p> <h3>Solution</h3>
<pre>  ues Data::Serializer::Raw;
  my $xml_raw_serializer = Data::Serializer::Raw-&gt;(serializer =&gt; 'XML::Dumper');
  my $xml_data = $xml_raw_serializer-&gt;serialize($hash_ref);
</pre> <h2>You want to convert data between two different serializers native formats</h2>
<p>You have data serialized by php that you want to convert to xml for use by other programs.</p> <h3>Solution</h3>
<pre>  use Data::Serializer::Raw;
  my $xml_raw_serializer = Data::Serializer::Raw-&gt;(serializer =&gt; 'XML::Dumper');
  my $php_raw_serializer = Data::Serializer::Raw-&gt;(serializer =&gt; 'PHP::Serialization');
  my $hash_ref = $php_raw_serializer-&gt;deserialize($php_data);
  my $xml_data = $xml_raw_serializer-&gt;serialize($hash_ref);
</pre> <h2>Keeping data persistent between executions of a program.</h2>
<p>You have a program that you run every 10 minutes, it uses SNMP to pull some counters from one of your routers. You want your program to keep the counters from the last run so that it can see how much traffic has passed over a link since it last ran.</p> <h3>Solution</h3>
<pre>  # path to store our serialized data
  # be paranoid, use full paths
  my $last_run_datafile = '/full/path/to/file/lastrun.data';
  #We keep our data as a hash reference
  my $last_data = $serializer-&gt;retrieve($last_run_datafile);
  
  #Pull in our new data through 'pull_data()';
  my $new_data = query_router($router);
  #run comparison code
  run_comparison($last_data,$new_data);
  $serializer-&gt;store($new_data);
</pre> <h2>AUTHOR</h2>
<p>Neil Neely &lt;<i>neil@neely.cx</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2011 Neil Neely. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>Data::Serializer</b>(3)</dt> 
 
<dt><b>Data::Serializer::Raw</b>(3)</dt> 

</dl>
