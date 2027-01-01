---
title: "Text::Xslate::Manual::Cookbook(3)"
name: "text-xslate-manual-cookbook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-manual-cookbook/"
description: "Text::Xslate::Manual::Cookbook – How to cook Xslate templates"
---

<p>Text::Xslate::Manual::Cookbook – How to cook Xslate templates</p> <h2>DESCRIPTION</h2>
<p>The Xslate cookbook is a set of recipes showing Xslate features.</p> <h2>RECIPES</h2> <h3>How to manage HTML forms</h3>
<p>Managing HTML forms is an important issue for web applications. You're better off using modules that manage HTML forms rather than managing this yourself in your templates. This section proposes two basic solutions: using FillInForm and HTML form builders.</p>
<p>In both solutions, you should not use the &quot;mark_raw&quot; filter in templates, which easily creates <b>security holes</b>. Instead, application code should be responsible for calling the &quot;mark_raw&quot; function that &quot;Text::Xslate&quot; can export.</p>
<p><i>Using FillInForm</i></p>
<p>One solution to manage HTML forms is to use FillInForm modules with the block filter syntax.</p>
<p>Example code using &quot;HTML::FillInForm&quot;:</p>

<pre>    #!perl -w
    use strict;
    use Text::Xslate qw(html_builder);
    use HTML::FillInForm; # HTML::FillInForm::Lite is okay
    sub fillinform {
        my($q) = @_;
        my $fif = HTML::FillInForm-&gt;new();
        return html_builder {
            my($html) = @_;
            return $fif-&gt;fill(\$html, $q);
        };
    }
    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            fillinform =&gt; \&amp;fillinform,
        },
    );
    my %vars = (
        q =&gt; { foo =&gt; &quot;&lt;filled value&gt;&quot; },
    );
    print $tx-&gt;render_string(&lt;&lt;'T', \%vars);
    FillInForm:
    : block form | fillinform($q) -&gt; {
    &lt;form&gt;
    &lt;input type=&quot;text&quot; name=&quot;foo&quot; /&gt;
    &lt;/form&gt;
    : }
    T
</pre>
<p>Output:</p>

<pre>    FillInForm:
    &lt;form&gt;
    &lt;input type=&quot;text&quot; name=&quot;foo&quot; value=&quot;&amp;lt;filled value&amp;gt;&quot; /&gt;
    &lt;/form&gt;
</pre>
<p>Because HTML::FillInForm::Lite provides a &quot;fillinform&quot; function, it becomes even simpler:</p>

<pre>    use HTML::FillInForm::Lite qw(fillinform);
    my $tx = Text::Xslate-&gt;new(
        function =&gt; { fillinform =&gt; html_builder(\&amp;fillinform) },
    );
</pre>
<p>From 1.5018 on, &quot;html_builder_module&quot; is supported for HTML builder modules like &quot;HTML::FillInForm&quot;. Just import HTML builder functions with &quot;html_builder_module&quot; option.</p>

<pre>    my $tx = Text::Xslate-&gt;new(
        html_builder_module =&gt; [ 'HTML::FillInForm::Lite' =&gt; [qw(fillinform)] ],
    );
</pre>
<p>See also HTML::FillInForm or HTML::FillInForm::Lite for details.</p>
<p><i>Using HTML form builders</i></p>
<p>Another solution to manage HTML forms is to use form builders. In such cases, all you have to do is to apply mark_raw() to HTML parts.</p>
<p>Here is a PSGI application that uses &quot;HTML::Shakan&quot;:</p>

<pre>    #!psgi
    use strict;
    use warnings;
    use Text::Xslate qw(mark_raw);
    use HTML::Shakan;
    use Plack::Request;
    my $tx = Text::Xslate-&gt;new();
    sub app {
        my($env) = @_;
        my $req  = Plack::Request-&gt;new($env);
        my $shakan = HTML::Shakan-&gt;new(
            request =&gt; $req,
            fields  =&gt; [ TextField(name =&gt; 'name', label =&gt; 'Your name: ') ],
        );
        my $res = $req-&gt;new_response(200);
        # do mark_raw here, not in templates
        my $form = mark_raw($shakan-&gt;render());
        $res-&gt;body( $tx-&gt;render_string(&lt;&lt;'T', { form =&gt; $form }) );
    &lt;!doctype html&gt;
    &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Building form&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
    &lt;form&gt;
    &lt;p&gt;
    Form:&lt;br /&gt;
    &lt;: $form :&gt;
    &lt;/p&gt;
    &lt;/body&gt;
    &lt;/html&gt;
    T
        return $res-&gt;finalize();
    }
    return \&amp;app;
</pre>
<p>Output:</p>

<pre>    &lt;!doctype html&gt;
    &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Building form&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
    &lt;form&gt;
    &lt;p&gt;
    Form:&lt;br /&gt;
    &lt;label for=&quot;id_name&quot;&gt;Your name&lt;/label&gt;
    &lt;input id=&quot;id_name&quot; name=&quot;name&quot; type=&quot;text&quot; value=&quot;&amp;lt;Xslate&amp;gt;&quot; /&gt;
    &lt;/p&gt;
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>See also HTML::Shakan for details.</p> <h3>How to use Template Toolkit's WRAPPER feature in Kolon</h3>
<p>Use template cascading, which is a super-set of the &quot;WRAPPER&quot; directive.</p>
<p><i>wrapper.tx</i>:</p>

<pre>    &lt;div class=&quot;wrapper&quot;&gt;
    block content -&gt; { }
    &lt;/div&gt;
</pre>
<p><i>content.tx</i></p>

<pre>    : cascade wrapper
    : override content -&gt; {
        Hello, world!
    : }
</pre>
<p>Output:</p>

<pre>    &lt;div class=&quot;wrapper&quot;&gt;
        Hello, world!
    &lt;/div&gt;
</pre>
<p><i>Template cascading</i></p>
<p>Xslate supports <b>template cascading</b>, which allows you to extend templates with block modifiers. It is like traditional template inclusion, but is more powerful.</p>
<p>This mechanism is also called as template inheritance.</p>
<p>See also &quot;Template cascading&quot; in Text::Xslate.</p> <h3>How to map __DATA__ sections to the include path</h3>
<p>Use &quot;Data::Section::Simple&quot;, and the &quot;path&quot; option of new(), which accepts HASH references which contain &quot;$file_name =&gt; $content&quot; mapping.</p>

<pre>    use Text::Xslate;
    use Data::Section::Simple;
    my $vpath = Data::Section::Simple-&gt;new()-&gt;get_data_section();
    my $tx = Text::Xslate-&gt;new(
        path =&gt; [$vpath],
    );
    print $tx-&gt;render('child.tx');
    __DATA__
    @@ base.tx
    &lt;html&gt;
    &lt;body&gt;&lt;: block body -&gt; { :&gt;default body&lt;: } :&gt;&lt;/body&gt;
    &lt;/html&gt;
    @@ child.tx
    : cascade base;
    : override body -&gt; {
    child body
    : } # endblock body
</pre>
<p>This feature is directly inspired by Text::MicroTemplate::DataSection, and originated from Mojolicious.</p>
<p>See also Data::Section::Simple, Text::MicroTemplate::DataSection, and Mojolicious.</p> <h3>How to interpolate data into JavaScript sections without XSS</h3>
<p>Because Xslate escapes only HTML meta characters, you must escape JavaScript meta characters by yourself when you put data into &quot;&lt;script&gt; ... &lt;/script&gt;&quot; sections.</p>
<p>The &quot;JSON&quot; module is not suitable because it doesn't escape some meta characters such as &quot;&lt;/script&gt;&quot;.</p>
<p>It is better to use utilities proven to be secure for JavaScript escaping to avoid XSS. JavaScript::Value::Escape helps you in this regard.</p>

<pre>    my $tx = Text::Xslate-&gt;new(
        module =&gt; ['JavaScript::Value::Escape' =&gt; [qw(js)]],
        );
    my %params = (
        user_input =&gt; '&lt;/script&gt;&lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;',
        );
    print $tx-&gt;render_string(&lt;&lt;'T', \%params);
    &lt;script&gt;
    document.write('&lt;: $user_input | html | js :&gt;');
    var user_input = '&lt;: $user_input | js :&gt;';
    &lt;/script&gt;
    T
</pre>
<p>You'd better to consult the security experts on more complex cases.</p> <h3>How to interpolate structured texts into HTML without XSS</h3>
<p>There's no silver bullet to parse structured texts in secure ways. You'd better to consult the security experts to do so.</p>
<p>Some CPAN module might help you. See String::Filter for example.</p> <h3>How to manage localization in templates</h3>
<p>You can register any functions including _(), so no specific techniques are required.</p>
<p>For example:</p>

<pre>    use I18N::Handle;
    # I18N::Handle installs the locale function &quot;_&quot; to the global namespace.
    # (remember the symbol *_ is global)
    I18N::Handle-&gt;new( ... )-&gt;speak('zh_tw');
    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            _ =&gt; \&amp;_,
        },
    );
</pre>
<p>Then in your templates:</p>

<pre>    &lt;: _('Hello %1', $john ) :&gt;
</pre>
<p>See also: I18N::Handle, App::I18N.</p> <h3>How to load templates before fork()ing?</h3>
<p>It is a good idea to load templates in preforking-model applications. Here is an example to load all the templates which is in a given path:</p>

<pre>    use File::Find;
    my $path = ...;
    my $tx = Text::Xslate-&gt;new(
        path      =&gt; [$path],
        cache_dir =&gt;  $path,
    );
    # pre-load files
    find sub {
        if(/\.tx$/) {
            my $file = $File::Find::name;
            $file =~ s/\Q$path\E .//xsm; # fix path names
            $tx-&gt;load_file($file);
        }
    }, $path;
    # fork and render ...
</pre> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Manual</p>
<p>Text::Xslate::Manual::FAQ</p>
