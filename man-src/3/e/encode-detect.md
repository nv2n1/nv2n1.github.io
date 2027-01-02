---
title: "Encode::Detect(3)"
name: "encode-detect"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-detect/"
description: "Encode::Detect – An Encode::Encoding subclass that detects the encoding of data"
---

<p>Encode::Detect – An Encode::Encoding subclass that detects the encoding of data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Encode;
  require Encode::Detect;
  my $utf8 = decode("Detect", $data);</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module is an Encode::Encoding subclass that uses Encode::Detect::Detector to determine the charset of the input data and then decodes it using the encoder of the detected charset.</p>
<p>It is similar to Encode::Guess, but does not require the configuration of a set of expected encodings. Like Encode::Guess, it only supports decoding--it cannot encode.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Encoding, Encode::Detect::Detector</p> <h2>AUTHOR</h2>
<p>John Gardiner Myers &lt;jgmyers@proofpoint.com&gt;</p> <h2>SUPPORT</h2>
<p>For help and thank you notes, e-mail the author directly. To report a bug, submit a patch, or add to the wishlist please visit the CPAN bug manager at: <i>http://rt.cpan.org</i></p>
