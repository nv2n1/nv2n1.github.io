---
title: "Unicode::Stringprep::Prohibited(3)"
name: "unicode-stringprep-prohibited"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-stringprep-prohibited/"
description: "Unicode::Stringprep::Prohibited – Tables from RFC 3454, Appendix C"
---

<p>Unicode::Stringprep::Prohibited – Tables from RFC 3454, Appendix C</p> <h2>SYNOPSIS</h2>
<pre><code>  @Unicode::Stringprep::Prohibited::C11 # Appendix C.1.1
  @Unicode::Stringprep::Prohibited::C12 # Appendix C.1.2
  @Unicode::Stringprep::Prohibited::C21 # Appendix C.2.1
  @Unicode::Stringprep::Prohibited::C22 # Appendix C.2.2
  @Unicode::Stringprep::Prohibited::C3  # Appendix C.3
  @Unicode::Stringprep::Prohibited::C4  # Appendix C.4
  @Unicode::Stringprep::Prohibited::C5  # Appendix C.5
  @Unicode::Stringprep::Prohibited::C6  # Appendix C.6
  @Unicode::Stringprep::Prohibited::C7  # Appendix C.7
  @Unicode::Stringprep::Prohibited::C8  # Appendix C.8
  @Unicode::Stringprep::Prohibited::C9  # Appendix C.9</code></pre><h2>DESCRIPTION</h2>
<p>The tables are provided as arrays, which contain pairs of Unicode codepoints (as integers) defining the start and end of a Unicode range.</p>
<p>This module exports nothing.</p> <h2>AUTHOR</h2>
<p>Claus Faerber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2007-2009 Claus Faerber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Unicode::Stringprep, RFC 3454 (&lt;http://www.ietf.org/rfc/rfc3454.txt&gt;)</p>
