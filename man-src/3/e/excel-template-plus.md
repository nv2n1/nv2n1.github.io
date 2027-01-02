---
title: "Excel::Template::Plus(3)"
name: "excel-template-plus"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-plus/"
description: "Excel::Template::Plus – An extension to the Excel::Template module"
---

<p>Excel::Template::Plus – An extension to the Excel::Template module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Excel::Template::Plus;
  
  my $template = Excel::Template::Plus-&gt;new(
      engine   =&gt; 'TT',
      template =&gt; 'greeting.tmpl',
      config   =&gt; { INCLUDE  =&gt; [ '/templates' ] },
      params   =&gt; { greeting =&gt; 'Hello' }
  );
  
  $template-&gt;param(location =&gt; 'World');
  
  $template-&gt;write_file('greeting.xls');</code></pre><h2>DISCLAIMER</h2>
<p>This is the very first release of this module, it is an idea that I and Rob Kinyon (the author of Excel::Template) had discussed many times, but never got around to doing. This is the first attempt at bring this to reality, it may change <b>radically</b> as it evolves, so be warned.</p> <h2>DESCRIPTION</h2>
<p>This module is an extension of the Excel::Template module, which allows the user to use various &quot;engines&quot; from which you can create Excel files through Excel::Template.</p>
<p>The idea is to use the existing (and very solid) excel file generation code in Excel::Template, but to extend its more templatey bits with more powerful options.</p>
<p>The only engine currently provided is the Template Toolkit engine, which replaces Excel::Template's built in template features (the LOOP, and IF constructs) with the full power of TT. This is similar to the module Excel::Template::TT, but expands on that even further to try and create a more extensive system.</p>
<p>You can use this module to create Excel::Template-compatible XML files using one of the supported engines. For example, with the TT engine you could create a Excel::Template XML file like:</p>

<pre>  &lt;workbook&gt;
    &lt;worksheet name=&quot;[% worksheet_name %]&quot;&gt;
     [% my_cols = get_list_of_columns %]
      &lt;row&gt;
     [% FOR col = my_cols %]
       &lt;bold&gt;&lt;cell&gt;[% col %]&lt;/cell&gt;&lt;/bold&gt;
     [% END %]
      &lt;/row&gt;
     [% FOR my_row = get_list_of_objects %]
      &lt;row&gt;
         [% FOR col = my_cols %]
          &lt;cell&gt;[% my_row.$col %]&lt;/cell&gt;
         [% END %]
      &lt;/row&gt;
     [% END %]
    &lt;/worksheet&gt;
  &lt;/workbook&gt;
</pre>
<p>Your TT template thus creates a XML file suitable to handing over to Excel::Template for processing. Excel::Template::Plus simplifies the template-creation and handing-over process.</p>
<p>Future engine/plans include:</p>
<dl> 
<dt>Pure Perl</dt> 
<dd>This would allow you to write you Excel::Template files using Perl itself which would then output the XML for Excel::Template to consume. This would be modeled after the recently released Template::Declare module perhaps.</dd> 
<dt>TT Plugins/Macros/Wrappers</dt> 
<dd>This is basically anything which will make the TT engine easier to write templates for. I have experimented with some of these things, but I was not happy with any of them enough to release them yet.</dd> 
<dt>HTML::Template</dt> 
<dd>Excel::Template's templating features are based on HTML::Template, but the HTML::Template plugins and other goodies are not compatible. This engine would bring those things to Excel::Template.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new (%options)</b></dt> 
<dd>This method basically serves as a factory for creating new engine instances (for which Excel::Template::Plus::TT is the only one currently). The only parameter that it requires is <i>engine</i>, all other parameters are passed onto the engine's constructor (see the individual docs for more details on what is required).</dd> 
<dt><b>meta</b></dt> 
<dd>Access to the metaclass.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>This module came out of several discussions I had with Rob Kinyon.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2014 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
