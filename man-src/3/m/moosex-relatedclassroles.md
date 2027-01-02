---
title: "MooseX::RelatedClassRoles(3)"
name: "moosex-relatedclassroles"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-relatedclassroles/"
description: "MooseX::RelatedClassRoles – Apply roles to a class related to yours"
---

<p>MooseX::RelatedClassRoles – Apply roles to a class related to yours</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Class;
    use Moose;
    has driver_class =&gt; (
      isa =&gt; 'MyApp::Driver',
    );
    with 'MooseX::RelatedClassRoles' =&gt; { name =&gt; 'driver' };
    # ...
    my $obj = My::Class-&gt;new(driver_class =&gt; "Some::Driver");
    $obj-&gt;apply_driver_class_roles("Other::Driver::Role");</code></pre><h2>DESCRIPTION</h2>
<p>Frequently, you have to use a class that provides some &quot;foo_class&quot; accessor or attribute as a method of dependency injection. Use this role when you'd rather apply roles to make your custom &quot;foo_class&quot; instead of manually setting up a subclass.</p> <h2>PARAMETERS</h2> <h3>name</h3>
<p>A string naming the related class. &quot;driver&quot; in the &quot;SYNOPSIS&quot;. Required.</p> <h3>class_accessor_name</h3>
<p>A string naming the related class accessor. &quot;driver_class&quot; in the &quot;SYNOPSIS&quot;. Defaults to appending &quot;_class&quot; to the &quot;name&quot;.</p> <h3>apply_method_name</h3>
<p>A string naming the role applying method. &quot;apply_driver_class_names&quot; in the &quot;SYNOPSIS&quot;. Defaults to adding &quot;apply_&quot; and &quot;_names&quot; to the &quot;class_accessor_name&quot;.</p> <h2>BLAME</h2>
<pre>    Florian Ragwitz (rafl)
</pre> <h2>AUTHOR</h2>
<pre>  Hans Dieter Pearcey &lt;hdp@cpan.org&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Hans Dieter Pearcey &lt;hdp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
