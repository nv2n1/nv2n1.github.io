---
title: "MooseX::Has::Sugar(3)"
name: "moosex-has-sugar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-has-sugar/"
description: "MooseX::Has::Sugar – Sugar Syntax for moose 'has' fields"
---

<p>MooseX::Has::Sugar – Sugar Syntax for moose 'has' fields</p> <h2>VERSION</h2>
<p>version 1.000006</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose;
  use MooseX::Types::Moose;
  use MooseX::Has::Sugar;
  has attrname      =&gt; ( isa =&gt; Str, ro, required   );
  has otherattrname =&gt; ( isa =&gt; Str, rw, lazy_build );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MooseX::Has::Sugar&quot; and its related modules provide simple, short-hand, bare-word functions that act as declarative macros for greatly compacting &quot;Moose&quot; &quot;has&quot; declarations, in a similar way to those provided by the declarative subroutines provided by &quot;MooseX::Types&quot;</p>
<p>This provides:</p>
<ul> <li>Less typing when defining &quot;has&quot; constraints</li> <li>Faster, more skim-readable blocks of &quot;has&quot; constraints</li> <li>Perl Language Level syntax validation at compile time</li>
</ul> <h2>BENEFITS</h2> <h3>Reduced Typing in &quot;has&quot; declarations.</h3>
<p>The constant need to type &quot;=&gt;&quot; and '' is fine for one-off cases, but the instant you have more than about 4 attributes it starts to get annoying.</p> <h3>More compact declarations.</h3>
<p>Reduces much of the redundant typing in most cases, which makes your life easier, and makes it take up less visual space, which makes it faster to read.</p> <h3>No String Worries</h3>
<p>Strings are often problematic, due to white-space etc. Noted that if you do happen to mess them up, Moose should at <i>least</i> warn you that you've done something daft. Using this alleviates that worry.</p> <h2>COMPARISONS</h2> <h3>Classical Moose</h3>
<pre>    has foo =&gt; (
            isa =&gt; 'Str',
            is  =&gt; 'ro',
            required =&gt; 1,
    );
    has bar =&gt; (
            isa =&gt; 'Str',
            is =&gt; 'rw'
            lazy_build =&gt; 1,
    );
</pre> <h3>Lazy Evil way to do it:</h3>
<p><b>PLEASE DO NOT DO THIS</b></p>

<pre>    has qw( foo isa Str is ro required 1 );
    has qw( bar isa Str is rw lazy_build 1 );
</pre> <h3>With this module</h3>
<p>( and with MooseX::Types )</p>

<pre>    use MooseX::Types::Moose qw( Str );
    use MooseX::Has::Sugar;
    has foo =&gt; (
            isa =&gt; Str,
            ro,
            required,
    );
    has bar =&gt; (
            isa =&gt; Str,
            rw,
            lazy_build,
    );
</pre>
<p>Or even</p>

<pre>    use MooseX::Types::Moose qw( Str );
    use MooseX::Has::Sugar;
    has foo =&gt; ( isa =&gt; Str, ro,  required, );
    has bar =&gt; ( isa =&gt; Str, rw,  lazy_build, );
</pre> <h2>ALTERNATIVE FORMS</h2> <h3>Basic &quot;is&quot; Expansion Only</h3>
<p>( using ::Sugar::Minimal instead )</p>

<pre>    use MooseX::Types::Moose qw( Str );
    use MooseX::Has::Sugar::Minimal;
    has foo =&gt; (
            isa =&gt; Str,
            is  =&gt; ro,
            required =&gt; 1,
    );
    has bar =&gt; (
            isa =&gt; Str,
            is =&gt; rw,
            lazy_build =&gt; 1,
    );
</pre> <h3>Attribute Expansions with Basic Expansions</h3>
<p>( Combining parts of this and ::Sugar::Minimal )</p>

<pre>    use MooseX::Types::Moose qw( Str );
    use MooseX::Has::Sugar::Minimal;
    use MooseX::Has::Sugar qw( :attrs );
    has foo =&gt; (
            isa =&gt; Str,
            is  =&gt; ro,
            required,
    );
    has bar =&gt; (
            isa =&gt; Str,
            is =&gt; rw,
            lazy_build,
    );
</pre> <h2>EXPORT GROUPS</h2> <h3>&quot;:default&quot;</h3>
<p>Since 0.0300, this exports all our syntax, the same as &quot;:attrs&quot; &quot;:isattrs&quot;. Primarily because I found you generally want all the sugar, not just part of it. This also gets rid of that nasty exclusion logic.</p> <h3>&quot;:isattrs&quot;</h3>
<p>This exports &quot;ro&quot;, &quot;rw&quot; and &quot;bare&quot; as lists, so they behave as stand-alone attributes like &quot;lazy&quot; does.</p>

<pre>    has foo =&gt; (
            required,
            isa =&gt; 'Str',
            ro,
    );
</pre>
<p><b>NOTE: This option is incompatible with ::Sugar::Minimal</b> : &quot;CONFLICTS&quot;</p> <h3>&quot;:attrs&quot;</h3>
<p>This exports &quot;lazy&quot; , &quot;lazy_build&quot; and &quot;required&quot;, &quot;coerce&quot;, &quot;weak_ref&quot; and &quot;auto_deref&quot; as subs that assume positive.</p>

<pre>    has foo =&gt; (
            required,
            isa =&gt; 'Str',
    );
</pre>
<p><b>NOTE: This option is incompatible with MooseX::Types and Moose's Type Constraints Module</b> : &quot;CONFLICTS&quot;</p> <h3>&quot;:is&quot;</h3>
<p><b>DEPRECATED</b>. See ::Sugar::Minimal for the same functionality</p> <h3>&quot;:allattrs&quot;</h3>
<p><b>DEPRECATED</b>, just use &quot;:default&quot; or do</p>

<pre>    use MooseX::Has::Sugar;
</pre> <h2>EXPORTED FUNCTIONS</h2> <h3>&quot;bare&quot;</h3>
<p>returns &quot;('is','bare')&quot;</p> <h3>&quot;ro&quot;</h3>
<p>returns &quot;('is','ro')&quot;</p> <h3>&quot;rw&quot;</h3>
<p>returns &quot;('is','rw')&quot;</p> <h3>&quot;required&quot;</h3>
<p>returns &quot;('required',1)&quot;</p> <h3>&quot;lazy&quot;</h3>
<p>returns &quot;('lazy',1)&quot;</p> <h3>&quot;lazy_build&quot;</h3>
<p>returns &quot;('lazy_build',1)&quot;</p> <h3>&quot;weak_ref&quot;</h3>
<p>returns &quot;('weak_ref',1)&quot;</p> <h3>&quot;coerce&quot;</h3>
<p>returns &quot;('coerce',1)&quot;</p>
<p><b>WARNING:</b> Conflict with MooseX::Types and Moose::Util::TypeConstraints, see &quot;CONFLICTS&quot;.</p> <h3>&quot;auto_deref&quot;</h3>
<p>returns &quot;('auto_deref',1)&quot;</p> <h2>CONFLICTS</h2> <h3>MooseX::Has::Sugar::Minimal</h3> <h3>MooseX::Has::Sugar::Saccharin</h3>
<p>This module is not intended to be used in conjunction with <br/> ::Sugar::Minimal or ::Sugar::Saccharin</p>
<p>We export many of the same symbols and its just not very sensible.</p> <h3>MooseX::Types</h3> <h3>Moose::Util::TypeConstraints</h3>
<p>due to exporting the &quot;coerce&quot; symbol, using us in the same scope as a call to</p>

<pre>    use MooseX::Types ....
</pre>
<p>or <br/> use Moose::Util::TypeConstraints</p>
<p>will result in a symbol collision.</p>
<p>We recommend using and creating proper type libraries instead, ( which will absolve you entirely of the need to use MooseX::Types and MooseX::Has::Sugar(::*)? in the same scope )</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
