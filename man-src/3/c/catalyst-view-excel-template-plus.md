---
title: "Catalyst::View::Excel::Template::Plus(3)"
name: "catalyst-view-excel-template-plus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-excel-template-plus/"
description: "Catalyst::View::Excel::Template::Plus – A Catalyst View for Excel::Template::Plus"
---

<p>Catalyst::View::Excel::Template::Plus – A Catalyst View for Excel::Template::Plus</p> <h2>SYNOPSIS</h2>
<p># use the helper to create your View</p><pre><code>    MyApp_create.pl view Excel Excel::Template::Plus</code></pre><h2>DESCRIPTION</h2>
<p>This is a Catalyst View subclass which can handle rendering excel content through Excel::Template::Plus.</p> <h2>CONFIG OPTIONS</h2>
<dl> 
<dt><i>etp_engine</i></dt> 
 
<dt><i>etp_config</i></dt> 
 
<dt><i>etp_params</i></dt> 

</dl> <h2>STASH OPTIONS</h2>
<dl> 
<dt><i>excel_disposition</i></dt> 
 
<dt><i>excel_filename</i></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>This really just handles consuming the configuration parameters.</dd> 
<dt><b>process</b></dt> 
 
<dt><b>get_template_filename</b></dt> 
 
<dt><b>get_template_params</b></dt> 
 
<dt><b>create_template_object</b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Robert Bohne &lt;rbo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2015 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
