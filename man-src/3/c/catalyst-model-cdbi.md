---
title: "Catalyst::Model::CDBI(3)"
name: "catalyst-model-cdbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-model-cdbi/"
description: "Catalyst::Model::CDBI – [DEPRECATED] CDBI Model Class"
---

<p>Catalyst::Model::CDBI – [DEPRECATED] CDBI Model Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # use the helper
    create model CDBI CDBI dsn user password
    # lib/MyApp/Model/CDBI.pm
    package MyApp::Model::CDBI;
    use base 'Catalyst::Model::CDBI';
    __PACKAGE__-&gt;config(
        dsn           =&gt; 'dbi:Pg:dbname=myapp',
        password      =&gt; '',
        user          =&gt; 'postgres',
        options       =&gt; { AutoCommit =&gt; 1 },
        relationships =&gt; 1
    );
    1;
    # As object method
    $c-&gt;comp('MyApp::Model::CDBI::Table')-&gt;search(...);
    # As class method
    MyApp::Model::CDBI::Table-&gt;search(...);</code></pre><h2>DESCRIPTION</h2>
<p>This is the &quot;Class::DBI&quot; model class. It's built on top of &quot;Class::DBI::Loader&quot;. &quot;Class::DBI&quot; is generally not used for new applications, with &quot;DBIx::Class&quot; being preferred instead. As such this model is deprecated and (mostly) unmaintained.</p>
<p>It is preserved here for older applications which still need it for backwards compatibility.</p> <h3>new</h3>
<p>Initializes Class::DBI::Loader and loads classes using the class config. Also attempts to borg all the classes.</p> <h2>SEE ALSO</h2>
<p>Catalyst, Class::DBI Class::DBI::Loader</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;</p> <h2>CONTRIBUTORS</h2>
<p>mst: Matt S Trout &quot;mst@shadowcat.co.uk&quot;</p>
<p>Arathorn: Matthew Hodgson &quot;matthew@arasphere.net&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2010 the Catalyst::Model::CDBI &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
