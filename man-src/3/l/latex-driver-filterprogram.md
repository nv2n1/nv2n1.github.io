---
title: "LaTeX::Driver::FilterProgram(3)"
name: "latex-driver-filterprogram"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-driver-filterprogram/"
description: "LaTeX::Driver::FilterProgram – LaTeX driver (FilterProgram)"
---

<p>LaTeX::Driver::FilterProgram – LaTeX driver (FilterProgram)</p> <h2>VERSION</h2>
<p>1.3.1</p> <h2>SYNOPSIS</h2>
<pre><code>  use LaTeX::Driver::FilterProgram;
  LaTeX::Driver::FilterProgram-&gt;execute(format =&gt; $format);</code></pre><h2>DESCRIPTION</h2>
<p>This module is not intended to be used except by the programs &quot;latex2pdf&quot;, &quot;latex2ps&quot; and &quot;latex2dvi&quot; that are included in the LaTeX::Driver distribution. It implements the guts of those filter programs.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>execute(%params)</dt> 
<dd>This is the only method. It implements the guts of the filter programs, gathering the parameters for the &quot;LaTeX::Driver&quot; object constructor from the command line options, along with the options passed from the calling script, which should be the format option. Having constructed a driver object it then runs the driver. <p>If the &quot;-tt2&quot; option is specified then the source document is taken to be a Template Toolkit template and a Template object is constructed and the template processed through that before being fed to the &quot;LaTeX::Driver&quot; module for latex formatting. Template variables may defined with the &quot;-define&quot; option and these are passed to the Template Toolkit processing stage (they are ignored if the &quot;-tt2&quot; option is not specified).</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The module invokes the &quot;LaTeX::Driver&quot; module and optionally the &quot;Template&quot; module. Any errors from those modules are propagated outwards.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>The module invokes the latex family of programs via the &quot;LaTeX::Driver&quot; module. Those programs have their own set of environment variables and configuration files.</p> <h2>DEPENDENCIES</h2>
<p>The module requires that the Template Toolkit is installed for the &quot;-tt2&quot; option.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;a.ford@ford-mason.co.uk&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2007 Andrew Ford. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
