---
title: "XML::Generator::DOM(3)"
name: "xml-generator-dom"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-generator-dom/"
description: "XML::Generator::DOM – XML::Generator subclass for producing DOM trees instead of strings."
---

<p>XML::Generator::DOM – XML::Generator subclass for producing DOM trees instead of strings.</p> <h2>SYNOPSIS</h2>
<pre><code>        use XML::Generator::DOM;
        my $dg  = XML::Generator::DOM-&gt;new();
        my $doc = $dg-&gt;xml($dg-&gt;xmlcmnt("Test document."),
                           $dg-&gt;foo({'baz' =&gt; 'bam'}, 42));
        print $doc-&gt;toString;</code></pre><p>yields:</p><pre><code>        &lt;?xml version="1.0" standalone="yes"?&gt;
        &lt;!--Test document--&gt;
        &lt;foo baz="bam"&gt;42&lt;/foo&gt;</code></pre><h2>DESCRIPTION</h2>
<p>XML::Generator::DOM subclasses XML::Generator in order to produce DOM trees instead of strings (see XML::Generator and XML::DOM). This module is still experimental and its semantics might change.</p>
<p>Essentially, tag methods return XML::DOM::DocumentFragment objects, constructed either from a DOM document passed into the constructor or a default document that XML::Generator::DOM will automatically construct.</p>
<p>Calling the <b>xml()</b> method will return this automatically constructed document and cause a fresh one to be constructed for future tag method calls. If you passed in your own document, you may not call the <b>xml()</b> method.</p>
<p>Below, we just note the remaining differences in semantics between XML::Generator methods and XML::Generator::DOM methods.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CONSTRUCTOR</h2>
<p>These configuration options are accepted but have no effect on the semantics of the returned object: escape, pretty, conformance and empty.</p> <h2>TAG METHODS</h2>
<p>Subsequently, tag method semantics are somewhat different for this module compared to XML::Generator. The primary difference is that tag method return XML::DOM::DocumentFragment objects. Namespace and attribute processing remains the same, but remaining arguments to tag methods must either be text or other XML::DOM::DocumentFragment objects. No escape processing, syntax checking, or output control is done; this is all left up to XML::DOM.</p> <h2>SPECIAL TAGS</h2>
<p>All special tags are available by default with XML::Generator::DOM; you don't need to use 'conformance' =&gt; 'strict'.</p> <h3>xmlpi(@args)</h3>
<p>Arguments will simply be concatenated and passed as the data to the XML::DOM::ProcessingInstruction object that is returned.</p> <h3>xmlcmnt</h3>
<p>Escaping of '--' is done by XML::DOM::Comment, which replaces both hyphens with '&amp;#45;'. An XML::DOM::Comment object is returned.</p> <h3>xmldecl</h3>
<p>Returns an XML::DOM::XMLDecl object. Respects 'version', 'encoding' and 'dtd' settings in the object.</p> <h3>xmldecl</h3>
<p>Returns an XML::DOM::DocumentType object.</p> <h3>xmlcdata</h3>
<p>Returns an XML::DOM::CDATASection object.</p> <h3>xml</h3>
<p>As described above, <b>xml()</b> can only be used when dom_document was not set in the object. The automatically created document will have its XML Declaration set and the arguments to <b>xml()</b> will be appended to it. Then a new DOM document is automatically generated and the old one is returned. This is the only way to get a DOM document from this module.</p>
