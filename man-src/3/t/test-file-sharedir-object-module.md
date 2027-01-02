---
title: "Test::File::ShareDir::Object::Module(3)"
name: "test-file-sharedir-object-module"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir-object-module/"
description: "Test::File::ShareDir::Object::Module – Object Oriented ShareDir creation for modules"
---

<p>Test::File::ShareDir::Object::Module – Object Oriented ShareDir creation for modules</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::File::ShareDir::Object::Module;
    my $dir = Test::File::ShareDir::Object::Module-&gt;new(
        root    =&gt; "some/path",
        modules =&gt; {
            "Hello::Nurse" =&gt; "share/HN"
        },
    );
    $dir-&gt;install_all_modules;
    $dir-&gt;add_to_inc;</code></pre><h2>METHODS</h2> <h3>&quot;module_names&quot;</h3>
<pre>    my @names = $instance-&gt;module_names();
</pre>
<p>Returns the names of all modules listed in the &quot;modules&quot; set.</p> <h3>&quot;module_share_target_dir&quot;</h3>
<pre>    my $dir = $instance-&gt;module_share_target_dir(&quot;Module::Name&quot;);
</pre>
<p>Returns the path where the &quot;ShareDir&quot; will be created for &quot;Module::Name&quot;</p> <h3>&quot;module_share_source_dir&quot;</h3>
<pre>    my $dir = $instance-&gt;module_share_source_dir(&quot;Module::Name&quot;);
</pre>
<p>Returns the path where the &quot;ShareDir&quot; will be <b>COPIED</b> <i>FROM</i> for &quot;Module::Name&quot;</p> <h3>&quot;install_module&quot;</h3>
<pre>    $instance-&gt;install_module(&quot;Module::Name&quot;);
</pre>
<p>Installs &quot;Module::Name&quot;'s &quot;ShareDir&quot;</p> <h3>&quot;install_all_modules&quot;</h3>
<pre>    $instance-&gt;install_all_modules();
</pre>
<p>Installs all &quot;module_names&quot;.</p> <h3>&quot;add_to_inc&quot;</h3>
<p><b>DEPRECATED:</b> Use &quot;register&quot; instead.</p> <h3>&quot;register&quot;</h3>
<pre>    $instance-&gt;register();
</pre>
<p>Adds the &quot;Tempdir&quot; &quot;ShareDir&quot; ( &quot;inc&quot; ) to the global @INC</p>
<p><i>Since 1.001000</i></p> <h3>&quot;clear&quot;</h3>
<pre>    $instance-&gt;clear();
</pre>
<p>Removes the &quot;Tempdir&quot; &quot;ShareDir&quot; ( &quot;inc&quot; ) from the global @INC</p>
<p><i>Since 1.001000</i></p> <h2>ATTRIBUTES</h2> <h3>&quot;inc&quot;</h3>
<p>A &quot;Test::File::ShareDir::Object::Inc&quot; object.</p> <h3>&quot;modules&quot;</h3>
<p>A hash of :</p>

<pre>    Module::Name =&gt; &quot;relative/path&quot;
</pre> <h3>&quot;root&quot;</h3>
<p>The origin all paths's are relative to.</p>
<p>( Defaults to &quot;cwd&quot; )</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
