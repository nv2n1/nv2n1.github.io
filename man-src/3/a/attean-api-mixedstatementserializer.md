---
title: "Attean::API::MixedStatementSerializer(3)"
name: "attean-api-mixedstatementserializer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-mixedstatementserializer/"
description: "Attean::API::MixedStatementSerializer – Role for serializers of Attean::API::TripleOrQuad objects"
---

<p>Attean::API::MixedStatementSerializer – Role for serializers of Attean::API::TripleOrQuad objects</p> <h2>VERSION</h2>
<p>This document describes Attean::API::MixedStatementSerializer version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::MixedStatementSerializer role defines serializers of Attean::API::TripleOrQuad objects.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Serializer roles which provide the following methods:</p>
<dl> 
<dt>&quot;serialize_list_to_io( $fh, @elements )&quot;</dt> 
 
<dt>serialize_list_to_bytes( @elements )</dt> 

</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;handled_type&quot;</dt> 
<dd>Returns a Type::Tiny object for objects which consume the Attean::API::TripleOrQuad role.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
