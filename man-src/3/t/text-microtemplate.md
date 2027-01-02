---
title: "Text::MicroTemplate(3)"
name: "text-microtemplate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-microtemplate/"
description: "Text::MicroTemplate – Micro template engine with Perl5 language"
---

<p>Text::MicroTemplate – Micro template engine with Perl5 language</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::MicroTemplate qw(:all);
    # compile template, and render
    $renderer = build_mt('hello, &lt;?= $_[0] ?&gt;');
    $html = $renderer-&gt;('John')-&gt;as_string;
    # or in one line
    $html = render_mt('hello, &lt;?= $_[0] ?&gt;', 'John')-&gt;as_string;
    # complex form
    $mt = Text::MicroTemplate-&gt;new(
        template =&gt; 'hello, &lt;?= $query-&gt;param('user') ?&gt;',
    );
    $code = $mt-&gt;code;
    $renderer = eval &lt;&lt; "..." or die $@;
    sub {
        my \$query = shift;
        $code-&gt;();
    }
    ...
    $html = $renderer-&gt;(CGI-&gt;new)-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroTemplate is a standalone, fast, intelligent, extensible template engine with following features.</p> <h3>standalone</h3>
<p>Text::MicroTemplate does not rely on other CPAN modules.</p> <h3>fast</h3>
<p>Based on Mojo::Template, expressions in the template is perl code.</p> <h3>intelligent</h3>
<p>Text::MicroTemplate automatically escapes variables when and only when necessary.</p> <h3>extensible</h3>
<p>Text::MicroTemplate does not provide features like template cache or including other files by itself. However, it is easy to add you own (that suites the most to your application), by wrapping the result of the module (which is a perl expression).</p>
<p>The module only provides basic building blocks for a template engine. Refer to Text::MicroTemplate::File for higher-level interface.</p> <h2>TEMPLATE SYNTAX</h2>
<p>The template language is Perl5 itself!</p>

<pre>    # output the result of expression with automatic escape
    &lt;?= $expr ?&gt;             (tag style)
    ?= $expr                 (per-line)
    # execute perl code (tag style)
    &lt;? foo() ?&gt;
    ? foo()
    # comment (tag style)
    &lt;?# comment ?&gt;
    ?# comment
    # loops
    &lt;ul&gt;
    ? for my $item (@list) {
    &lt;li&gt;&lt;?= $item ?&gt;&lt;/li&gt;
    ? }
    &lt;/ul&gt;
</pre> <h2>EXPORTABLE FUNCTIONS</h2> <h3>build_mt($template)</h3>
<p>Returns a subref that renders given template. Parameters are equivalent to Text::MicroTemplate-&gt;new.</p>

<pre>    # build template renderer at startup time and use it multiple times
    my $renderer = build_mt('hello, &lt;?= $_[0] ?&gt;!');
    sub run {
        ...
        my $hello = $renderer-&gt;($query-&gt;param('user'));
        ...
    }
</pre> <h3>render_mt($template, @args)</h3>
<p>Utility function that combines build_mt and call to the generated template builder.</p>

<pre>    # render
    $hello = render_mt('hello, &lt;?= $_[0] ?&gt;!', 'John');
    # print as HTML
    print $hello-&gt;as_string;
    # use the result in another template (no double-escapes)
    $enc = render_mt('&lt;h1&gt;&lt;?= $_[0] ?&gt;&lt;/h1&gt;', $hello);
</pre>
<p>Internally, the function is equivalent to:</p>

<pre>    build_mt($template)-&gt;(@_);
</pre> <h3>encoded_string($str)</h3>
<p>wraps given string to an object that will not be escaped by the template engine</p> <h2>OO-STYLE INTERFACE</h2>
<p>Text::MicroTemplate provides OO-style interface to handle more complex cases.</p> <h3>new($template)</h3> <h3>new(%args)</h3> <h3>new(\%args)</h3>
<p>Constructs template renderer. In the second or third form, parameters below are recognized.</p>
<p><i>template</i></p>
<p>template string (mandatory)</p>
<p><i>escape_func</i></p>
<p>escape function (defaults to Text::MicroTemplate::escape_html), no escape when set to undef</p>
<p><i>package_name</i></p>
<p>package under where the renderer is compiled (defaults to caller package)</p>
<p><i>prepend</i></p>
<p>Prepends Perl code to the template.</p> <h3><b>code()</b></h3>
<p>returns perl code that renders the template when evaluated</p> <h3>filter(sub filter_func { ... })-&gt;(sub { template lines })</h3>
<p>filters given template lines</p>

<pre>    ? $_mt-&gt;filter(sub { s/Hello/Good bye/g })-&gt;(sub {
    Hello, John!
    ? })
</pre> <h2>DEBUG</h2>
<p>The &quot;MICRO_TEMPLATE_DEBUG&quot; environment variable helps debugging. The value 1 extends debugging messages, 2 reports compiled Perl code with &quot;warn()&quot;, 3 is like 2 but uses &quot;die()&quot;.</p> <h2>SEE ALSO</h2>
<p>Text::MicroTemplate::File</p>
<p>Text::MicroTemplate::Extended</p> <h2>AUTHOR</h2>
<p>Kazuho Oku &lt;kazuhooku gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF GMAIL COM&gt;</p>
<p>The module is based on Mojo::Template by Sebastian Riedel.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
