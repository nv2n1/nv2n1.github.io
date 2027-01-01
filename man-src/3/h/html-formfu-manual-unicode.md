---
title: "HTML::FormFu::Manual::Unicode(3)"
name: "html-formfu-manual-unicode"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-manual-unicode/"
description: "Unicode.pod – Working with unicode"
---

<p>Unicode.pod – Working with unicode</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Working with unicode.</p>
<p>For a practical example, see the Catalyst application in the &quot;examples/unicode&quot; directory in this distribution.</p> <h2>ASSUMPTIONS</h2>
<p>In this tutorial, we're assuming that all encodings are UTF-8. It's relatively simple to combine different encodings from different sources, but that's beyond the scope of this tutorial.</p>
<p>For simplicity, we're also going to assume that you're using Catalyst for your web-framework, DBIx::Class for your database ORM, TT for your templating system, and YAML format &quot;HTML::FormFu&quot; configuration files, with YAML::XS installed. However, the principles we'll cover should translate to whatever technologies you chose to work with.</p> <h2>BASICS</h2>
<p>To make it short and sweet: you must decode all data going into your program, and encode all data coming from your program.</p>
<p>Skip to &quot;CHANGES REQUIRED&quot; if you want to see what you need to do without any other explanation.</p> <h2>INPUT</h2> <h3>Input parameters from the browser</h3>
<p>If you're using &quot;Catalyst&quot;, Catalyst::Plugin::Unicode will decode all input parameters sent from the browser to your application - see &quot;Catalyst Configuration&quot;.</p>
<p>If you're using some other framework or, in any case, you need to decode the input parameters yourself, please take a look at HTML::FormFu::Filter::Encode.</p> <h3>Data from the database</h3>
<p>If you're using DBIx::Class, DBIx::Class::UTF8Columns is likely the best options, as it will decode all input retrieved from the database - see &quot;DBIx::Class Configuration&quot;.</p>
<p>In other cases (i.e. plain DBI), you still need to decode the string data coming from the database. This varies depending on the database server. For MySQL, for instance, you can use the &quot;mysql_enable_utf8&quot; attribute: see DBD::mysql documentation for details.</p> <h3>Your template files</h3>
<p>Set TT to decode all template files - see &quot;TT Configuration&quot;.</p> <h3>HTML::FormFu's own template files</h3>
<p>Set &quot;HTML::FormFu&quot; to decode all template files - see &quot;HTML::FormFu Template Configuration&quot;.</p> <h3>HTML::FormFu form configuration files</h3>
<p>If you're using &quot;YAML&quot; config files, your files will automatically be decoded by &quot;load_config_file|HTML::FormFu/load_config_file&quot; and &quot;load_config_filestem|HTML::FormFu/load_config_filestem&quot;.</p>
<p>If you have Config::General config files, your files will automatically be decoded by &quot;load_config_file|HTML::FormFu/load_config_file&quot; and &quot;load_config_filestem|HTML::FormFu/load_config_filestem&quot;, which automatically sets Config::General's &quot;-UTF8&quot; setting.</p> <h3>Your perl source code</h3>
<p>Any perl source files which contain Unicode characters must use the utf8 module.</p> <h2>OUTPUT</h2> <h3>Data saved to the database</h3>
<p>With &quot;DBIx::Class&quot;, DBIx::Class::UTF8Columns will encode all data sent to the database - see &quot;DBIx::Class Configuration&quot;.</p> <h3>HTML sent to the browser</h3>
<p>With &quot;Catalyst&quot;, Catalyst::Plugin::Unicode will encode all output sent from your application to the browser - see &quot;Catalyst Configuration&quot;.</p>
<p>In other circumstances you need to be sure to output your Unicode (decoded) strings in UTF-8. To do this you can encode your output before it's sent to the browser with something like:</p>

<pre>    use utf8;
    if ( $output &amp;&amp; utf8::is_utf8($output) ){
        utf8::encode( $output ); # Encodes in-place
    }
</pre>
<p>Another option is to set the &quot;binmode&quot; for &quot;STDOUT&quot;:</p>

<pre>    bindmode STDOUT, ':utf8';
</pre>
<p>However, be sure to do this <b>only</b> when sending UTF-8 data: if you're serving images, PFD files, etc, &quot;binmode&quot; should remain set to &quot;:raw&quot;.</p> <h2>CHANGES REQUIRED</h2> <h3>Catalyst Configuration</h3>
<p>Add Catalyst::Plugin::Unicode to the list of Catalyst plugins:</p>

<pre>    use Catalyst qw( ConfigLoader Static::Simple Unicode );
</pre> <h3>DBIx::Class Configuration</h3>
<p>Add DBIx::Class::UTF8Columns to the list of components loaded, for each table that has columns storing unicode:</p>

<pre>    __PACKAGE__-&gt;load_components( qw( UTF8Columns HTML::FormFu PK::Auto Core ) );
</pre>
<p>Pass each column name that will store unicode to utf8_columns():</p>

<pre>    __PACKAGE__-&gt;utf8_columns( qw( lastname firstname ) );
</pre> <h3>TT Configuration</h3>
<p>Tell TT to decode all template files, by adding the following to your application config in MyApp.pm</p>

<pre>    package MyApp;
        use parent 'Catalyst';
    use Catalyst qw( ConfigLoader );
    MyApp-&gt;config({
        'View::TT' =&gt; {
            ENCODING =&gt; 'UTF-8',
        },
    });
    1;
</pre> <h3>HTML::FormFu Template Configuration</h3>
<p>Make &quot;HTML::FormFu&quot; tell TT to decode all template files, by adding the following to your &quot;myapp.yml&quot; Catalyst configuration file:</p>

<pre>    package MyApp;
        use parent 'Catalyst';
    use Catalyst qw( ConfigLoader );
    MyApp-&gt;config({
        'Controller::HTML::FormFu' =&gt; {
            constructor =&gt; {
                tt_args =&gt; {
                    ENCODING =&gt; 'UTF-8',
                },
            },
        },
    });
    1;
</pre>
<p>These above 2 examples should be combined, like so:</p>

<pre>    package MyApp;
        use parent 'Catalyst';
    use Catalyst qw( ConfigLoader );
    MyApp-&gt;config({
        'Controller::HTML::FormFu' =&gt; {
            constructor =&gt; {
                tt_args =&gt; {
                    ENCODING =&gt; 'UTF-8',
                },
            },
        },
        'View::TT' =&gt; {
            ENCODING =&gt; 'UTF-8',
        },
    });
    1;
</pre> <h2>AUTHORS</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot; Michele Beltrame &quot;arthas@cpan.org&quot; (contributions)</p> <h2>COPYRIGHT</h2>
<p>This document is free, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
