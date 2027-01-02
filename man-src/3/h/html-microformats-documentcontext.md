---
title: "HTML::Microformats::DocumentContext(3)"
name: "html-microformats-documentcontext"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-documentcontext/"
description: "HTML::Microformats::DocumentContext – context for microformat objects"
---

<p>HTML::Microformats::DocumentContext – context for microformat objects</p> <h2>DESCRIPTION</h2>
<p>Microformat objects need context when being parsed to properly make sense. For example, a base URI is needed to resolve relative URI references, and a full copy of the DOM tree is needed to implement the include pattern.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$context = HTML::Microformats::DocumentContext-&gt;new($dom, $baseuri)&quot;</dt> 
<dd>Creates a new context from a DOM document and a base URI. <p>$dom will be modified, so if you care about keeping it pristine, make a clone first.</p> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$context-&gt;cache&quot;</dt> 
<dd>A Microformat cache for the context. This prevents the same microformat object from being parsed and reparsed - e.g. an adr parsed first in its own right, and later as a child of an hCard.</dd> 
<dt>&quot;$context-&gt;document&quot;</dt> 
<dd>Return the modified DOM document.</dd> 
<dt>&quot;$context-&gt;uri( [$relative_reference] )&quot;</dt> 
<dd>Called without a parameter, returns the context's base URI. <p>Called with a parameter, resolves the URI reference relative to the base URI.</p> </dd> 
<dt>&quot;$context-&gt;document_uri&quot;</dt> 
<dd>Returns a URI representing the document itself. (Usually the same as the base URI.)</dd> 
<dt>&quot;$context-&gt;make_bnode( [$element] )&quot;</dt> 
<dd>Mint a blank node identifier or a URI. <p>If an element is passed, this may be used to construct a URI in some way.</p> </dd> 
<dt>&quot;$context-&gt;profiles&quot;</dt> 
<dd>A list of profile URIs declared by the document.</dd> 
<dt>&quot;$context-&gt;has_profile(@profiles)&quot;</dt> 
<dd>Returns true iff any of the profiles in the array are declared by the document.</dd> 
<dt>&quot;$context-&gt;add_profile(@profiles)&quot;</dt> 
<dd>Declare these additional profiles.</dd> 
<dt>&quot;$context-&gt;representative_hcard&quot;</dt> 
<dd>Returns the hCard for the person that is &quot;represented by&quot; the page (in the XFN sense), or undef if no suitable hCard could be found</dd> 
<dt>&quot;$context-&gt;representative_person_id( [$as_trine] )&quot;</dt> 
<dd>Equivalent to calling &quot;$context-&gt;representative_hcard-&gt;id($as_trine, 'holder')&quot;, however magically works even if $context-&gt;representative_hcard returns undef.</dd> 
<dt>&quot;$context-&gt;contact_hcard&quot;</dt> 
<dd>Returns the hCard for the contact person for the page, or undef if none can be found. <p>hCards are considered potential contact hCards if they are contained within an HTML &lt;address&gt; tag, or their root element is an &lt;address&gt; tag. If there are several such hCards, then the one in the shallowest &lt;address&gt; tag is used; if there are several &lt;address&gt; tags equally shallow, the first is used.</p> </dd> 
<dt>&quot;$context-&gt;contact_person_id( [$as_trine] )&quot;</dt> 
<dd>Equivalent to calling &quot;$context-&gt;contact_hcard-&gt;id($as_trine, 'holder')&quot;, however magically works even if $context-&gt;contact_hcard returns undef.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
