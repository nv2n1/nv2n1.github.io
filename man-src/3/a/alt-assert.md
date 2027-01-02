---
title: "Alt::Assert(3)"
name: "alt-assert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alt-assert/"
description: "Alt::Assert – Assert alternate module implementation"
---

<p>Alt::Assert – Assert alternate module implementation</p> <h2>SYNOPSIS</h2>
<p>Assuming there is a CPAN module Foo::Bar and mst wants to write an ALTernate called Alt::Foo::Bar::MSTROUT.</p><p>In mst's Foo::Bar, there is the following line:</p><pre><code>    use constant ALT =&gt; 'MSTROUT';</code></pre><p>In the alt module:</p><pre><code>    package Alt::Foo::Bar::MSTROUT;
    use Alt::Assert; # imports assert()
    1;</code></pre><p>Users use mst's Foo::Bar as normal, just like they would use the original Foo::Bar:</p><pre><code>    use Foo::Bar -various =&gt; [qw(weird import)], {API=&gt;'things'};</code></pre><p>or:</p><pre><code>    require Foo::Bar;</code></pre><p>If they want to assert they have the mst version, they can:</p><pre><code>    use Foo::Bar -various =&gt; [qw(weird import)], {API=&gt;'things'};
    use Alt::Foo::Bar::MSTROUT;</code></pre><p>or:</p><pre><code>    require Foo::Bar;
    require Alt::Foo::Bar::MSTROUT;
    Alt::Foo::Bar::MSTROUT-&gt;assert;</code></pre><h2>DESCRIPTION</h2>
<p>Alt::Assert can be used to assert that the loaded module is the wanted alternate implementation. Using the Synopsis' example, there can be different Foo::Bar installed, either from the original distribution, or from one of the alternate ones. Each alternate might be slightly incompatible with the original. The existence of Alt::Foo::Bar::MSTROUT in the installation does not necessarily ensure that the installed Foo::Bar is from the same alternate distribution, since an installer can replace Foo::Bar from another distribution. That is why one might need to do this assertion.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Alt</dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2014. Ingy döt Net.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
