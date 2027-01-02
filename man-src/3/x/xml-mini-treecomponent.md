---
title: "XML::Mini::TreeComponent(3)"
name: "xml-mini-treecomponent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-mini-treecomponent/"
description: "XML::Mini::TreeComponent – Perl implementation of the XML::Mini TreeComponent API."
---

<p>XML::Mini::TreeComponent – Perl implementation of the XML::Mini TreeComponent API.</p> <h2>SYNOPSIS</h2>
<pre><code>Don't use this class - only presents an interface for other derived classes.</code></pre><h2>DESCRIPTION</h2>
<p>This class is only to be used as a base class for others.</p>
<p>It presents the minimal interface we can expect from any component in the XML hierarchy.</p>
<p>All methods of this base class simply return NULL except a little default functionality included in the <b>parent()</b> method.</p>
<p>Warning: This class is not to be instatiated. Derive and override.</p> <h3>parent [NEWPARENT]</h3>
<p>The <b>parent()</b> method is used to get/set the element's parent.</p>
<p>If the NEWPARENT parameter is passed, sets the parent to NEWPARENT (NEWPARENT must be an instance of a class derived from XML::MiniTreeComponent)</p>
<p>Returns a reference to the parent XML::MiniTreeComponent if set, NULL otherwise.</p> <h3>toString [DEPTH]</h3>
<p>Return a stringified version of the XML representing this component and all sub-components</p> <h3>dump</h3>
<p>Debugging aid, dump returns a nicely formatted dump of the current structure of the XML::Mini::TreeComponent-derived object.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2008 Patrick Deegan, Psychogenic Inc.</p>
<p>Programs that use this code are bound to the terms and conditions of the GNU GPL (see the LICENSE file). If you wish to include these modules in non-GPL code, you need prior written authorisation from the authors.</p>
<p>This library is released under the terms of the GNU GPL version 3, making it available only for free programs (&quot;free&quot; here being used in the sense of the GPL, see http://www.gnu.org for more details). Anyone wishing to use this library within a proprietary or otherwise non-GPLed program MUST contact psychogenic.com to acquire a distinct license for their application. This approach encourages the use of free software while allowing for proprietary solutions that support further development.</p> <h3>LICENSE</h3>
<pre>    XML::Mini::TreeComponent module, part of the XML::Mini XML parser/generator package.
    Copyright (C) 2002-2008 Patrick Deegan
    All rights reserved
    
    XML::Mini is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    XML::Mini is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    You should have received a copy of the GNU General Public License
    along with XML::Mini.  If not, see &lt;http://www.gnu.org/licenses/&gt;.
</pre>
<p>Official XML::Mini site: http://minixml.psychogenic.com</p>
<p>Contact page for author available on http://www.psychogenic.com/</p> <h2>SEE ALSO</h2>
<p>XML::Mini, XML::Mini::Document, XML::Mini::Element</p>
<p>http://minixml.psychogenic.com</p>
