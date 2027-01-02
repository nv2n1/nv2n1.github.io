---
title: "Attean::API::ResultSerializer(3)"
name: "attean-api-resultserializer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-resultserializer/"
description: "Attean::API::ResultSerializer – Role for serializers of Attean::API::Result objects"
---

<p>Attean::API::ResultSerializer – Role for serializers of Attean::API::Result objects</p> <h2>VERSION</h2>
<p>This document describes Attean::API::ResultSerializer version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::ResultSerializer role defines serializers of Attean::API::Result objects.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Serializer roles which provide the following methods:</p>
<dl> 
<dt>&quot;serialize_list_to_io( $fh, @elements )&quot;</dt> 
 
<dt>serialize_list_to_bytes( @elements )</dt> 

</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;handled_type&quot;</dt> 
<dd>Returns a Type::Tiny object for objects which consume the Attean::API::Result role.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
