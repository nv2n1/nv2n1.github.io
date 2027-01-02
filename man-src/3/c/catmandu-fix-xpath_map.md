---
title: "Catmandu::Fix::xpath_map(3)"
name: "catmandu-fix-xpath_map"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-xpath_map/"
description: "Catmandu::Fix::xpath_map – map values from a XML::LibXML::Element value to a field"
---

<p>Catmandu::Fix::xpath_map – map values from a XML::LibXML::Element value to a field</p> <h2>SYNOPSIS</h2>
<pre><code>   #   &lt;mets:dmdSec ID="dmd1"&gt;
   #    &lt;mets:mdWrap MDTYPE="MODS"&gt;
   #     &lt;mets:xmlData&gt;
   #      &lt;mods:mods xmlns:mods="http://www.loc.gov/mods/v3" ID="mods1" version="3.4"&gt;
   #        &lt;mods:titleInfo&gt;
   #         &lt;mods:title&gt;Alabama blues&lt;/mods:title&gt;
   #        &lt;/mods:titleInfo&gt;
   #      &lt;/mods:mods&gt;
   #     &lt;/mets:xmlData&gt;
   #    &lt;/mets:mdWrap&gt;
   #   &lt;/mets:dmdSec&gt;
   # The dmdSec.0.mdWrap.xmlData contains a XML::LibXML::Element
   # Map the value of the 'mods:titleInfo/mods:title' XPath to
   # a new field 'my_new_field'.
   # Optionally provide one or more namespace mappings to use
   xpath_map(
       dmdSec.0.mdWrap.xmlData,
       'mods:titleInfo/mods:title',
       my_new_field,
       -mods:'http://www.loc.gov/mods/v3'
   )
   # Result:
   #
   # 'my_new_field' =&gt; 'Alabama blues'</code></pre><h2>DESCRIPTION</h2>
<p>Not all XML fields in an XML Schema can be mapped to a Perl Hash using Catmandu::XSD. Especially &lt;any&gt; fields in a schema, which can contain any type of XML are problematic. These fields are mapped into a blessed XML::LibXML::Element object. Using the &quot;xpath_map&quot; Fix, on can access these blessed objects and extract data from it using XPaths.</p> <h2>METHOD</h2> <h3>xpath_map(xml_field, xpath, new_field [, namespace-prefix:namespace-url [,...]])</h3>
<p>Map an XML field at &quot;xml_field&quot; to &quot;new_field&quot; using an XPath expresssion &quot;xpath&quot;.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach , &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
