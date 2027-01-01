---
title: "Text::Xslate(3)"
name: "text-xslate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate/"
description: "Text::Xslate – Scalable template engine for Perl5"
---

<p>Text::Xslate – Scalable template engine for Perl5</p> <h2>VERSION</h2>
<p>This document describes Text::Xslate version v3.5.9.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate qw(mark_raw);
    my $tx = Text::Xslate-&gt;new();
    my %vars = (
        title =&gt; 'A list of books',
        books =&gt; [
            { title =&gt; 'Islands in the stream' },
            { title =&gt; 'Programming Perl'      },
            # ...
        ],
        # mark HTML components as raw not to escape its HTML tags
        gadget =&gt; mark_raw('&lt;div class="gadget"&gt;...&lt;/div&gt;'),
    );
    # for files
    print $tx-&gt;render('hello.tx', \%vars);
    # for strings (easy but slow)
    my $template = q{
        &lt;h1&gt;&lt;: $title :&gt;&lt;/h1&gt;
        &lt;ul&gt;
        : for $books -&gt; $book {
            &lt;li&gt;&lt;: $book.title :&gt;&lt;/li&gt;
        : } # for
        &lt;/ul&gt;
    };
    print $tx-&gt;render_string($template, \%vars);</code></pre><h2>DESCRIPTION</h2>
<p><b>Xslate</b> is a template engine, tuned for persistent applications, safe as an HTML generator, and with rich features.</p>
<p>There are a lot of template engines in CPAN, for example Template-Toolkit, Text::MicroTemplate, HTML::Template, and so on, but all of them have some weak points: a full-featured template engine may be slow, while a fast template engine may be too simple to use. This is why Xslate is developed, which is the best template engine for web applications.</p>
<p>The concept of Xslate is strongly influenced by Text::MicroTemplate and Template-Toolkit 2, but the central philosophy of Xslate is different from them. That is, the philosophy is <b>sandboxing</b> that the template logic should not have no access outside the template beyond your permission.</p>
<p>Other remarkable features are as follows:</p> <h3>Features</h3>
<p><i>High performance</i></p>
<p>This engine introduces the virtual machine paradigm. Templates are compiled into intermediate code, and then executed by the virtual machine, which is highly optimized for rendering templates. Thus, Xslate is much faster than any other template engines.</p>
<p>The template roundup project by Sam Graham shows Text::Xslate got amazingly high scores in <i>instance_reuse</i> condition (i.e. for persistent applications).</p>
<dl> 
<dt>The template roundup project</dt> 
<dd>&lt;http://illusori.co.uk/projects/Template-Roundup/&gt;</dd> 
<dt>Perl Template Roundup October 2010 Performance vs Variant Report: instance_reuse</dt> 
<dd>&lt;http://illusori.co.uk/projects/Template-Roundup/201010/performance_vs_variant_by_feature_for_instance_reuse.html&gt;</dd>
</dl>
<p>There are also benchmarks in <i>benchmark/</i> directory in the Xslate distribution.</p>
<p><i>Smart escaping for HTML metacharacters</i></p>
<p>Xslate employs the <b>smart escaping strategy</b>, where a template engine escapes all the HTML metacharacters in template expressions unless users mark values as <b>raw</b>. That is, the output is unlikely to prone to XSS.</p>
<p><i>Template cascading</i></p>
<p>Xslate supports the <b>template cascading</b>, which allows you to extend templates with block modifiers. It is like a traditional template inclusion, but is more powerful.</p>
<p>This mechanism is also called as template inheritance.</p>
<p><i>Easiness to enhance</i></p>
<p>Xslate is ready to enhance. You can add functions and methods to the template engine and even add a new syntax via extending the parser.</p> <h2>INTERFACE</h2> <h3>Methods</h3>
<p><b><i>Text::Xslate-&gt;new(%options)</i></b><i></i></p>
<p>Creates a new Xslate template engine with options. You can reuse this instance for multiple calls to render().</p>
<p>Possible options are:</p>
<dl> 
<dt>&quot;path =&gt; \@path // ['.']&quot;</dt> 
<dd>Specifies the include paths, which may be directory names or virtual paths, i.e. HASH references which contain &quot;$file_name =&gt; $content&quot; pairs. <p>Note that if you use taint mode (&quot;-T&quot;), you have to give absolute paths to &quot;path&quot; and &quot;cache_dir&quot;. Otherwise you'll get errors because they depend on the current working directory which might not be secure.</p> </dd> 
<dt>&quot;cache =&gt; $level // 1&quot;</dt> 
<dd>Sets the cache level. <p>If &quot;$level == 1&quot; (default), Xslate caches compiled templates on the disk, and checks the freshness of the original templates every time.</p> <p>If &quot;$level &gt;= 2&quot;, caches will be created but the freshness will not be checked.</p> <p>&quot;$level == 0&quot; uses no caches, which is provided for testing.</p> </dd> 
<dt>&quot;cache_dir =&gt; $dir // &quot;$ENV{HOME}/.xslate_cache&quot;&quot;</dt> 
<dd>Specifies the directory used for caches. If $ENV{HOME} doesn't exist, &quot;File::Spec-&gt;tmpdir&quot; will be used. <p>You <b>should</b> specify this option for productions to avoid conflicts of template names.</p> </dd> 
<dt>&quot;function =&gt; \%functions&quot;</dt> 
<dd>Specifies a function map which contains name-coderef pairs. A function &quot;f&quot; may be called as f($arg) or &quot;$arg | f&quot; in templates. <p>Note that these registered functions have to return a <b>text string</b>, not a binary string unless you want to handle bytes in whole templates. Make sure what you want to use returns either a text string or a binary string.</p> <p>For example, some methods of &quot;Time::Piece&quot; might return a binary string which is encoded in UTF-8, so you'll want to decode their values.</p>  <pre>    # under LANG=ja_JP.UTF-8 on MacOSX (Darwin 11.2.0)
    use Time::Piece;
    use Encode qw(decode);
    sub ctime {
        my $ctime = Time::Piece-&gt;new-&gt;strftime; # UTF-8 encoded bytes
        return decode &quot;UTF-8&quot;, $ctime;
    }
    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            ctime =&gt; \&amp;ctime,
        },
        ...,
    );
    </pre> <p>Built-in functions are described in Text::Xslate::Manual::Builtin.</p> </dd> 
<dt>&quot;module =&gt; [$module =&gt; ?\@import_args, ...]&quot;</dt> 
<dd>Imports functions from <i>$module</i><i></i>, which may be a function-based or bridge module. Optional <i></i><i>@import_args</i><i></i> are passed to &quot;import&quot; as &quot;$module-&gt;import(@import_args)&quot;. <p>For example:</p>  <pre>    # for function-based modules
    my $tx = Text::Xslate-&gt;new(
        module =&gt; ['Digest::SHA1' =&gt; [qw(sha1_hex)]],
    );
    print $tx-&gt;render_string(
        '&lt;: sha1_hex($x).substr(0, 6) :&gt;',
        { x =&gt; foo() },
    ); # =&gt; 0beec7
    # for bridge modules
    my $tx = Text::Xslate-&gt;new(
        module =&gt; ['Text::Xslate::Bridge::Star'],
    );
    print $tx-&gt;render_string(
        '&lt;: $x.uc() :&gt;',
        { x =&gt; 'foo' },
    ); # =&gt; 'FOO'
    </pre> <p>Because you can use function-based modules with the &quot;module&quot; option, and also can invoke any object methods in templates, Xslate doesn't require specific namespaces for plugins.</p> </dd> 
<dt>&quot;html_builder_module =&gt; [$module =&gt; ?\@import_args, ...]&quot;</dt> 
<dd>Imports functions from <i>$module</i><i></i>, wrapping each function with html_builder().</dd> 
<dt>&quot;input_layer =&gt; $perliolayers // ':utf8'&quot;</dt> 
<dd>Specifies PerlIO layers to open template files.</dd> 
<dt>&quot;verbose =&gt; $level // 1&quot;</dt> 
<dd>Specifies the verbose level. <p>If &quot;$level == 0&quot;, all the possible errors will be ignored.</p> <p>If &quot;$level &gt;= 1&quot; (default), trivial errors (e.g. to print nil) will be ignored, but severe errors (e.g. for a method to throw the error) will be warned.</p> <p>If &quot;$level &gt;= 2&quot;, all the possible errors will be warned.</p> </dd> 
<dt>&quot;suffix =&gt; $ext // '.tx'&quot;</dt> 
<dd>Specify the template suffix, which is used for &quot;cascade&quot; and &quot;include&quot; in Kolon. <p>Note that this is used for static name resolution. That is, the compiler uses it but the runtime engine doesn't.</p> </dd> 
<dt>&quot;syntax =&gt; $name // 'Kolon'&quot;</dt> 
<dd>Specifies the template syntax you want to use. <p><i>$name</i><i></i> may be a short name (e.g. &quot;Kolon&quot;), or a fully qualified name (e.g. &quot;Text::Xslate::Syntax::Kolon&quot;).</p> <p>This option is passed to the compiler directly.</p> </dd> 
<dt>&quot;type =&gt; $type // 'html'&quot;</dt> 
<dd>Specifies the output content type. If <i>$type</i><i></i> is &quot;html&quot; or &quot;xml&quot;, smart escaping is applied to template expressions. That is, they are interpolated via the &quot;html_escape&quot; filter. If <i></i><i>$type</i><i></i> is &quot;text&quot; smart escaping is not applied so that it is suitable for plain texts like e-mails. <p><i>$type</i><i></i> may be <b>html</b>, <b>xml</b> (identical to &quot;html&quot;), and <b>text</b>.</p> <p>This option is passed to the compiler directly.</p> </dd> 
<dt>&quot;line_start =&gt; $token // $parser_defined_str&quot;</dt> 
<dd>Specify the token to start line code as a string, which &quot;quotemeta&quot; will be applied to. If you give &quot;undef&quot;, the line code style is disabled. <p>This option is passed to the parser via the compiler.</p> </dd> 
<dt>&quot;tag_start =&gt; $str // $parser_defined_str&quot;</dt> 
<dd>Specify the token to start inline code as a string, which &quot;quotemeta&quot; will be applied to. <p>This option is passed to the parser via the compiler.</p> </dd> 
<dt>&quot;tag_end =&gt; $str // $parser_defined_str&quot;</dt> 
<dd>Specify the token to end inline code as a string, which &quot;quotemeta&quot; will be applied to. <p>This option is passed to the parser via the compiler.</p> </dd> 
<dt>&quot;header =&gt; \@template_files&quot;</dt> 
<dd>Specify the header template files, which are inserted to the head of each template. <p>This option is passed to the compiler.</p> </dd> 
<dt>&quot;footer =&gt; \@template_files&quot;</dt> 
<dd>Specify the footer template files, which are inserted to the foot of each template. <p>This option is passed to the compiler.</p> </dd> 
<dt>&quot;warn_handler =&gt; \&amp;cb&quot;</dt> 
<dd>Specify the callback <i>&amp;cb</i> which is called on warnings.</dd> 
<dt>&quot;die_handler =&gt; \&amp;cb&quot;</dt> 
<dd>Specify the callback <i>&amp;cb</i> which is called on fatal errors.</dd> 
<dt>&quot;pre_process_handler =&gt; \&amp;cb&quot;</dt> 
<dd>Specify the callback <i>&amp;cb</i> which is called after templates are loaded from the disk in order to pre-process template. <p>For example:</p>  <pre>    # Remove whitespace from templates
    my $tx = Text::Xslate-&gt;new(
        pre_process_handler =&gt; sub {
            my $text = shift;
            $text=~s/\s+//g;
            return $text;
        }
    );
    </pre> <p>The first argument is the template text string, which can be both <b>text strings</b> and &quot;byte strings&quot;.</p> <p>This filter is applied only to files, not a string template for &quot;render_string&quot;.</p> </dd>
</dl>
<p><b>$tx</b><b><i>-&gt;render($file, \%vars) :Str</i></b><i></i></p>
<p>Renders a template file with given variables, and returns the result. <i>\%vars</i> is optional.</p>
<p>Note that <i>$file</i><i></i> may be cached according to the cache level.</p>
<p><b>$tx</b><b><i>-&gt;render_string($string, \%vars) :Str</i></b><i></i></p>
<p>Renders a template string with given variables, and returns the result. <i>\%vars</i> is optional.</p>
<p>Note that <i>$string</i><i></i> is never cached, so this method should be avoided in production environment. If you want in-memory templates, consider the <i>path</i> option for HASH references which are cached as you expect:</p>

<pre>    my %vpath = (
        'hello.tx' =&gt; 'Hello, &lt;: $lang :&gt; world!',
    );
    my $tx = Text::Xslate-&gt;new( path =&gt; \%vpath );
    print $tx-&gt;render('hello.tx', { lang =&gt; 'Xslate' });
</pre>
<p>Note that <i>$string</i><i></i> must be a text string, not a binary string.</p>
<p><b>$tx</b><b><i>-&gt;load_file($file) :Void</i></b><i></i></p>
<p>Loads <i>$file</i><i></i> into memory for following render(). Compiles and saves it as disk caches if needed.</p>
<p><b><i>Text::Xslate-&gt;current_engine :XslateEngine</i></b><i></i></p>
<p>Returns the current Xslate engine while executing. Otherwise returns &quot;undef&quot;. This method is significant when it is called by template functions and methods.</p>
<p><b><i>Text::Xslate-&gt;current_vars :HashRef</i></b><i></i></p>
<p>Returns the current variable table, namely the second argument of render() while executing. Otherwise returns &quot;undef&quot;.</p>
<p><b><i>Text::Xslate-&gt;current_file :Str</i></b><i></i></p>
<p>Returns the current file name while executing. Otherwise returns &quot;undef&quot;. This method is significant when it is called by template functions and methods.</p>
<p><b><i>Text::Xslate-&gt;current_line :Int</i></b><i></i></p>
<p>Returns the current line number while executing. Otherwise returns &quot;undef&quot;. This method is significant when it is called by template functions and methods.</p>
<p><b><i>Text::Xslate-&gt;print(...) :Void</i></b><i></i></p>
<p>Adds the argument into the output buffer. This method is available on executing.</p>
<p><b>$tx</b><b><i>-&gt;validate($file) :Void</i></b><i></i></p>
<p>Checks whether the syntax of <i>$file</i><i></i> is valid or invalid as Xslate. If it detects the invalid factor, this method throws the exception.</p> <h3>Exportable functions</h3>
<p><i>&quot;mark_raw($str :Str) :RawStr&quot;</i><i></i></p>
<p>Marks <i>$str</i><i></i> as raw, so that the content of <i></i><i>$str</i><i></i> will be rendered as is, so you have to escape these strings by yourself.</p>
<p>For example:</p>

<pre>    use Text::Xslate qw( mark_raw );
    my $tx   = Text::Xslate-&gt;new();
    my $tmpl = 'Mailaddress: &lt;: $email :&gt;';
    my %vars = (
        email =&gt; mark_raw('Foo &amp;lt;foo at example.com&amp;gt;'),
    );
    print $tx-&gt;render_string($tmpl, \%email);
    # =&gt; Mailaddress: Foo &amp;lt;foo@example.com&amp;gt;
</pre>
<p>This function is available in templates as the &quot;mark_raw&quot; filter, although the use of it is strongly discouraged.</p>
<p><i>&quot;unmark_raw($str :Str) :Str&quot;</i><i></i></p>
<p>Clears the raw marker from <i>$str</i><i></i>, so that the content of <i></i><i>$str</i><i></i> will be escaped before rendered.</p>
<p>This function is available in templates as the &quot;unmark_raw&quot; filter.</p>
<p><i>&quot;html_escape($str :Str) :RawStr&quot;</i><i></i></p>
<p>Escapes HTML meta characters in <i>$str</i><i></i>, and returns it as a raw string (see above). If <i></i><i>$str</i><i></i> is already a raw string, it returns <i></i><i>$str</i><i></i> as is.</p>
<p>By default, this function will automatically be applied to all template expressions.</p>
<p>This function is available in templates as the &quot;html&quot; filter, but you're better off using &quot;unmark_raw&quot; to ensure that expressions are html-escaped.</p>
<p><i>&quot;uri_escape($str :Str) :Str&quot;</i><i></i></p>
<p>Escapes URI unsafe characters in <i>$str</i><i></i>, and returns it.</p>
<p>This function is available in templates as the &quot;uri&quot; filter.</p>
<p><i>&quot;html_builder { block } | \&amp;function :CodeRef&quot;</i><i></i></p>
<p>Wraps a block or <i>&amp;function</i> with &quot;mark_raw&quot; so that the new subroutine will return a raw string.</p>
<p>This function is used to tell the xslate engine that <i>&amp;function</i> is an HTML builder that returns HTML sources. For example:</p>

<pre>    sub some_html_builder {
        my @args = @_;
        my $html;
        # build HTML ...
        return $html;
    }
    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            some_html_builder =&gt; html_builder(\&amp;some_html_builder),
        },
    );
</pre>
<p>See also Text::Xslate::Manual::Cookbook.</p> <h3>Command line interface</h3>
<p>The <a href="/docs/linux/man/1-xslate/">xslate</a>(1) command is provided as a CLI to the Text::Xslate module, which is used to process directory trees or to evaluate one liners. For example:</p>

<pre>    $ xslate -Dname=value -o dest_path src_path
    $ xslate -e 'Hello, &lt;: $ARGV[0] :&gt; wolrd!' Xslate
    $ xslate -s TTerse -e 'Hello, [% ARGV.0 %] world!' TTerse
</pre>
<p>See <b><a href="/docs/linux/man/1-xslate/">xslate</a></b>(1) for details.</p> <h2>TEMPLATE SYNTAX</h2>
<p>There are multiple template syntaxes available in Xslate.</p>
<dl> 
<dt>Kolon</dt> 
<dd><b>Kolon</b> is the default syntax, using &quot;&lt;: ... :&gt;&quot; inline code and &quot;: ...&quot; line code, which is explained in Text::Xslate::Syntax::Kolon.</dd> 
<dt>Metakolon</dt> 
<dd><b>Metakolon</b> is the same as Kolon except for using &quot;[% ... %]&quot; inline code and &quot;%% ...&quot; line code, instead of &quot;&lt;: ... :&gt;&quot; and &quot;: ...&quot;.</dd> 
<dt>TTerse</dt> 
<dd><b>TTerse</b> is a syntax that is a subset of Template-Toolkit 2 (and partially TT3), which is explained in Text::Xslate::Syntax::TTerse.</dd> 
<dt>HTMLTemplate</dt> 
<dd>There's HTML::Template compatible layers in CPAN. <p>Text::Xslate::Syntax::HTMLTemplate is a syntax for HTML::Template.</p> <p>HTML::Template::Parser is a converter from HTML::Template to Text::Xslate.</p> </dd>
</dl> <h2>NOTES</h2>
<p>There are common notes in Xslate.</p> <h3>Nil/undef handling</h3>
<p>Note that nil (i.e. &quot;undef&quot; in Perl) handling is different from Perl's. Basically it does nothing, but &quot;verbose =&gt; 2&quot; will produce warnings on it.</p>
<dl> 
<dt>to print</dt> 
<dd>Prints nothing.</dd> 
<dt>to access fields</dt> 
<dd>Returns nil. That is, &quot;nil.foo.bar.baz&quot; produces nil.</dd> 
<dt>to invoke methods</dt> 
<dd>Returns nil. That is, &quot;nil.foo().bar().baz()&quot; produces nil.</dd> 
<dt>to iterate</dt> 
<dd>Dealt as an empty array.</dd> 
<dt>equality</dt> 
<dd>&quot;$var == nil&quot; returns true if and only if <i>$var</i><i></i> is nil.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.1 or later.</p>
<p>If you have a C compiler, the XS backend will be used. Otherwise the pure Perl backend will be used.</p> <h2>TODO</h2>
<ul> <li>Context controls. e.g. &quot;&lt;: [ $foo-&gt;bar @list ] :&gt;&quot;.</li> <li>Augment modifiers.</li> <li>Default arguments and named arguments for macros.</li> <li>External macros. <p>Just idea: in the new macro concept, macros and external templates will be the same in internals:</p>  <pre>    : macro foo($lang) { &quot;Hello, &quot; ~ $lang ~ &quot; world!&quot; }
    : include foo { lang =&gt; 'Xslate' }
    : # =&gt; 'Hello, Xslate world!'
    : extern bar 'my/bar.tx';     # 'extern bar $file' is ok
    : bar( value =&gt; 42 );         # calls an external template
    : include bar { value =&gt; 42 } # ditto
    </pre> </li> <li>A &quot;too-safe&quot; HTML escaping filter which escape all the symbolic characters</li>
</ul> <h2>RESOURCES</h2>
<p>PROJECT HOME: &lt;https://github.com/xslate/&gt;</p>
<p>REPOSITORY: &lt;https://github.com/xslate/p5-Text-Xslate/&gt;</p> <h2>BUGS</h2>
<p>Please report issues at &lt;https://github.com/xslate/p5-Text-Xslate/issues&gt;. Patches are always welcome.</p> <h2>SEE ALSO</h2>
<p>Documents:</p>
<p>Text::Xslate::Manual</p>
<p>Xslate template syntaxes:</p>
<p>Text::Xslate::Syntax::Kolon</p>
<p>Text::Xslate::Syntax::Metakolon</p>
<p>Text::Xslate::Syntax::TTerse</p>
<p>Xslate command:</p>
<p>xslate</p>
<p>Other template modules that Xslate has been influenced by:</p>
<p>Text::MicroTemplate</p>
<p>Text::MicroTemplate::Extended</p>
<p>Text::ClearSilver</p>
<p>Template (Template::Toolkit)</p>
<p>HTML::Template</p>
<p>HTML::Template::Pro</p>
<p>Template::Alloy</p>
<p>Template::Sandbox</p>
<p>Benchmarks:</p>
<p>Template::Benchmark</p>
<p>Papers:</p>
<p>&lt;http://www.cs.usfca.edu/~parrt/papers/mvc.templates.pdf&gt; - Enforcing Strict Model-View Separation in Template Engines</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Thanks to lestrrat for the suggestion to the interface of render(), the contribution of Text::Xslate::Runner (was App::Xslate), and a lot of suggestions.</p>
<p>Thanks to tokuhirom for the ideas, feature requests, encouragement, and bug finding.</p>
<p>Thanks to gardejo for the proposal to the name <b>template cascading</b>.</p>
<p>Thanks to makamaka for the contribution of Text::Xslate::PP.</p>
<p>Thanks to jjn1056 to the concept of template overlay (now implemented as &quot;cascade with ...&quot;).</p>
<p>Thanks to typester for the various inspirations.</p>
<p>Thanks to clouder for the patch of adding &quot;AND&quot; and &quot;OR&quot; to TTerse.</p>
<p>Thanks to punytan for the documentation improvement.</p>
<p>Thanks to chiba for the bug reports and patches.</p>
<p>Thanks to turugina for the patch to fix Win32 problems</p>
<p>Thanks to Sam Graham for the bug reports.</p>
<p>Thanks to Mons Anderson for the bug reports and patches.</p>
<p>Thanks to hirose31 for the feature requests and bug reports.</p>
<p>Thanks to c9s for the contribution of the documents.</p>
<p>Thanks to shiba_yu36 for the bug reports.</p>
<p>Thanks to kane46taka for the bug reports.</p>
<p>Thanks to cho45 for the bug reports.</p>
<p>Thanks to shmorimo for the bug reports.</p>
<p>Thanks to ueda for the suggestions.</p> <h2>AUTHOR</h2>
<p>Fuji, Goro (gfx) &lt;gfuji@cpan.org&gt;.</p>
<p>Makamaka Hannyaharamitu (makamaka) (Text::Xslate::PP)</p>
<p>Maki, Daisuke (lestrrat) (Text::Xslate::Runner)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010-2013, Fuji, Goro (gfx). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
