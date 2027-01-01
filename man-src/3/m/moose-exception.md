---
title: "Moose::Exception(3)"
name: "moose-exception"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-exception/"
description: "Moose::Exception – Superclass for Moose internal exceptions"
---

<p>Moose::Exception – Superclass for Moose internal exceptions</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class contains attributes which are common to all Moose internal exception classes.</p> <h2>WARNING WARNING WARNING</h2>
<p>If you're writing your own exception classes, you should instead prefer the Throwable role or the Throwable::Error superclass - this is effectively a cut-down internal fork of the latter, and not designed for use in user code.</p>
<p>Of course if you're writing metaclass traits, it would then make sense to subclass the relevant Moose exceptions - but only then.</p> <h2>METHODS</h2> <h3>$exception-&gt;message</h3>
<p>This attribute contains the exception message.</p>
<p>Every subclass of Moose::Exception is expected to override &quot;_build_message&quot; method in order to construct this value.</p> <h3>$exception-&gt;trace</h3>
<p>This attribute contains the stack trace for the given exception. It returns a Devel::StackTrace object.</p> <h3>$exception-&gt;as_string</h3>
<p>This method returns a stringified form of the exception, including a stack trace. By default, this method skips Moose-internal stack frames until it sees a caller outside of the Moose core. If the &quot;MOOSE_FULL_EXCEPTION&quot; environment variable is true, these frames are included.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Moose::Manual::Exceptions</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
