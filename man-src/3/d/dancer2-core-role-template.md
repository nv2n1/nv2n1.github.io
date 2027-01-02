---
title: "Dancer2::Core::Role::Template(3)"
name: "dancer2-core-role-template"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-template/"
description: "Dancer2::Core::Role::Template – Role for template engines"
---

<p>Dancer2::Core::Role::Template – Role for template engines</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Any class that consumes this role will be able to be used as a template engine under Dancer2.</p>
<p>In order to implement this role, the consumer <b>must</b> implement the method &quot;render&quot;. This method will receive three arguments:</p>
<dl> 
<dt>$self</dt> 
 
<dt>$template</dt> 
 
<dt>$tokens</dt> 

</dl>
<p>Any template receives the following tokens, by default:</p>
<ul> <li>&quot;perl_version&quot; <p>Current version of perl, effectively $^V.</p> </li> <li>&quot;dancer_version&quot; <p>Current version of Dancer2, effectively &quot;Dancer2-&gt;VERSION&quot;.</p> </li> <li>&quot;settings&quot; <p>A hash of the application configuration.</p> </li> <li>&quot;request&quot; <p>The current request object.</p> </li> <li>&quot;params&quot; <p>A hash reference of all the parameters.</p> <p>Currently the equivalent of &quot;$request-&gt;params&quot;.</p> </li> <li>&quot;vars&quot; <p>The list of request variables, which is what you would get if you called the &quot;vars&quot; keyword.</p> </li> <li>&quot;session&quot; <p>The current session data, if a session exists.</p> </li>
</ul> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the template engine (e.g.: Simple).</p> <h3>charset</h3>
<p>The charset used by the template engine. This is typically set from the application's &quot;charset&quot; setting.</p> <h3>default_tmpl_ext</h3>
<p>The default file extension. If not provided, <b>tt</b> is used.</p> <h3>views</h3>
<p>Path to the directory containing the views.</p> <h3>layout</h3>
<p>Path to the directory containing the layouts.</p> <h3>layout_dir</h3>
<p>Relative path to the layout directory.</p>
<p>Default: <b>layouts</b>.</p> <h3>engine</h3>
<p>Contains the engine.</p> <h2>METHODS</h2> <h3>view_pathname($view)</h3>
<p>Returns the full path to the requested view.</p> <h3>layout_pathname($layout)</h3>
<p>Returns the full path to the requested layout.</p> <h3>pathname_exists($pathname)</h3>
<p>Returns true if the requested pathname exists. Can be used for either views or layouts:</p>

<pre>    $self-&gt;pathname_exists( $self-&gt;view_pathname( 'some_view' ) );
    $self-&gt;pathname_exists( $self-&gt;layout_pathname( 'some_layout' ) );
</pre> <h3>render_layout($layout, \%tokens, \$content)</h3>
<p>Render the layout with the applied tokens</p> <h3>apply_renderer($view, \%tokens)</h3> <h3>apply_layout($content, \%tokens, \%options)</h3> <h3>process($view, \%tokens, \%options)</h3> <h3>template($view, \%tokens, \%options)</h3> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
