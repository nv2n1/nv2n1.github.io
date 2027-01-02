---
title: "Object::Declare(3)"
name: "object-declare"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-declare/"
description: "Object::Declare – Declarative object constructor"
---

<p>Object::Declare – Declarative object constructor</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>    use Object::Declare ['MyApp::Column', 'MyApp::Param'];
    my %objects = declare {
    param foo =&gt;
       !is global,
        is immutable,
        valid_values are qw( more values );
    column bar =&gt;
        field1 is 'value',
        field2 is 'some_other_value',
        sub_params are param( is happy ), param ( is sad );
    };
    print $objects{foo}; # a MyApp::Param object
    print $objects{bar}; # a MyApp::Column object
    # Assuming that MyApp::Column::new simply blesses into a hash...
    print $objects{bar}{sub_params}[0]; # a MyApp::Param object
    print $objects{bar}{sub_params}[1]; # a MyApp::Param object</code></pre><h2>DESCRIPTION</h2>
<p>This module exports one function, &quot;declare&quot;, for building named objects with a declarative syntax, similar to how Jifty::DBI::Schema defines its columns.</p>
<p>In list context, &quot;declare&quot; returns a list of name/object pairs in the order of declaration (allowing duplicates), suitable for putting into a hash. In scalar context, &quot;declare&quot; returns a hash reference.</p>
<p>Using a flexible &quot;import&quot; interface, one can change exported helper functions names (<i>declarator</i>), words to link labels and values together (<i>copula</i>), and the table of named classes to declare (<i>mapping</i>):</p>

<pre>    use Object::Declare
        declarator  =&gt; ['declare'],     # list of declarators
        copula      =&gt; {                # list of words, or a map
            is  =&gt; '',                  #  from copula to label prefixes,
            are =&gt; '',                  #  or to callback that e.g. turns
            has =&gt; sub { has =&gt; @_ },   #  &quot;has X&quot; to &quot;has is X&quot; and
                                        #  &quot;X has 1&quot; to &quot;has is [X =&gt; 1]&quot;
        },
        aliases     =&gt; {                # list of label aliases:
            more =&gt; 'less',             #  turns &quot;is more&quot; into &quot;is less&quot;
                                        #  and &quot;more is 1&quot; into &quot;less is 1&quot;
        },
        mapping     =&gt; {
            column =&gt; 'MyApp::Column',  # class name to call -&gt;new to
            param  =&gt; sub {             # arbitrary coderef also works
                bless(\@_, 'MyApp::Param');
            },
        };
</pre>
<p>After the declarator block finishes execution, all helper functions are removed from the package. Same-named functions (such as &amp;is and &amp;are) that existed before the declarator's execution are restored correctly.</p> <h2>NOTES</h2>
<p>If you export the declarator to another package via @EXPORT, be sure to export all mapping keys as well. For example, this will work for the example above:</p>

<pre>    our @EXPORT = qw( declare column param );
</pre>
<p>But this will not:</p>

<pre>    our @EXPORT = qw( declare );
</pre>
<p>The copula are not turned into functions, so there is no need to export them.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006, 2007 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Object-Declare&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Object-Declare&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Object-Declare&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/O/Object-Declare&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Object-Declare&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Object::Declare&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-object-declare at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Object-Declare&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-Object-Declare&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-Object-Declare.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-Object-Declare/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2006 by Audrey Tang.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
