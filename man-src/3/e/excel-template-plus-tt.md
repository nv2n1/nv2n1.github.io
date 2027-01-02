---
title: "Excel::Template::Plus::TT(3)"
name: "excel-template-plus-tt"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-plus-tt/"
description: "Excel::Template::Plus::TT – Extension of Excel::Template to use TT"
---

<p>Excel::Template::Plus::TT – Extension of Excel::Template to use TT</p> <h2>SYNOPSIS</h2>
<pre><code>  use Excel::Template::Plus::TT;
  
  # this is most commonly used through
  # the Excel::Template::Plus factory 
  
  my $template = Excel::Template::Plus::TT-&gt;new(
      template =&gt; 'greeting.tmpl',
      config   =&gt; { INCLUDE  =&gt; [ '/templates' ] },
      params   =&gt; { greeting =&gt; 'Hello' }
  );
  
  $template-&gt;param(location =&gt; 'World');
  
  $template-&gt;write_file('greeting.xls');</code></pre><h2>DESCRIPTION</h2>
<p>This is an engine for Excel::Template::Plus which replaces the standard Excel::Template template features with TT. See the Excel::Template::Plus docs for more information.</p> <h2>METHODS</h2> <h3>Accessors</h3>
<dl> 
<dt><b>config</b></dt> 
 
<dt><b>template</b></dt> 
 
<dt><b>template_class</b></dt> 
 
<dt><b>params</b></dt> 

</dl> <h3>Excel::Template compat methods</h3>
<dl> 
<dt><b>params ($name | </b><b>$name</b><b> =</b> $value)&gt;</dt> 
<dd>This provides access to getting and setting the parameters, it behaves exactly like the standard CGI.pm-style param method.</dd> 
<dt><b>output</b></dt> 
<dd>Returns the generated excel file.</dd> 
<dt><b>write_file ($filename)</b></dt> 
<dd>Writes the generated excel file to $filename.</dd>
</dl> <h3>Housekeeping</h3>
<dl> 
<dt><b>DEMOLISH</b></dt> 
<dd>This will cleanup any temp files generated in the process.</dd> 
<dt><b>meta</b></dt> 
<dd>Returns the metaclass.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>This module was inspired by Excel::Template::TT.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2014 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
