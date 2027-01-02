---
title: "Pod::WSDL::Attr(3)"
name: "pod-wsdl-attr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl-attr/"
description: "Pod::WSDL::Attr – Represents the WSDL pod for an attribute of a class (internal use only)"
---

<p>Pod::WSDL::Attr – Represents the WSDL pod for an attribute of a class (internal use only)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::WSDL::Attr;
  my $attr = new Pod::WSDL::Attr('_ATTR $string _NEEDED This attribute is for blah ...');</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by Pod::WSDL. It is unlikely that you have to interact directly with it. If that is the case, take a look at the code, it is rather simple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new Pod::WSDL::Attr. The method needs one parameter, the attribute string from the pod. Please see SYNOPSIS or the section &quot;Pod Syntax&quot; in the description of Pod::WSDL.</p> <h2>EXTERNAL DEPENDENCIES</h2>
<pre>  [none]
</pre> <h2>EXAMPLES</h2>
<p>see Pod::WSDL</p> <h2>BUGS</h2>
<p>see Pod::WSDL</p> <h2>TODO</h2>
<p>see Pod::WSDL</p> <h2>SEE ALSO</h2>
<pre>  Pod::WSDL
</pre> <h2>AUTHOR</h2>
<p>Tarek Ahmed, &lt;bloerch -the character every email address contains- oelbsk.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Tarek Ahmed</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
