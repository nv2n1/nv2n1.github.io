---
title: "CGI::FormBuilder::Template::Text(3)"
name: "cgi-formbuilder-template-text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-text/"
description: "CGI::FormBuilder::Template::Text – FormBuilder interface to Text::Template"
---

<p>CGI::FormBuilder::Template::Text – FormBuilder interface to Text::Template</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'Text',
                        template =&gt; 'form.tmpl',
                        variable =&gt; 'form',
                    }
               );</code></pre><h2>DESCRIPTION</h2>
<p>This engine adapts <b>FormBuilder</b> to use &quot;Text::Template&quot;. Usage is very similar to Template Toolkit:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'Text',           # use Text::Template
                        template =&gt; 'form.tmpl',
                    }
               );
</pre>
<p>The default options passed into &quot;Text::Template-&gt;new()&quot; with this calling form are:</p>

<pre>    TYPE   =&gt; 'FILE'
    SOURCE =&gt; 'form.tmpl'
    DELIMITERS =&gt; ['&lt;%','%&gt;']
</pre>
<p>As these params are passed for you, your template will look very similar to ones used by Template Toolkit and &quot;HTML::Mason&quot; (the Text::Template default delimiters are &quot;{&quot; and &quot;}&quot;, but using alternative delimiters speeds it up by about 25%, and the &quot;&lt;%&quot; and &quot;%&gt;&quot; delimiters are good, familiar-looking alternatives).</p>
<p>The following methods are provided (usually only used internally):</p> <h3>engine</h3>
<p>Returns a reference to the &quot;Text::Template&quot; object</p> <h3>prepare</h3>
<p>Returns a hash of all the fields ready to be rendered.</p> <h3>render</h3>
<p>Uses the prepared hash and expands the template, returning a string of HTML.</p> <h2>TEMPLATES</h2>
<pre>    &lt;% $jshead %&gt;  -  JavaScript to stick in &lt;head&gt;
    &lt;% $title  %&gt;  -  The &lt;title&gt; of the HTML form
    &lt;% $start  %&gt;  -  Opening &lt;form&gt; tag and internal fields
    &lt;% $submit %&gt;  -  The submit button(s)
    &lt;% $reset  %&gt;  -  The reset button
    &lt;% $end    %&gt;  -  Closing &lt;/form&gt; tag
    &lt;% $fields %&gt;  -  List of fields
    &lt;% $field  %&gt;  -  Hash of fields (for lookup by name)
</pre>
<p>Note that you refer to variables with a preceding &quot;$&quot;, just like in Perl. Like Template Toolkit, you can specify a variable to place fields under:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; \@fields,
        template =&gt; {
             type =&gt; 'Text',
             template =&gt; 'form.tmpl',
             variable =&gt; 'form'
        },
    );
</pre>
<p>Unlike Template Toolkit, though, these will not be placed in OO-style, dot-separated vars. Instead, a hash will be created which you then reference:</p>

<pre>    &lt;% $form{jshead} %&gt;
    &lt;% $form{start}  %&gt;
    etc.
</pre>
<p>And field data is in a hash-of-hashrefs format:</p>

<pre>    For a field named...  The field data is in...
    --------------------  -----------------------
    job                   &lt;% $form{field}{job}   %]
    size                  &lt;% $form{field}{size}  %]
    email                 &lt;% $form{field}{email} %]
</pre>
<p>Since &quot;Text::Template&quot; looks so much like Perl, you can access individual elements and create variables like so:</p>

<pre>    &lt;%
        my $myfield = $form{field}{email};
        $myfield-&gt;{label};      # text label
        $myfield-&gt;{field};      # field input tag
        $myfield-&gt;{value};      # first value
        $myfield-&gt;{values};     # list of all values
        $myfield-&gt;{options};    # list of all options
        $myfield-&gt;{required};   # required flag
        $myfield-&gt;{invalid};    # invalid flag
        $myfield-&gt;{error};      # error string if invalid
    %&gt;
    &lt;%
        for my $field (@{$form{fields}}) {
            $OUT .= &quot;&lt;tr&gt;\n&lt;td&gt;&quot; . $field-&gt;{label} . &quot;&lt;/td&gt; &lt;td&gt;&quot; 
                                 . $field-&gt;{field} . &quot;&lt;/td&gt;\n&lt;tr&gt;&quot;;
        }
    %&gt;
</pre>
<p>In addition, when using the engine option, you supply an existing Text::Template object or a hash of parameters to be passed to new(). For example, you can ask for different delimiters yourself:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; \@fields,
        template =&gt; {
             type =&gt; 'Text',
             template =&gt; 'form.tmpl',
             variable =&gt; 'form',
             engine   =&gt; {
                DELIMITERS =&gt; [ '[@--', '--@]' ],
             },
             data =&gt; {
                  version =&gt; 1.23,
                  author  =&gt; 'Fred Smith',
             },
        },
    );
</pre>
<p>If you pass a hash of parameters, you can override the &quot;TYPE&quot; and &quot;SOURCE&quot; parameters, as well as any other &quot;Text::Template&quot; options. For example, you can pass in a string template with &quot;TYPE =&gt; STRING&quot; instead of loading it from a file. You must specify <b>both</b> &quot;TYPE&quot; and &quot;SOURCE&quot; if doing so. The good news is this is trivial:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; \@fields,
        template =&gt; {
             type =&gt; 'Text',
             variable =&gt; 'form',
             engine   =&gt; {
                  TYPE =&gt; 'STRING',
                  SOURCE =&gt; $string,
                  DELIMITERS =&gt; [ '[@--', '--@]' ],
             },
             data =&gt; {
                  version =&gt; 1.23,
                  author  =&gt; 'Fred Smith',
             },
        },
    );
</pre>
<p>If you get the crazy idea to let users of your application pick the template file (strongly discouraged) and you're getting errors, look at the &quot;Text::Template&quot; documentation for the &quot;UNTAINT&quot; feature.</p>
<p>Also, note that &quot;Text::Template&quot;'s &quot;PREPEND =&gt; 'use strict;'&quot; option is not recommended due to the dynamic nature for &quot;FormBuilder&quot;. If you use it, then you'll have to declare each variable that &quot;FormBuilder&quot; puts into your template with &quot;use vars qw($jshead' ... etc);&quot;</p>
<p>If you're really stuck on this, though, a workaround is to say:</p>

<pre>    PREPEND =&gt; 'use strict; use vars qw(%form);'
</pre>
<p>and then set the option &quot;variable =&gt; 'form'&quot;. That way you can have strict Perl without too much hassle, except that your code might be exhausting to look at :-). Things like &quot;$form{field}{your_field_name}{field}&quot; end up being all over the place, instead of the nicer short forms.</p>
<p>Finally, when you use the &quot;data&quot; template option, the keys you specify will be available to the template as regular variables. In the above example, these would be &quot;&lt;% $version %&gt;&quot; and &quot;&lt;% $author %&gt;&quot;. And complex datatypes are easy:</p>

<pre>    data =&gt; {
            anArray =&gt; [ 1, 2, 3 ],
            aHash =&gt; { orange =&gt; 'tangy', chocolate =&gt; 'sweet' },
    }
</pre>
<p>This becomes the following in your template:</p>

<pre>    &lt;%
        @anArray;    # you can use $myArray[1] etc.
        %aHash;      # you can use $myHash{chocolate} etc.
    %&gt;
</pre>
<p>For more information, please consult the &quot;Text::Template&quot; documentation.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template, Text::Template</p> <h2>REVISION</h2>
<p>$Id: Text.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>Text::Template support is due to huge contributions by Jonathan Buhacoff. Thanks man.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
