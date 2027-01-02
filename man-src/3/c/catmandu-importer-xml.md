---
title: "Catmandu::Importer::XML(3)"
name: "catmandu-importer-xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-xml/"
description: "Catmandu::Importer::XML – Import serialized XML documents"
---

<p>Catmandu::Importer::XML – Import serialized XML documents</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Importer reads XML and transforms it into a data structure.</p>
<p>See Catmandu::Importer, Catmandu::Iterable, Catmandu::Logger and Catmandu::Fixable for methods and options derived from these modules.</p>
<p>The importer can also be used internally for custom importers that need to parse XML data.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>type</dt> 
<dd>By default (type &quot;&quot;simple&quot;&quot;), elements and attributes and converted to keys in a key-value structure. For instance this document:  <pre>    &lt;doc attr=&quot;value&quot;&gt;
      &lt;field1&gt;foo&lt;/field1&gt;
      &lt;field1&gt;bar&lt;/field1&gt;
      &lt;bar&gt;
        &lt;doz&gt;baz&lt;/doz&gt;
      &lt;/bar&gt;
    &lt;/doc&gt;
    </pre> <p>is imported as</p>  <pre>    {
        attr =&gt; 'value',
        field1 =&gt; [ 'foo', 'bar' ],
        field2 =&gt; { 'doz' =&gt; 'baz' },
    }
    </pre> <p>With type &quot;&quot;ordered&quot;&quot; elements are preserved in the order of their appereance. For instance the sample document above is imported as:</p>  <pre>    [ 
        doc =&gt; { attr =&gt; &quot;value&quot; }, [
            [ field1 =&gt; { }, [&quot;foo&quot;] ],
            [ field1 =&gt; { },  [&quot;bar&quot;] ],
            [ field2 =&gt; { }, [ [ doz =&gt; { }, [&quot;baz&quot;] ] ] ]
        ]
    ]
    </pre> </dd> 
<dt>depth</dt> 
<dd>Maximum depth for type &quot;&quot;simple&quot;&quot;. For instance with depth 1, the sample document above would be imported as:  <pre>    {
        attr =&gt; 'value',
        field1 =&gt; [ 'foo', 'bar' ],
        field2 =&gt; { 
            doz =&gt; [ [ doz =&gt; { }, [&quot;baz&quot;] ] ]
        }
    }
    </pre> </dd> 
<dt>attributes</dt> 
<dd>Include XML attributes. Enabled by default.</dd> 
<dt>path</dt> 
<dd>Path expression to select XML elements. If not set the root element is selected.</dd> 
<dt>root</dt> 
<dd>Include root element name for type &quot;simple&quot;. Disabled by default. The option is ignored if type is not &quot;simple&quot; or if a &quot;path&quot; has explicitly been set.</dd> 
<dt>ns</dt> 
<dd>Set to &quot;strip&quot; for stripping namespace prefixes and xmlns-attributes.</dd> 
<dt>whitespace</dt> 
<dd>Include ignoreable whitespace. Disabled by default.</dd> 
<dt>xslt</dt> 
<dd>Optional (list of) XSLT stylesheets to process records with Catmandu::XML::Transformer.</dd> 
<dt>transform</dt> 
<dd>Deprecated alias for option &quot;xslt&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is just a thin layer on top of XML::Struct::Reader. Have a look at XML::Struct to implement Importers and Exporters for more specific XML-based data formats.</p>
