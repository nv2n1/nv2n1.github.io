---
title: "Encode::Detect::Detector(3)"
name: "encode-detect-detector"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-detect-detector/"
description: "Encode::Detect::Detector – Detects the encoding of data"
---

<p>Encode::Detect::Detector – Detects the encoding of data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Encode::Detect::Detector;
  my $charset = detect($octets);
  my $d = new Encode::Detect::Detector;
  $d-&gt;handle($octets);
  $d-&gt;handle($more_octets);
  $d-&gt;end;
  my $charset = $d-&gt;getresult;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to Mozilla's universal charset detector, which detects the charset used to encode data.</p> <h2>METHODS</h2> <h3>$charset = Encode::Detect::Detector-&gt;detect($octets)</h3>
<p>Detect the charset used to encode the data in $octets and return the charset's name. Returns undef if the charset cannot be determined with sufficient confidence.</p> <h3>$d = Encode::Detect::Detector-&gt;<b>new()</b></h3>
<p>Creates a new &quot;Encode::Detect::Detector&quot; object and returns it.</p> <h3>$d-&gt;handle($octets)</h3>
<p>Provides an additional chunk of data to be examined by the detector. May be called multiple times.</p>
<p>Returns zero on success, nonzero if a memory allocation failed.</p> <h3>$d-&gt;eof</h3>
<p>Informs the detector that there is no more data to be examined. In many cases, this is necessary in order for the detector to make a decision on the charset.</p> <h3>$d-&gt;reset</h3>
<p>Resets the detector to its initial state.</p> <h3>$d-&gt;getresult</h3>
<p>Returns the name of the detected charset or &quot;undef&quot; if no charset has (yet) been decided upon. May be called at any time.</p> <h2>SEE ALSO</h2>
<p>Encode::Detect</p> <h2>AUTHOR</h2>
<p>John Gardiner Myers &lt;jgmyers@proofpoint.com&gt;</p> <h2>SUPPORT</h2>
<p>For help and thank you notes, e-mail the author directly. To report a bug, submit a patch, or add to the wishlist please visit the CPAN bug manager at: <i>http://rt.cpan.org</i></p>
