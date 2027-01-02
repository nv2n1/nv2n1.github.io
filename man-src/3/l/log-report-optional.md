---
title: "Log::Report::Optional(3)"
name: "log-report-optional"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-optional/"
description: "Log::Report::Optional – pick Log::Report or ::Minimal"
---

<p>Log::Report::Optional – pick Log::Report or ::Minimal</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Optional
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Use Log::Report when already loaded, otherwise Log::Report::Minimal
  package My::Package;
  use Log::Report::Optional 'my-domain';</code></pre><h2>DESCRIPTION</h2>
<p>This module will allow libraries (helper modules) to have a dependency to a small module instead of the full Log-Report distribution. The full power of &quot;Log::Report&quot; is only released when the main program uses that module. In that case, the module using the 'Optional' will also use the full Log::Report, otherwise the dressed-down Log::Report::Minimal version.</p>
<p>For the full documentation:</p>
<ul> <li>see Log::Report when it is used by main</li> <li>see Log::Report::Minimal otherwise</li>
</ul>
<p>The latter provides the same functions from the former, but is the simpelest possible way.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;<b>usedBy</b>()</dt> 
<dd>Returns the classes which loaded the optional module.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Optional version 1.08, built on September 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2013-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
