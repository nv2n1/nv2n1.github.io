---
title: "AtteanX::Parser::SPARQLJSON(3)"
name: "atteanx-parser-sparqljson"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-sparqljson/"
description: "AtteanX::Parser::SPARQLJSON – SPARQL JSON Parser"
---

<p>AtteanX::Parser::SPARQLJSON – SPARQL JSON Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::SPARQLJSON version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser = Attean-&gt;get_parser('SPARQLJSON')-&gt;new();
 $parser-&gt;parse_list_from_io( $fh );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>parse_list_from_io( $fh )</dt> 
 
<dt>parse_list_from_bytes( $bytes )</dt> 
 
<dt>decode_node( \%value )</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
