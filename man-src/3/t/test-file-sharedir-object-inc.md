---
title: "Test::File::ShareDir::Object::Inc(3)"
name: "test-file-sharedir-object-inc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir-object-inc/"
description: "Test::File::ShareDir::Object::Inc – Shared tempdir object code to inject into @INC"
---

<p>Test::File::ShareDir::Object::Inc – Shared tempdir object code to inject into @INC</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::File::ShareDir::Object::Inc;
    my $inc = Test::File::ShareDir::Object::Inc-&gt;new();
    $inc-&gt;tempdir() # add files to here
    $inc-&gt;module_tempdir() # or here
    $inc-&gt;dist_tempdir() # or here
    $inc-&gt;add_to_inc;</code></pre><h2>DESCRIPTION</h2>
<p>This class doesn't do very much on its own.</p>
<p>It simply exists to facilitate &quot;tempdir&quot; creation, and the injection of those &quot;tempdir&quot;'s into @INC</p> <h2>METHODS</h2> <h3>&quot;add_to_inc&quot;</h3>
<p><b>DEPRECATED:</b> Use &quot;register&quot; instead.</p> <h3>&quot;register&quot;</h3>
<pre>    $instance-&gt;register;
</pre>
<p>Allows this &quot;Inc&quot; to be used.</p>
<p>Presently, this injects the associated &quot;tempdir&quot; into @INC</p>
<p><i>Since 1.001000</i></p> <h3>&quot;clear&quot;</h3>
<pre>    $instance-&gt;clear();
</pre>
<p>Prevents this &quot;Inc&quot; from being used.</p>
<p>Presently, this removes the &quot;tempdir&quot; from @INC</p>
<p><i>Since 1.001000</i></p> <h2>ATTRIBUTES</h2> <h3>&quot;tempdir&quot;</h3>
<p>A path to a &quot;tempdir&quot; of some description.</p> <h3>&quot;module_tempdir&quot;</h3>
<p>The &quot;module&quot; &quot;ShareDir&quot; base directory within the &quot;tempdir&quot;</p> <h3>&quot;dist_tempdir&quot;</h3>
<p>The &quot;dist&quot; &quot;ShareDir&quot; base directory within the &quot;tempdir&quot;</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
