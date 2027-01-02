---
title: "XML::Struct::Simple(3)"
name: "xml-struct-simple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-struct-simple/"
description: "XML::Struct::Simple – Transform MicroXML data structures into simple (unordered) form"
---

<p>XML::Struct::Simple – Transform MicroXML data structures into simple (unordered) form</p> <h2>SYNOPSIS</h2>
<pre><code>    my $micro = [
        root =&gt; { xmlns =&gt; 'http://example.org/' },
        [ '!', [ x =&gt; {}, [42] ] ]
    ];
    my $converter = XML::Struct::Simple-&gt;new( root =&gt; 'record' );
    my $simple = $converter-&gt;transform( $micro );
    # { record =&gt; { xmlns =&gt; 'http://example.org/', x =&gt; 42 } }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a transformation from structured XML (MicroXML) to simple key-value format (SimpleXML) as known from XML::Simple: Attributes and child elements are treated as hash keys with their content as value. Text elements without attributes are converted to text and empty elements without attributes are converted to empty hashes.</p>
<p>XML::Struct can export the function &quot;simpleXML&quot; for easy use. Function &quot;readXML&quot; and XML::Struct::Reader apply transformation to SimpleXML with option &quot;simple&quot;.</p> <h2>METHODS</h2> <h3>transform( $element )</h3>
<p>Transform XML given as array reference (MicroXML) to XML as hash reference (SimpleXML) as configured.</p> <h3>transform_content( $element [, $depth ] )</h3>
<p>Transform child nodes and attributes of an XML element given as array reference at a given depth (0 by default). Returns a hash reference, a scalar, or the element unmodified.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>root</dt> 
<dd>Keep the root element instead of removing. This corresponds to option &quot;KeepRoot&quot; in XML::Simple. In addition a non-numeric value can be used to override the name of the root element. Disabled by default.</dd> 
<dt>attributes</dt> 
<dd>Include XML attributes. Enabled by default. The special value &quot;remove&quot; is equivalent to false. Corresponds to option &quot;NoAttr&quot; in XML::Simple.</dd> 
<dt>content</dt> 
<dd>Name of a field to put text content in. Set to &quot;&quot;content&quot; by default. Corresponds to option &quot;ContentKey&quot; in XML::Simple.</dd> 
<dt>depth</dt> 
<dd>Only transform up to a given depth. Set to a negative value by default for unlimited depth. Elements below depth are not cloned but copied by reference. Depth 0 will return the element unmodified.</dd>
</dl>
<p>Option &quot;KeyAttr&quot;, &quot;ForceArray&quot;, and other fetures of XML::Simple not supported. Options &quot;NsExpand&quot; and &quot;NsStrip&quot; supported in XML::LibXML::Simple are not supported yet.</p>
