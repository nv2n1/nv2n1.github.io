---
title: "Text::Xslate::Syntax::TTerse(3)"
name: "text-xslate-syntax-tterse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-syntax-tterse/"
description: "Text::Xslate::Syntax::TTerse – An alternative syntax compatible with Template Toolkit 2"
---

<p>Text::Xslate::Syntax::TTerse – An alternative syntax compatible with Template Toolkit 2</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'TTerse',
    );
    print $tx-&gt;render_string(
        'Hello, [% dialect %] world!',
        { dialect =&gt; 'TTerse' }
    );
    # PRE_PROCESS/POST_PROCESS
    $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'TTerse',
        header =&gt; ['header.tt'],
        footer =&gt; ['footer.tt'],
    );</code></pre><h2>DESCRIPTION</h2>
<p>TTerse is a subset of the Template-Toolkit 2 (and partially 3) syntax, using &quot;[% ... %]&quot; tags and &quot;%% ...&quot; line code.</p>
<p>Note that TTerse itself has few methods and filters while Template-Toolkit 2 has a lot. See &quot;Text::Xslate::Bridge::*&quot; modules on CPAN which provide extra methods and filters if you want to use those features.</p>
<p>(TODO: I should concentrate on the difference between Template-Toolkit 2 and TTerse)</p> <h2>SYNTAX</h2>
<p>This supports a Template-Toolkit compatible syntax, although the details might be different.</p>
<p>Note that lower-cased keywords, which are inspired in Template-Toolkit 3, are also allowed.</p> <h3>Variable access</h3>
<p>Scalar access:</p>

<pre>    [%  var %]
    [% $var %]
    [% GET var # 'GET' is optional %]
</pre>
<p>Field access:</p>

<pre>    [% var.0 %]
    [% var.field %]
    [% var.accessor %]
    [% var.$field ]%
    [% var[$field] # TTerse specific %]
</pre>
<p>Variables may be HASH references, ARRAY references, or objects.</p>
<p>If <i>$var</i><i></i> is an object instance, you can call its methods.</p>

<pre>    [% $var.method() %]
    [% $var.method(1, 2, 3) %]
    [% $var.method(foo =&gt; [1, 2, 3]) %]
    [% $var.method({ foo =&gt; 'bar' }) %]
</pre> <h3>Expressions</h3>
<p>Almost the same as Text::Xslate::Syntax::Kolon, but &quot;infix:&lt;_&gt;&quot; for concatenation is supported for compatibility.</p> <h3>Loops</h3>
<pre>    [% FOREACH item IN arrayref %]
        * [% item %]
    [% END %]
</pre>
<p>Loop iterators are partially supported.</p>

<pre>    [% FOREACH item IN arrayref %]
        [%- IF loop.is_first -%]
        &lt;first&gt;
        [%- END -%]
        * [% loop.index %]  # 0 origin
        * [% loop.count     # loop.index + 1 %]
        * [% loop.body      # alias to arrayref %]
        * [% loop.size      # loop.body.size %]
        * [% loop.max_index # loop.size - 1 %]
        * [% loop.peek_next # loop.body[ loop.index + 1 %]
        * [% loop.peek_prev # loop.body[ loop.index - 1 %]
        [%- IF loop.is_last -%]
        &lt;last&gt;
        [%- END -%]
    [% END %]
</pre>
<p>Unlike Template-Toolkit, &quot;FOREACH&quot; doesn't accept a HASH reference, so you must convert HASH references to ARRAY references by keys(), values(), or kv() methods.</p>
<p>Template-Toolkit compatible names are also supported, but the use of them is discouraged because they are not easy to understand:</p>

<pre>    loop.max   # for loop.max_index
    loop.next  # for loop.peek_next
    loop.prev  # for loop.peek_prev
    loop.first # for loop.is_first
    loop.last  # for loop.is_last
</pre>
<p>Loop control statements, namely &quot;NEXT&quot; and &quot;LAST&quot;, are also supported in both &quot;FOR&quot; and &quot;WHILE&quot; loops.</p>

<pre>    [% FOR item IN data -%]
        [% LAST IF item == 42 -%]
        ...
    [% END -%]
</pre> <h3>Conditional statements</h3>
<pre>    [% IF logical_expression %]
        Case 1
    [% ELSIF logical_expression %]
        Case 2
    [% ELSE %]
        Case 3
    [% END %]
    [% UNLESS logical_expression %]
        Case 1
    [% ELSE %]
        Case 2
    [% END %]
    [% SWITCH expression %]
    [% CASE case1 %]
        Case 1
    [% CASE case2 %]
        Case 2
    [% CASE DEFAULT %]
        Case 3
    [% END %]
</pre> <h3>Functions and filters</h3>
<pre>    [% var | f %]
    [% f(var)  %]
</pre> <h3>Template inclusion</h3>
<p>The &quot;INCLUDE&quot; statement is supported.</p>

<pre>    [% INCLUDE &quot;file.tt&quot; %]
    [% INCLUDE $var %]
</pre>
<p>&quot;WITH variables&quot; syntax is also supported, although the &quot;WITH&quot; keyword is optional in Template-Toolkit:</p>

<pre>    [% INCLUDE &quot;file.tt&quot; WITH foo = 42, bar = 3.14 %]
    [% INCLUDE &quot;file.tt&quot; WITH
        foo = 42
        bar = 3.14
    %]
</pre>
<p>The &quot;WRAPPER&quot; statement is also supported. The argument of &quot;WRAPPER&quot;, however, must be string literals, because templates will be statically linked while compiling.</p>

<pre>    [% WRAPPER &quot;file.tt&quot; %]
    Hello, world!
    [% END %]
    %%# with variable
    [% WRAPPER &quot;file.tt&quot; WITH title = &quot;Foo!&quot; %]
    Hello, world!
    [% END %]
</pre>
<p>The content will be set into &quot;content&quot;, but you can specify its name with the &quot;INTO&quot; keyword.</p>

<pre>    [% WRAPPER &quot;foo.tt&quot; INTO wrapped_content WITH title = &quot;Foo!&quot; %]
    ...
    [% END %]
</pre>
<p>This is a syntactic sugar to template cascading. Here is a counterpart of the example in Kolon.</p>

<pre>    : macro my_content -&gt; {
        Hello, world!
    : }
    : cascade &quot;file.tx&quot; { content =&gt; my_content() }
</pre>
<p>Note that the WRAPPER option (&lt;http://template-toolkit.org/docs/manual/Config.html#section_WRAPPER&gt;) in Template-Toolkit is not supported directly. Instead, you can emulate it with &quot;header&quot; and &quot;footer&quot; options as follows:</p>

<pre>    my %vpath = (
        wrap_begin =&gt; '[% WRAPPER &quot;base&quot; %]',
        wrap_end =&gt; '[% END %]',
        base =&gt; 'Hello, [% content %] world!' . &quot;\n&quot;,
        content =&gt; 'Xslate',
    );
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'TTerse',
        path =&gt; \%vpath,
        header =&gt; ['wrap_begin'],
        footer =&gt; ['wrap_end'],
    );
    print $tx-&gt;render('content'); # =&gt; Hello, Xslate world!;
</pre> <h3>Macro blocks</h3>
<p>Definition:</p>

<pre>    [% MACRO foo BLOCK -%]
        This is a macro.
    [% END -%]
    [% MACRO add(a, b) BLOCK -%]
    [%  a + b -%]
    [% END -%]
</pre>
<p>Call:</p>

<pre>    [% foo()     %]
    [% add(1, 2) %]
</pre>
<p>Unlike Template-Toolkit, calling macros requires parens (&quot;()&quot;).</p> <h3>Virtual methods</h3>
<p>A few methods are supported in the Xslate core.</p>

<pre>    %% a.size();
    %% a.join(&quot;, &quot;);
    %% a.reverse();
    %% h.size();
    %% h.keys();
    %% h.values();
    %% h.kv();
</pre>
<p>However, there is a bridge mechanism that allows you to use external methods. For example, Text::Xslate::Bridge::TT2 provides the TT2 virtual methods for Xslate, which bridges Template::VMethods implementation.</p>

<pre>    use Text::Xslate::Bridge::TT2;
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'TTerse',
        module =&gt; [qw(Text::Xslate::Bridge::TT2)],
    );
   print $tx-&gt;render_string('[% &quot;foo&quot;.length() %]'); # =&gt; 3
</pre>
<p>See Text::Xslate::Bridge, or search for &quot;Text::Xslate::Bridge::*&quot; on CPAN.</p> <h3>Misc.</h3>
<p>CALL evaluates expressions, but does not print it.</p>

<pre>    [% CALL expr %]
</pre>
<p>SET and assignments, although the use of them are strongly discouraged.</p>

<pre>    [% SET var1 = expr1, var2 = expr2 %]
    [% var = expr %]
</pre>
<p>DEFAULT statements as a syntactic sugar to &quot;SET var = var // expr&quot;:</p>

<pre>    [% DEFAULT lang = &quot;TTerse&quot; %]
</pre>
<p>FILTER blocks to apply filters to text sections:</p>

<pre>    [% FILTER html -%]
    Hello, &lt;Xslate&gt; world!
    [% END -%]
</pre> <h2>COMPATIBILITY</h2>
<p>There are some differences between TTerse and Template-Toolkit.</p>
<ul> <li>&quot;INCLUDE&quot; of TTerse requires an expression for the file name, while that of Template-Toolkit allows a bare token:  <pre>    [% INCLUDE  foo.tt  # doesn't work! %]
    [% INCLUDE &quot;foo.tt&quot; # OK %]
    </pre> </li> <li>&quot;FOREACH item = list&quot; is forbidden in TTerse. It must be &quot;FOREACH item IN list&quot;.</li> <li>TTerse does not support plugins (i.e. &quot;USE&quot; directive), but understands the &quot;USE&quot; keyword as an alias to &quot;CALL&quot;, so you could use some simple plugins which do not depend on the context object of Template-Toolkit.  <pre>    use Template::Plugin::Math;
    use Template::Plugin::String;
    my $tt = Text::Xslate-&gt;new(...);
    mt %vars = (
        Math   =&gt; Template::Plugin::Math-&gt;new(),   # as a namespace
        String =&gt; Template::Plugin::String-&gt;new(), # as a prototype
    );
    print $tt-&gt;render_string(&lt;&lt;'T', \%vars);
    [% USE Math # does nothing actually, only for compatibility %]
    [% USE String %]
    [% Math.abs(-100)          # =&gt; 100 %]
    [% String.new(&quot;foo&quot;).upper # =&gt; FOO %]
    </pre> </li> <li>The following directives are not supported: &quot;INSERT&quot;, &quot;PROCESS&quot;, &quot;BLOCK&quot; as a named blocks, &quot;USE&quot; (but see above), &quot;PERL&quot;, &quot;RAWPERL&quot;, &quot;TRY&quot;, &quot;THROW&quot;, &quot;RETURN&quot;, &quot;STOP&quot;, &quot;CLEAR&quot;, &quot;META&quot;, &quot;TAGS&quot;, &quot;DEBUG&quot;, and &quot;VIEW&quot;. <p>Some might be supported in a future.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Template (Template::Toolkit)</p>
<p>Template::Tiny</p>
<p>Text::Xslate::Bridge::TT2</p>
<p>Text::Xslate::Bridge::TT2Like</p>
<p>Text::Xslate::Bridge::Alloy</p>
