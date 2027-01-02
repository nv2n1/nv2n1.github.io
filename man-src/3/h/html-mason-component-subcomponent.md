---
title: "HTML::Mason::Component::Subcomponent(3)"
name: "html-mason-component-subcomponent"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-component-subcomponent/"
description: "HTML::Mason::Component::Subcomponent – Mason Subcomponent Class"
---

<p>HTML::Mason::Component::Subcomponent – Mason Subcomponent Class</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of HTML::Mason::Component. Mason uses it to implement both subcomponents (defined by &quot;&lt;%def&gt;&quot;) and methods (defined by &quot;&lt;%method&gt;&quot;).</p>
<p>A subcomponent/method gets most of its properties from its owner. Note that the link from the subcomponent to its owner is a weak reference (to prevent circular references), so if you grab a subcomponent/method object, you should also grab and hold a reference to its owner. If the owner goes out of scope, the subcomponent/method object will become unusable.</p> <h2>METHODS</h2>
<dl> 
<dt>is_method</dt> 
<dd>Returns 1 if this is a method (declared by &quot;&lt;%method&gt;&quot;), 0 if it is a subcomponent (defined by c&lt;&lt; &lt;%def&gt; &gt;&gt;).</dd> 
<dt>owner</dt> 
<dd>Returns the component object within which this subcomponent or method was defined.</dd>
</dl>
