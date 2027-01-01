---
title: "Data::Compare::Plugins::Scalar::Properties(3)"
name: "data-compare-plugins-scalar-properties"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-compare-plugins-scalar-properties/"
description: "Data::Compare::Plugin::Scalar::Properties – plugin for Data::Compare to handle Scalar::Properties objects."
---

<p>Data::Compare::Plugin::Scalar::Properties – plugin for Data::Compare to handle Scalar::Properties objects.</p> <h2>DESCRIPTION</h2>
<p>Enables Data::Compare to Do The Right Thing for Scalar::Properties objects.</p>
<dl> 
<dt>comparing a Scalar::Properties object and an ordinary scalar</dt> 
<dd>If you compare a scalar and a Scalar::Properties, then they will be considered the same if the two values are the same, regardless of the presence of properties.</dd> 
<dt>comparing two Scalar::Properties objects</dt> 
<dd>If you compare two Scalar::Properties objects, then they will only be considered the same if the values and the properties match.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2004 David Cantrell. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Data::Compare</p>
