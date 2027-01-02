---
title: "LaTeXML::Core::Whatsit(3)"
name: "latexml-core-whatsit"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-whatsit/"
description: "\"LaTeXML::Core::Whatsit\" – Representations of digested objects."
---

<p>&quot;LaTeXML::Core::Whatsit&quot; – Representations of digested objects.</p> <h2>DESCRIPTION</h2>
<p>represents a digested object that can generate arbitrary elements in the XML Document. It extends LaTeXML::Core::Box.</p> <h3>METHODS</h3>
<p>Note that the font is stored in the data properties under 'font'.</p>
<dl> 
<dt>&quot;$defn = $whatsit-&gt;getDefinition;&quot;</dt> 
<dd>Returns the LaTeXML::Core::Definition responsible for creating $whatsit.</dd> 
<dt>&quot;$value = $whatsit-&gt;getProperty($key);&quot;</dt> 
<dd>Returns the value associated with $key in the $whatsit's property list.</dd> 
<dt>&quot;$whatsit-&gt;setProperty($key,$value);&quot;</dt> 
<dd>Sets the $value associated with the $key in the $whatsit's property list.</dd> 
<dt>&quot;$props = $whatsit-&gt;getProperties();&quot;</dt> 
<dd>Returns the hash of properties stored on this Whatsit. (Note that this hash is modifiable).</dd> 
<dt>&quot;$props = $whatsit-&gt;setProperties(%keysvalues);&quot;</dt> 
<dd>Sets several properties, like setProperty.</dd> 
<dt>&quot;$list = $whatsit-&gt;getArg($n);&quot;</dt> 
<dd>Returns the $n-th argument (starting from 1) for this $whatsit.</dd> 
<dt>&quot;@args = $whatsit-&gt;getArgs;&quot;</dt> 
<dd>Returns the list of arguments for this $whatsit.</dd> 
<dt>&quot;$whatsit-&gt;setArgs(@args);&quot;</dt> 
<dd>Sets the list of arguments for this $whatsit to @args (each arg should be a &quot;LaTeXML::Core::List&quot;).</dd> 
<dt>&quot;$list = $whatsit-&gt;getBody;&quot;</dt> 
<dd>Return the body for this $whatsit. This is only defined for environments or top-level math formula. The body is stored in the properties under 'body'.</dd> 
<dt>&quot;$whatsit-&gt;setBody(@body);&quot;</dt> 
<dd>Sets the body of the $whatsit to the boxes in @body. The last $box in @body is assumed to represent the `trailer', that is the result of the invocation that closed the environment or math. It is stored separately in the properties under 'trailer'.</dd> 
<dt>&quot;$list = $whatsit-&gt;getTrailer;&quot;</dt> 
<dd>Return the trailer for this $whatsit. See &quot;setBody&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
