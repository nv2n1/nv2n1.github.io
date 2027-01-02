---
title: "IO::Uncompress::Brotli(3)"
name: "io-uncompress-brotli"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-uncompress-brotli/"
description: "IO::Uncompress::Brotli – Read Brotli buffers/streams"
---

<p>IO::Uncompress::Brotli – Read Brotli buffers/streams</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Uncompress::Brotli;
  # uncompress a buffer (yielding at most 10MB)
  my $decoded = unbro $encoded, 10_000_000;
  # uncompress a stream
  my $bro = IO::Uncompress::Brotli-&gt;create;
  while(have_input()) {
     my $block = get_input_block();
     my $decoded_block = $bro-&gt;decompress($block);
     handle_output_block($decoded_block);
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Uncompress::Brotli is a module that decompresses Brotli buffers and streams. Despite its name, it is not a subclass of IO::Uncompress::Base and does not implement its interface. This will be rectified in a future release.</p> <h3>One-shot interface</h3>
<p>If you have the whole buffer in a Perl scalar use the <b>unbro</b> function.</p>
<dl> 
<dt><b>unbro</b>(<i>$input</i><i></i>, <i></i><i>$maximum_decoded_size</i><i></i>)</dt> 
<dd>Takes a whole compressed buffer as input and returns the decompressed data. It allocates a buffer of size <i>$maximum_decoded_size</i><i></i> to store the decompressed data, if this is not sufficient (or there is another error) this function will croak. <p>As of version 0.004_002, the <i>$maximum_decoded_size</i><i></i> argument is optional. If not provided, <b>unbro</b> uses the streaming interface described in the next section to decompress the buffer in blocks of one megabyte. The decompressed blocks are concatenated and returned.</p> <p>Exported by default.</p> </dd>
</dl> <h3>Streaming interface</h3>
<p>If you want to process the data in blocks use the object oriented interface. The available methods are:</p>
<dl> 
<dt>IO::Uncompress::Brotli-&gt;<b>create</b></dt> 
<dd>Returns a IO::Uncompress::Brotli instance. Please note that a single instance cannot be used to decompress multiple streams.</dd> 
<dt>$bro-&gt;<b>decompress</b>(<i>$block</i><i></i>)</dt> 
<dd>Takes the a block of compressed data and returns a block of uncompressed data. Dies on error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RFC 7392 Brotli Compressed Data Format: &lt;https://tools.ietf.org/html/rfc7932&gt;</p>
<p>Brotli source code: &lt;https://github.com/google/brotli/&gt;</p> <h2>AUTHOR</h2>
<p>Marius Gavrilescu, &lt;marius@ieval.ro&gt;</p>
<p>The encoder bindings, modernisation of the decoder bindings and a clean up of the overall project were contributed by:</p>
<dl> 
<dt>Quim Rovira, &lt;quim@rovira.cat&gt;</dt> 
 
<dt>Ævar Arnfjörð Bjarmason, &lt;avarab@gmail.com&gt;</dt> 
 
<dt>Marcell Szathmári</dt> 
 
<dt>Mattia Barbon, &lt;mattia@barbon.org&gt;</dt> 

</dl>
<p>POD fix by Mark Zabaro, &lt;markzabaro@gmail.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2018 by Marius Gavrilescu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.20.2 or, at your option, any later version of Perl 5 you may have available.</p>
