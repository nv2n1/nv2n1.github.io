---
title: "Template::Plugin::Pod(3)"
name: "template-plugin-pod"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-pod/"
description: "Template::Plugin::Pod – Plugin interface to Pod::POM (Pod Object Model)"
---

<p>Template::Plugin::Pod – Plugin interface to Pod::POM (Pod Object Model)</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE Pod(podfile) %]
    [% FOREACH head1 = Pod.head1;
         FOREACH head2 = head1/head2;
           ...
         END;
       END
    %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin is an interface to the Pod::POM module.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Pod::POM</p>
