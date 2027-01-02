---
title: "LaTeXML::Common::Model(3)"
name: "latexml-common-model"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-model/"
description: "\"LaTeXML::Common::Model\" – represents the Document Model"
---

<p>&quot;LaTeXML::Common::Model&quot; – represents the Document Model</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Common::Model&quot; encapsulates information about the document model to be used in converting a digested document into XML by the LaTeXML::Core::Document. This information is based on the document schema (eg, DTD, RelaxNG), but is also modified by package modules; thus the model may not be complete until digestion is completed.</p>
<p>The kinds of information that is relevant is not only the content model (what each element can contain contain), but also SGML-like information such as whether an element can be implicitly opened or closed, if needed to insert a new element into the document.</p>
<p>Currently, only an approximation to the schema is understood and used. For example, we only record that certain elements can appear within another; we don't preserve any information about required order or number of instances.</p>
<p>It extends LaTeXML::Common::Object.</p> <h3>Model Creation</h3>
<dl> 
<dt>&quot;$model = LaTeXML::Common::Model-&gt;new(%options);&quot;</dt> 
<dd>Creates a new model. The only useful option is &quot;permissive=&gt;1&quot; which ignores any DTD and allows the document to be built without following any particular content model.</dd>
</dl> <h3>Document Type</h3>
<dl> 
<dt>&quot;$model-&gt;setDocType($rootname,$publicid,$systemid,%namespaces);&quot;</dt> 
<dd>Declares the expected rootelement, the public and system ID's of the document type to be used in the final document. The hash %namespaces specifies the namespace prefixes that are expected to be found in the DTD, along with the associated namespace URI. These prefixes may be different from the prefixes used in implementation code (eg. in ltxml files; see RegisterNamespace). The generated document will use the namespaces and prefixes defined here.</dd>
</dl> <h3>Namespaces</h3>
<p>Note that there are <i>two</i> namespace mappings between namespace URIs and prefixes that are relevant to LaTeXML. The `code' mapping is the one used in code implementing packages, and in particular, constructors defined within those packages. The prefix &quot;ltx&quot; is used consistently to refer to LaTeXML's own namespace (&quot;http://dlmf.nist.gov/LaTeXML)&quot;.</p>
<p>The other mapping, the `document' mapping, is used in the created document; this may be different from the `code' mapping in order to accommodate DTDs, for example, or for use by other applications that expect a rigid namespace mapping.</p>
<dl> 
<dt>&quot;$model-&gt;registerNamespace($prefix,$namespace_url);&quot;</dt> 
<dd>Register $prefix to stand for the namespace $namespace_url. This prefix can then be used to create nodes in constructors and Document methods. It will also be recognized in XPath expressions.</dd> 
<dt>&quot;$model-&gt;getNamespacePrefix($namespace,$forattribute,$probe);&quot;</dt> 
<dd>Return the prefix to use for the given $namespace. If $forattribute is nonzero, then it looks up the prefix as appropriate for attributes. If $probe is nonzero, it only probes for the prefix, without creating a missing entry.</dd> 
<dt>&quot;$model-&gt;getNamespace($prefix,$probe);&quot;</dt> 
<dd>Return the namespace url for the given $prefix.</dd>
</dl> <h3>Model queries</h3>
<dl> 
<dt>&quot;$boole = $model-&gt;canContain($tag,$childtag);&quot;</dt> 
<dd>Returns whether an element with qualified name $tag can contain an element with qualified name $childtag. The tag names #PCDATA, #Document, #Comment and #ProcessingInstruction are specially recognized.</dd> 
<dt>&quot;$boole = $model-&gt;canHaveAttribute($tag,$attribute);&quot;</dt> 
<dd>Returns whether an element with qualified name $tag is allowed to have an attribute with the given name.</dd>
</dl> <h2>SEE ALSO</h2>
<p>LaTeXML::Common::Model::DTD, LaTeXML::Common::Model::RelaxNG.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
