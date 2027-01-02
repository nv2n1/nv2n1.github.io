---
title: "CGI::FormBuilder::Template(3)"
name: "cgi-formbuilder-template"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template/"
description: "CGI::FormBuilder::Template – Template adapters for FormBuilder"
---

<p>CGI::FormBuilder::Template – Template adapters for FormBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    # Define a template engine
    package CGI::FormBuilder::Template::Whatever;
    use base 'Whatever::Template::Module';
    sub new {
        my $self  = shift;
        my $class = ref($self) || $self;
        my %opt   = @_;
        # override some options
        $opt{some_setting} = 0;
        $opt{another_var}  = 'Some Value';
        # instantiate the template engine
        $opt{engine} = Whatever::Template::Module-&gt;new(%opt);
        return bless \%opt, $class;
    }
    sub render {
        my $self = shift;
        my $form = shift;   # only arg is form object
        # grab any manually-set template params
        my %tmplvar = $form-&gt;tmpl_param;
        # example template manipulation
        my $html = $self-&gt;{engine}-&gt;do_template(%tmplvar);
        return $html;       # scalar HTML is returned
    }</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes the usage of <b>FormBuilder</b> templates, as well as how to write your own template adapter.</p>
<p>The template engines serve as adapters between CPAN template modules and <b>FormBuilder</b>. A template engine is invoked by using the &quot;template&quot; option to the top-level new() method:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    template =&gt; 'filename.tmpl'
               );
</pre>
<p>This example points to a filename that contains an &quot;HTML::Template&quot; compatible template to use to layout the HTML. You can also specify the &quot;template&quot; option as a reference to a hash, allowing you to further customize the template processing options, or use other template engines.</p>
<p>For example, you could turn on caching in &quot;HTML::Template&quot; with something like the following:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        filename =&gt; 'form.tmpl',
                        shared_cache =&gt; 1
                    }
               );
</pre>
<p>As mentioned, specifying a hashref allows you to use an alternate template processing system like the &quot;Template Toolkit&quot;. A minimal configuration would look like this:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'TT2',      # use Template Toolkit
                        template =&gt; 'form.tmpl',
                    },
               );
</pre>
<p>The &quot;type&quot; option specifies the name of the engine. Currently accepted types are:</p>

<pre>    Builtin -  Included, default rendering if no template specified
    Div     -  Render form using &lt;div&gt; (no tables)
    HTML    -  HTML::Template
    Text    -  Text::Template
    TT2     -  Template Toolkit
    Fast    -  CGI::FastTemplate
    CGI_SSI -  CGI::SSI
</pre>
<p>In addition to one of these types, you can also specify a complete package name, in which case that module will be autoloaded and its new() and render() routines used. For example:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'My::Template::Module',
                        template =&gt; 'form.tmpl',
                    },
               );
</pre>
<p>All other options besides &quot;type&quot; are passed to the constructor for that templating system verbatim, so you'll need to consult those docs to see what all the different options do. Skip down to &quot;SEE ALSO&quot;.</p> <h2>SUBCLASSING TEMPLATE ADAPTERS</h2>
<p>In addition to the above included template engines, it is also possible to write your own rendering module. If you come up with something cool, please let the mailing list know!</p>
<p>To do so, you need to write a module which has a sub called render(). This sub will be called by <b>FormBuilder</b> when &quot;$form-&gt;render&quot; is called. This sub can do basically whatever it wants, the only thing it has to do is return a scalar string which is the HTML to print out.</p>
<p>This is actually not hard. Here's a simple adapter which would manipulate an &quot;HTML::Template&quot; style template:</p>

<pre>    # This file is My/HTML/Template.pm
    package My::HTML::Template;
    use CGI::FormBuilder::Template::HTML;
    use base 'CGI::FormBuilder::Template::HTML';
    sub render {
        my $self = shift;    # class object
        my $form = shift;    # $form as only argument
        # the template object (engine) lives here
        my $tmpl = $self-&gt;engine;
        # setup vars for our fields (objects)
        for ($form-&gt;field) {
            $tmpl-&gt;param($_ =&gt; $_-&gt;value);
        }
        # render output
        my $html = $tmpl-&gt;output;
        # return scalar;
        return $html;
    }
    1;  # close module
</pre>
<p>Then in <b>FormBuilder</b>:</p>

<pre>    use CGI::FormBuilder;
    use My::HTML::Template;   # your module
    my $tmpl = My::HTML::Template-&gt;new;
    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; [qw(name email)],
                    header   =&gt; 1,
                    template =&gt; $tmpl   # pass template object
               );
    # set our company from an extra CGI param
    my $co = $form-&gt;cgi_param('company');
    $tmpl-&gt;engine-&gt;param(company =&gt; $co);
    # and render like normal
    print $form-&gt;render;
</pre>
<p>That's it! For more details, the best thing to do is look through the guts of one of the existing template engines and go from there.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template::HTML, CGI::FormBuilder::Template::Text, CGI::FormBuilder::Template::TT2, CGI::FormBuilder::Template::Fast, CGI::FormBuilder::Template::CGI_SSI</p> <h2>REVISION</h2>
<p>$Id: Template.pm 97 2007-02-06 17:10:39Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
