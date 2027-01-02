---
title: "MooseX::Role::Strict(3)"
name: "moosex-role-strict"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-strict/"
description: "MooseX::Role::Strict – use strict 'roles'"
---

<p>MooseX::Role::Strict – use strict 'roles'</p> <h2>VERSION</h2>
<p>Version 0.05</p> <h2>SYNOPSIS</h2>
<p>This code will fail at composition time:</p><pre><code>    {
        package My::Role;
        use MooseX::Role::Strict;
        sub conflict {}
    }
    {
        package My::Class;
        use Moose;
        with 'My::Role';
        sub conflict {}
    }</code></pre><p>With an error message similar to the following:</p><pre><code>    The class My::Class has implicitly overridden the method (conflict) from
    role My::Role ...</code></pre><p>To resolve this, explicitly exclude the 'conflict' method:</p><pre><code>    {
        package My::Class;
        use Moose;
        with 'My::Role' =&gt; { -excludes =&gt; [ 'conflict' ] };
        sub conflict {}
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: this is ALPHA code. More features to be added later.</p>
<p>When using Moose::Role, a class which provides a method a role provides will silently override that method. This can cause strange, hard-to-debug errors when the role's methods are not called. Simple use &quot;MooseX::Role::Strict&quot; instead of &quot;Moose::Role&quot; and overriding a role's method becomes a composition-time failure. See the synopsis for a resolution.</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-role-strict at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooseX-Role-Strict&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooseX::Role::Strict
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooseX-Role-Strict&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooseX-Role-Strict&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooseX-Role-Strict&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooseX-Role-Strict/&gt;</p> </li>
</ul>  <h2>TODO</h2>
<p>Add &quot;-includes&quot; to make things easier:</p>

<pre> with 'Some::Role' =&gt; { -includes =&gt; 'bar' };
</pre>
<p>That reverses the sense of '-excludes' in case you're more interested in the interface than the implementation. I'm unsure of the syntax for auto-converting a role to a pure interface.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Curtis &quot;Ovid&quot; Poe, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
