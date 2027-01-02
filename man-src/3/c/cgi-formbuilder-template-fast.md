---
title: "CGI::FormBuilder::Template::Fast(3)"
name: "cgi-formbuilder-template-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-fast/"
description: "CGI::FormBuilder::Template::Fast – FormBuilder interface to CGI::FastTemplate"
---

<p>CGI::FormBuilder::Template::Fast – FormBuilder interface to CGI::FastTemplate</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new(
        fields   =&gt; \@whatever,
        template =&gt; {
            type =&gt; 'Fast',
            root =&gt; '/path/to/templates',
            # use external files
            define =&gt; {
                form           =&gt; 'form.txt',
                field          =&gt; 'field.txt',
                invalid_field  =&gt; 'invalid_field.txt',
            },
            # or define inline
            define_nofile =&gt; {
                form =&gt; '&lt;html&gt;&lt;head&gt;&lt;/head&gt;&lt;body&gt;$START_FORM
                         &lt;table&gt;$FIELDS&lt;/table&gt;$SUBMIT $END_FORM&lt;/body&gt;&lt;/html&gt;',
                # etc.
            },
        },
   );</code></pre><h2>DESCRIPTION</h2>
<p>This engine adapts <b>FormBuilder</b> to use &quot;CGI::FastTemplate&quot;. Please read these docs carefully, as the usage differs from other template adapters in several important ways.</p>
<p>You will need to define three templates: &quot;form&quot;, &quot;field&quot;, and &quot;invalid_field&quot;. You can use &quot;define&quot; to point to external files (which is the recommended &quot;CGI::FastTemplate&quot; style), or &quot;define_nofile&quot;/ &quot;define_raw&quot; to define them inline. The templates in &quot;define_nofile&quot; take precedence over &quot;define_raw&quot;, and both of these take precedence over &quot;define&quot;.</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        # ...
        template =&gt; {
            type =&gt; 'FastTemplate',
            root =&gt; '/path/to/templates',
            define =&gt; {
                form           =&gt; 'form.txt',
                field          =&gt; 'field.txt',
                invalid_field  =&gt; 'invalid_field.txt',
            },
            # or, you can define templates directly
            define_nofile =&gt; {
                form =&gt; '&lt;html&gt;&lt;head&gt;&lt;/head&gt;&lt;body&gt;$START_FORM&lt;table&gt;'
                        '$FIELDS&lt;/table&gt;$SUBMIT $END_FORM&lt;/body&gt;&lt;/html&gt;',
                # etc.
            },
        },
        # ...
    );
</pre>
<p>If you use &quot;define&quot; with external templates, you will probably also want to define your template root directory with the &quot;root&quot; parameter.</p>
<p>Within each of the field templates, the following variables are available:</p>

<pre>    $NAME         # $field-&gt;name
    $FIELD        # $field-&gt;tag   (HTML input tag)
    $VALUE        # $field-&gt;value (first value only!)
    $LABEL        # $field-&gt;label
    $COMMENT      # $field-&gt;comment
    $ERROR        # $field-&gt;error
    $REQUIRED     # $field-&gt;required ? 'required' : 'optional'
</pre>
<p>All the fields are processed in sequence; valid fields use the &quot;field&quot; template, and invalid fields the &quot;invalid_field&quot; template. The result from each of these is appended into the $FIELDS variable, which you should use in your &quot;form&quot; template. In the &quot;form&quot; template, you also have access to these variables:</p>

<pre>    $TITLE        # title of the form
    $START_FORM   # opening form tag
    $SUBMIT       # the submit button
    $RESET        # the reset button
    $END_FORM     # closing form tag
    $JS_HEAD      # validation JavaScript
</pre>
<p>Note that since &quot;CGI::FastTemplate&quot; doesn't use anything other than simple scalar variables, there are no variables corresponding to the lists that other engines have (e.g. &quot;fields&quot; or &quot;options&quot; lists in &quot;TT2&quot; or &quot;Text::Template&quot;).</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template, CGI::FastTemplate</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2005-2006 Peter Eichman &lt;peichman@cpan.org&gt;. All Rights Reserved.</p>
<p>Maintained as part of &quot;CGI::FormBuilder&quot; by Nate Wiger &lt;nate@wiger.org&gt;.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
