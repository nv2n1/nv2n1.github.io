---
title: "Class::Factory::Util(3)"
name: "class-factory-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-factory-util/"
description: "Class::Factory::Util – Provide utility methods for factory classes"
---

<p>Class::Factory::Util – Provide utility methods for factory classes</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class;
  use Class::Factory::Util;
  My::Class-&gt;subclasses;</code></pre><h2>DESCRIPTION</h2>
<p>This module exports a method that is useful for factory classes.</p> <h2>USAGE</h2>
<p>When this module is loaded, it creates a method in its caller named &quot;subclasses()&quot;. This method returns a list of the available subclasses for the package. It does this by looking in @INC as well as the directory containing the caller, and finding any modules in the immediate subdirectories of the calling module.</p>
<p>So if you have the modules &quot;Foo::Base&quot;, &quot;Foo::Base::Bar&quot;, and &quot;Foo::Base::Baz&quot;, then the return value of &quot;Foo::Base-&gt;subclasses()&quot; would be &quot;Bar&quot; and &quot;Baz&quot;.</p> <h2>SUPPORT</h2>
<p>Please submit bugs to the CPAN RT system at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=class-factory-util or via email at bug-class-factory-util@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;.</p>
<p>Removed from Alzabo and packaged by Terrence Brannon, &lt;tbone@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2007 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
