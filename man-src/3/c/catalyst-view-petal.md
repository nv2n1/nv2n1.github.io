---
title: "Catalyst::View::Petal(3)"
name: "catalyst-view-petal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-petal/"
description: "Catalyst::View::Petal – Petal View Class"
---

<p>Catalyst::View::Petal – Petal View Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # use the helper
    create.pl view Petal Petal
    # lib/MyApp/View/Petal.pm
    package MyApp::View::Petal;
    use base 'Catalyst::View::Petal';
    __PACKAGE__-&gt;config(
        input              =&gt; 'XML',
        output             =&gt; 'XML',
        error_on_undef_var =&gt; 0
    );
    1;
    # Meanwhile, maybe in an 'end' action
    $c-&gt;forward('MyApp::View::Petal');</code></pre><h2>DESCRIPTION</h2>
<p>This is the &quot;Petal&quot; view class. Your subclass should inherit from this class.</p> <h3>METHODS</h3>
<dl> 
<dt>process</dt> 
<dd>Renders the template specified in &quot;$c-&gt;stash-&gt;{template}&quot; or &quot;$c-&gt;request-&gt;match&quot;. Template variables are set up from the contents of &quot;$c-&gt;stash&quot;, augmented with &quot;base&quot; set to &quot;$c-&gt;req-&gt;base&quot;, &quot;c&quot; to $c and &quot;name&quot; to &quot;$c-&gt;config-&gt;{name}&quot;. Output is stored in &quot;$c-&gt;response-&gt;body&quot;.</dd> 
<dt>config</dt> 
<dd>This allows your view subclass to pass additional settings to the Petal config hash.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Petal, Catalyst, Catalyst::Base.</p> <h2>AUTHOR</h2>
<p>Christian Hansen, &quot;ch@ngmedia.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
