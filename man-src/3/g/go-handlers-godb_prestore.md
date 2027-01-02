---
title: "GO::Handlers::godb_prestore(3)"
name: "go-handlers-godb_prestore"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-handlers-godb_prestore/"
description: "GO::Handlers::godb_prestore – This is a transform for turning OBO XML events into XML events that are isomorphic to the GO Database (ie XML element names match GO DB table and column names)."
---

<pre>  GO::Handlers::godb_prestore - transforms OBO XML to GODB XML
</pre>  <h2>DESCRIPTION</h2>
<p>This is a transform for turning OBO XML events into XML events that are isomorphic to the GO Database (ie XML element names match GO DB table and column names).</p>
<p>This transformation is suitable for direct loading into a db using the generic DBIx::DBStag loader (see http://stag.sourceforge.net)</p>
<p>This perl transform may later be replaced by an XSL transform (for speed)</p>
