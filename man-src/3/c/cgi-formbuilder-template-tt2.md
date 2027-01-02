---
title: "CGI::FormBuilder::Template::TT2(3)"
name: "cgi-formbuilder-template-tt2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-tt2/"
description: "CGI::FormBuilder::Template::TT2 – FormBuilder interface to Template Toolkit"
---

<p>CGI::FormBuilder::Template::TT2 – FormBuilder interface to Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'TT2',
                        template =&gt; 'form.tmpl',
                        variable =&gt; 'form',
                    }
               );</code></pre><h2>DESCRIPTION</h2>
<p>This engine adapts <b>FormBuilder</b> to use &quot;Template Toolkit&quot;. To do so, specify the &quot;template&quot; option as a hashref which includes the &quot;type&quot; option set to &quot;TT2&quot; and the &quot;template&quot; option set to the name of the template you want processed. You can also add &quot;variable&quot; as an option (among others) to denote the variable name that you want the form data to be referenced by:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'TT2',
                        template =&gt; 'userinfo.tmpl',
                        variable =&gt; 'form',
                    }
               );
</pre>
<p>The following methods are provided (usually only used internally):</p> <h3>engine</h3>
<p>Returns a reference to the &quot;Template&quot; object</p> <h3>prepare</h3>
<p>Returns a hash of all the fields ready to be rendered.</p> <h3>render</h3>
<p>Uses the prepared hash and expands the template, returning a string of HTML.</p> <h2>TEMPLATES</h2>
<p>The template might look something like this:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;[% form.title %]&lt;/title&gt;
      [% form.jshead %]
    &lt;/head&gt;
    &lt;body&gt;
      [% form.start %]
      &lt;table&gt;
        [% FOREACH field = form.fields %]
        &lt;tr valign=&quot;top&quot;&gt;
          &lt;td&gt;
            [% field.required
                  ? &quot;&lt;b&gt;$field.label&lt;/b&gt;&quot;
                  : field.label
            %]
          &lt;/td&gt;
          &lt;td&gt;
            [% IF field.invalid %]
            Missing or invalid entry, please try again.
        &lt;br/&gt;
        [% END %]
        [% field.field %]
      &lt;/td&gt;
    &lt;/tr&gt;
        [% END %]
        &lt;tr&gt;
          &lt;td colspan=&quot;2&quot; align=&quot;center&quot;&gt;
            [% form.submit %] [% form.reset %]
          &lt;/td&gt;
        &lt;/tr&gt;
      &lt;/table&gt;
      [% form.end %]
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>By default, the Template Toolkit makes all the form and field information accessible through simple variables.</p>

<pre>    [% jshead %]  -  JavaScript to stick in &lt;head&gt;
    [% title  %]  -  The &lt;title&gt; of the HTML form
    [% start  %]  -  Opening &lt;form&gt; tag and internal fields
    [% submit %]  -  The submit button(s)
    [% reset  %]  -  The reset button
    [% end    %]  -  Closing &lt;/form&gt; tag
    [% fields %]  -  List of fields
    [% field  %]  -  Hash of fields (for lookup by name)
</pre>
<p>You can specify the &quot;variable&quot; option to have all these variables accessible under a certain namespace. For example:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; \@fields,
        template =&gt; {
             type =&gt; 'TT2',
             template =&gt; 'form.tmpl',
             variable =&gt; 'form'
        },
    );
</pre>
<p>With &quot;variable&quot; set to &quot;form&quot; the variables are accessible as:</p>

<pre>    [% form.jshead %]
    [% form.start  %]
    etc.
</pre>
<p>You can access individual fields via the &quot;field&quot; variable.</p>

<pre>    For a field named...  The field data is in...
    --------------------  -----------------------
    job                   [% form.field.job   %]
    size                  [% form.field.size  %]
    email                 [% form.field.email %]
</pre>
<p>Each field contains various elements. For example:</p>

<pre>    [% myfield = form.field.email %]
    [% myfield.label    %]  # text label
    [% myfield.field    %]  # field input tag
    [% myfield.value    %]  # first value
    [% myfield.values   %]  # list of all values
    [% myfield.option   %]  # first value
    [% myfield.options  %]  # list of all values
    [% myfield.required %]  # required flag
    [% myfield.invalid  %]  # invalid flag
</pre>
<p>The &quot;fields&quot; variable contains a list of all the fields in the form. To iterate through all the fields in order, you could do something like this:</p>

<pre>    [% FOREACH field = form.fields %]
    &lt;tr&gt;
     &lt;td&gt;[% field.label %]&lt;/td&gt; &lt;td&gt;[% field.field %]&lt;/td&gt;
    &lt;/tr&gt;
    [% END %]
</pre>
<p>If you want to customise any of the Template Toolkit options, you can set the &quot;engine&quot; option to contain a reference to an existing &quot;Template&quot; object or hash reference of options which are passed to the &quot;Template&quot; constructor. You can also set the &quot;data&quot; item to define any additional variables you want accessible when the template is processed.</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; \@fields,
        template =&gt; {
             type =&gt; 'TT2',
             template =&gt; 'form.tmpl',
             variable =&gt; 'form',
             engine   =&gt; {
                  INCLUDE_PATH =&gt; '/usr/local/tt2/templates',
             },
             data =&gt; {
                  version =&gt; 1.23,
                  author  =&gt; 'Fred Smith',
             },
        },
    );
</pre>
<p>For further details on using the Template Toolkit, see &quot;Template&quot; or &lt;http://www.template-toolkit.org&gt;</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template, Template</p> <h2>REVISION</h2>
<p>$Id: TT2.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>Template Tookit support is largely due to a huge patch from Andy Wardley.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
