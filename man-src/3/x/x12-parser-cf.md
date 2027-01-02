---
title: "X12::Parser::Cf(3)"
name: "x12-parser-cf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x12-parser-cf/"
description: "X12::Parser::Cf – Perl module for reading X12 configuration files."
---

<p>X12::Parser::Cf – Perl module for reading X12 configuration files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use X12::Parser::Cf;
    # Create a X12::Parser::Cf object
    my $cf = new X12::Parser::Cf;
    # Read/load a cf file
    $cf-&gt;load ( file =&gt; '837_004010X098.cf' );</code></pre><h2>DESCRIPTION</h2>
<p>X12::Parser::Cf module is created to read the configuration files that are created for parsing X12 transaction files. This module is used in the X12::Parser module and is not designed for independent usage.</p>
<p>Note that this module does not do syntax checking of the configuration file. The user should ensure that he has got the cf file correct.</p>
<p>Read the X12::Parser::Readme man page for details.</p>
<p>The sample cf files provided with this package are good to the best of the authors knowledge. However the user should ensure the validity of these files. The user may use them as is at his own risk.</p> <h2>AUTHOR</h2>
<p>Prasad Balan, <i>prasad@cpan.org</i></p> <h2>SEE ALSO</h2>
<p>X12::Parser, X12::Parser::Readme, X12::Parser::Tree</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Prasad Balan</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
