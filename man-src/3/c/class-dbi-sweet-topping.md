---
title: "Class::DBI::Sweet::Topping(3)"
name: "class-dbi-sweet-topping"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-sweet-topping/"
description: "Class::DBI::Sweet::Topping provides a convenient AUTOLOAD for search, page, retrieve_next and retrieve_previous."
---

<pre>    Class::DBI::Sweet::Topping - Topping for Class::DBI::Sweet
</pre> <h2>SYNOPSIS</h2>
<pre><code>    MyApp::Article-&gt;find_title_and_created_on( $title, $created_on );
    MyApp::Article-&gt;search_title_and_created_on( $title, $created_on );
    MyApp::Article-&gt;count_title_and_created_on( $title, $created_on );
    MyApp::Article-&gt;page_title_and_created_on( $title, $created_on );
    MyApp::Article-&gt;next_by_created_by( { order_by =&gt; 'created_on' } );
    MyApp::Article-&gt;previous_by_created_by( { order_by =&gt; 'created_on' } );</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI::Sweet::Topping provides a convenient AUTOLOAD for search, page, retrieve_next and retrieve_previous.</p> <h2>AUTHORS</h2>
<p>Christian Hansen &lt;ch@ngmedia.com&gt;</p>
<p>Matt S Trout &lt;mstrout@cpan.org&gt;</p>
<p>Sebastian Riedel &lt;sri@oook.de&gt;</p> <h2>THANKS TO</h2>
<p>Danijel Milicevic, Jesse Sheidlower, Marcus Ramberg, Viljo Marrandi</p> <h2>SUPPORT</h2>
<p>#catalyst on &lt;irc://irc.perl.org&gt;</p>
<p>&lt;http://lists.rawmode.org/mailman/listinfo/catalyst&gt;</p>
<p>&lt;http://lists.rawmode.org/mailman/listinfo/catalyst-dev&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI::Sweet</p>
<p>Catalyst</p>
