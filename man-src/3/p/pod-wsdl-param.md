---
title: "Pod::WSDL::Param(3)"
name: "pod-wsdl-param"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl-param/"
description: "Pod::WSDL::Param – Represents the WSDL pod for a parameter of a method (internal use only)"
---

<p>Pod::WSDL::Param – Represents the WSDL pod for a parameter of a method (internal use only)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::WSDL::Param;
  my $param = new Pod::WSDL::Param('_IN myParam $string This parameter is for blah ...');</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by Pod::WSDL. It is unlikely that you have to interact directly with it. If that is the case, take a look at the code, it is rather simple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new Pod::WSDL::Param. The method needs one parameter, the _IN, _OUT or _INOUT string from the pod. Please see SYNOPSIS or the section &quot;Pod Syntax&quot; in the description of Pod::WSDL.</p> <h2>EXTERNAL DEPENDENCIES</h2>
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
