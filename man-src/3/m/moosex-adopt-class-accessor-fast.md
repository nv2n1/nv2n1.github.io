---
title: "MooseX::Adopt::Class::Accessor::Fast(3)"
name: "moosex-adopt-class-accessor-fast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-adopt-class-accessor-fast/"
description: "MooseX::Adopt::Class::Accessor::Fast – Hijack Class::Accessor::Fast in %INC;"
---

<p>MooseX::Adopt::Class::Accessor::Fast – <br/> Hijack Class::Accessor::Fast in %INC;</p> <h2>SYNOPSYS</h2>
<pre>    use MooseX::Adopt::Class::Accessor::Fast;
    use CAF::Using::Module;
    #that's it! JustWorks
</pre> <h2>DESCRIPTION</h2>
<p>This module attempts to hijack Class::Accessor::Fast in %INC and replace it with MooseX::Emulate::Class::Accessor::Fast. Make sure it is loaded before the classes you have that use &lt;Class::Accessor::Fast&gt;. It is meant as a tool to help you migrate your project from Class::Accessor::Fast, to <br/> MooseX::Emulate::Class::Accessor::Fast and ultimately, to Moose.</p> <h2>SEE ALSO</h2>
<p>Moose, Class::Accessor::Fast, MooseX::Emulate::Class::Accessor::Fast</p> <h2>AUTHORS</h2>
<dl> 
<dt>Matt S Trout</dt> 
 
<dt>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</dt> 

</dl> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
