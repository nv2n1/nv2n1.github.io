---
title: "IO::Compress::Brotli(3)"
name: "io-compress-brotli"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-compress-brotli/"
description: "IO::Compress::Brotli – Write Brotli buffers/streams"
---

<p>IO::Compress::Brotli – Write Brotli buffers/streams</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Compress::Brotli;
  # compress a buffer
  my $encoded = bro $encoded;
  # compress a stream
  my $bro = IO::Compress::Brotli-&gt;create;
  while(have_input()) {
     my $block = get_input_block();
     my $encoded_block = $bro-&gt;compress($block);
     handle_output_block($encoded_block);
  }
  # Need to finish the steam
  handle_output_block($bro-&gt;finish());</code></pre><h2>DESCRIPTION</h2>
<p>IO::Compress::Brotli is a module that compressed Brotli buffers and streams. Despite its name, it is not a subclass of IO::Compress::Base and does not implement its interface. This will be rectified in a future release.</p> <h3>One-shot interface</h3>
<p>If you have the whole buffer in a Perl scalar use the <b>bro</b> function.</p>
<dl> 
<dt><b>bro</b>(<i>$input</i><i></i>, <i></i><i>$quality</i><i></i>, <i></i><i>$window</i><i></i>)</dt> 
<dd>Takes a whole uncompressed buffer as input and returns the compressed data using the supplied quality and window parameters. If quality and window parameters are not supplied, default values are used (as described under the object-oriented interface). <p>Exported by default.</p> </dd>
</dl> <h3>Streaming interface</h3>
<p>If you want to process the data in blocks use the object oriented interface. The available methods are:</p>
<dl> 
<dt>IO::Compress::Brotli-&gt;<b>create</b></dt> 
<dd>Returns a IO::Compress::Brotli instance. Please note that a single instance cannot be used to decompress multiple streams.</dd> 
<dt>$bro-&gt;<b>window</b>(<i>$window</i><i></i>)</dt> 
<dd>Sets the window parameter on the brotli encoder. Defaults to BROTLI_DEFAULT_WINDOW (22).</dd> 
<dt>$bro-&gt;<b>quality</b>(<i>$quality</i><i></i>)</dt> 
<dd>Sets the quality paremeter on the brotli encoder. Defaults to BROTLI_DEFAULT_QUALITY (11).</dd> 
<dt>$bro-&gt;<b>mode</b>(<i>$mode</i><i></i>)</dt> 
<dd>Sets the brotli encoder mode, which can be any of &quot;generic&quot;, &quot;text&quot; or &quot;font&quot;. Defaults to &quot;generic&quot;.</dd> 
<dt>$bro-&gt;<b>compress</b>(<i>$block</i><i></i>)</dt> 
<dd>Takes the a block of uncompressed data and returns a block of compressed data. Dies on error.</dd> 
<dt>$bro-&gt;<b>flush</b>()</dt> 
<dd>Flushes any pending output from the encoder.</dd> 
<dt>$bro-&gt;<b>finish</b>()</dt> 
<dd>Tells the encoder to start the finish operation, and flushes any remaining compressed output. <p>Once finish is called, the encoder cannot be used to compress any more content.</p> <p><b>NOTE</b>: Calling finish is <b>required</b>, or the output might remain unflushed, and the be missing termination marks.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Brotli Compressed Data Format Internet-Draft: &lt;https://www.ietf.org/id/draft-alakuijala-brotli-08.txt&gt;</p>
<p>Brotli source code: &lt;https://github.com/google/brotli/&gt;</p> <h2>AUTHOR</h2>
<p>Marius Gavrilescu, &lt;marius@ieval.ro&gt;</p>
<p>The encoder bindings, modernisation of the decoder bindings and a clean up of the overall project were contributed by:</p>
<dl> 
<dt>Quim Rovira, &lt;quim@rovira.cat&gt;</dt> 
 
<dt>Ævar Arnfjörð Bjarmason, &lt;avarab@gmail.com&gt;</dt> 
 
<dt>Marcell Szathmári</dt> 
 
<dt>Mattia Barbon, &lt;mattia@barbon.org&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2018 by Marius Gavrilescu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.20.2 or, at your option, any later version of Perl 5 you may have available.</p>
