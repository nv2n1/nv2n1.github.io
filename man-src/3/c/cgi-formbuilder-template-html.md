---
title: "CGI::FormBuilder::Template::HTML(3)"
name: "cgi-formbuilder-template-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-html/"
description: "CGI::FormBuilder::Template::HTML – FormBuilder interface to HTML::Template"
---

<p>CGI::FormBuilder::Template::HTML – FormBuilder interface to HTML::Template</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields,
                    template =&gt; 'form.tmpl',
               );</code></pre><h2>DESCRIPTION</h2>
<p>This engine adapts <b>FormBuilder</b> to use &quot;HTML::Template&quot;. &quot;HTML::Template&quot; is the default template option and is activated one of two ways. Either:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; 'form.tmpl',
               );
</pre>
<p>Or, you can specify any options which &quot;HTML::Template-&gt;new&quot; accepts by using a hashref:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'HTML',
                        filename =&gt; 'form.tmpl',
                        shared_cache =&gt; 1,
                        loop_context_vars =&gt; 1
                    }
                );
</pre>
<p>The following methods are provided (usually only used internally):</p> <h3>engine</h3>
<p>Returns a reference to the &quot;HTML::Template&quot; object</p> <h3>prepare</h3>
<p>Returns a hash of all the fields ready to be rendered.</p> <h3>render</h3>
<p>Uses the prepared hash and expands the template, returning a string of HTML.</p> <h2>TEMPLATES</h2>
<p>In your template, each of the form fields will correspond directly to a &quot;&lt;tmpl_var&gt;&quot; of the same name prefixed with &quot;field-&quot; in the template. So, if you defined a field called &quot;email&quot;, then you would setup a variable called &quot;&lt;tmpl_var field-email&gt;&quot; in your template.</p>
<p>In addition, there are a couple special fields:</p>

<pre>    &lt;tmpl_var js-head&gt;     -  JavaScript to stick in &lt;head&gt;
    &lt;tmpl_var form-title&gt;  -  The &lt;title&gt; of the HTML form
    &lt;tmpl_var form-start&gt;  -  Opening &lt;form&gt; tag and internal fields
    &lt;tmpl_var form-submit&gt; -  The submit button(s)
    &lt;tmpl_var form-reset&gt;  -  The reset button
    &lt;tmpl_var form-end&gt;    -  Just the closing &lt;/form&gt; tag
</pre>
<p>Let's look at an example &quot;form.tmpl&quot; template we could use:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;
    &lt;title&gt;User Information&lt;/title&gt;
    &lt;tmpl_var js-head&gt;&lt;!-- this holds the JavaScript code --&gt;
    &lt;/head&gt;
    &lt;tmpl_var form-start&gt;&lt;!-- this holds the initial form tag --&gt;
    &lt;h3&gt;User Information&lt;/h3&gt;
    Please fill out the following information:
    &lt;!-- each of these tmpl_var's corresponds to a field --&gt;
    &lt;p&gt;Your full name: &lt;tmpl_var field-name&gt;
    &lt;p&gt;Your email address: &lt;tmpl_var field-email&gt;
    &lt;p&gt;Choose a password: &lt;tmpl_var field-password&gt;
    &lt;p&gt;Please confirm it: &lt;tmpl_var field-confirm_password&gt;
    &lt;p&gt;Your home zipcode: &lt;tmpl_var field-zipcode&gt;
    &lt;p&gt;
    &lt;tmpl_var form-submit&gt;&lt;!-- this holds the form submit button --&gt;
    &lt;/form&gt;&lt;!-- can also use &quot;tmpl_var form-end&quot;, same thing --&gt;
</pre>
<p>As you see, you get a &quot;&lt;tmpl_var&gt;&quot; for each for field you define.</p>
<p>However, you may want even more control. That is, maybe you want to specify every nitty-gritty detail of your input fields, and just want this module to take care of the statefulness of the values. This is no problem, since this module also provides several other &quot;&lt;tmpl_var&gt;&quot; tags as well:</p>

<pre>    &lt;tmpl_var value-[field]&gt;   - The value of a given field
    &lt;tmpl_var label-[field]&gt;   - The human-readable label
    &lt;tmpl_var comment-[field]&gt; - Any optional comment
    &lt;tmpl_var error-[field]&gt;   - Error text if validation fails
    &lt;tmpl_var required-[field]&gt; - See if the field is required
</pre>
<p>This means you could say something like this in your template:</p>

<pre>    &lt;tmpl_var label-email&gt;:
    &lt;input type=&quot;text&quot; name=&quot;email&quot; value=&quot;&lt;tmpl_var value-email&gt;&quot;&gt;
    &lt;font size=&quot;-1&quot;&gt;&lt;i&gt;&lt;tmpl_var error-email&gt;&lt;/i&gt;&lt;/font&gt;
</pre>
<p>And <b>FormBuilder</b> would take care of the value stickiness for you, while you have control over the specifics of the &quot;&lt;input&gt;&quot; tag. A sample expansion may create HTML like the following:</p>

<pre>    Email:
    &lt;input type=&quot;text&quot; name=&quot;email&quot; value=&quot;nate@wiger.org&quot;&gt;
    &lt;font size=&quot;-1&quot;&gt;&lt;i&gt;You must enter a valid value&lt;/i&gt;&lt;/font&gt;
</pre>
<p>Note, though, that this will only get the <i>first</i> value in the case of a multi-value parameter (for example, a multi-select list). To remedy this, if there are multiple values you will also get a &quot;&lt;tmpl_var&gt;&quot; prefixed with &quot;loop-&quot;. So, if you had:</p>

<pre>    myapp.cgi?color=gray&amp;color=red&amp;color=blue
</pre>
<p>This would give the &quot;color&quot; field three values. To create a select list, you would do this in your template:</p>

<pre>    &lt;select name=&quot;color&quot; multiple&gt;
    &lt;tmpl_loop loop-color&gt;
        &lt;option value=&quot;&lt;tmpl_var value&gt;&quot;&gt;&lt;tmpl_var label&gt;&lt;/option&gt;
    &lt;/tmpl_loop&gt;
    &lt;/select&gt;
</pre>
<p>With &quot;&lt;tmpl_loop&gt;&quot; tags, each iteration gives you several variables:</p>

<pre>    Inside &lt;tmpl_loop&gt;, this...  Gives you this
    ---------------------------  -------------------------------
    &lt;tmpl_var value&gt;             value of that option
    &lt;tmpl_var label&gt;             label for that option
    &lt;tmpl_var checked&gt;           if selected, the word &quot;checked&quot;
    &lt;tmpl_var selected&gt;          if selected, the word &quot;selected&quot;
</pre>
<p>Please note that &quot;&lt;tmpl_var value&gt;&quot; gives you one of the <i>options</i>, not the values. Why? Well, if you think about it you'll realize that select lists and radio groups are fundamentally different from input boxes in a number of ways. Whereas in input tags you can just have an empty value, with lists you need to iterate through each option and then decide if it's selected or not.</p>
<p>When you need precise control in a template this is all exposed to you; normally <b>FormBuilder</b> does all this magic for you. If you don't need exact control over your lists, simply use the &quot;&lt;tmpl_var field-[name]&gt;&quot; tag and this will all be done automatically, which I strongly recommend.</p>
<p>But, let's assume you need exact control over your lists. Here's an example select list template:</p>

<pre>    &lt;select name=&quot;color&quot; multiple&gt;
    &lt;tmpl_loop loop-color&gt;
    &lt;option value=&quot;&lt;tmpl_var value&gt;&quot; &lt;tmpl_var selected&gt;&gt;&lt;tmpl_var label&gt;
    &lt;/tmpl_loop&gt;
    &lt;/select&gt;
</pre>
<p>Then, your Perl code would fiddle the field as follows:</p>

<pre>    $form-&gt;field( 
              name =&gt; 'color', nameopts =&gt; 1,
              options =&gt; [qw(red green blue yellow black white gray)]
           );
</pre>
<p>Assuming query string as shown above, the template would then be expanded to something like this:</p>

<pre>    &lt;select name=&quot;color&quot; multiple&gt;
    &lt;option value=&quot;red&quot; selected&gt;Red
    &lt;option value=&quot;green&quot; &gt;Green
    &lt;option value=&quot;blue&quot; selected&gt;Blue
    &lt;option value=&quot;yellow&quot; &gt;Yellow
    &lt;option value=&quot;black&quot; &gt;Black
    &lt;option value=&quot;white&quot; &gt;White
    &lt;option value=&quot;gray&quot; selected&gt;Gray
    &lt;/select&gt;
</pre>
<p>Notice that the &quot;&lt;tmpl_var selected&gt;&quot; tag is expanded to the word &quot;selected&quot; when a given option is present as a value as well (i.e., via the CGI query). The &quot;&lt;tmpl_var value&gt;&quot; tag expands to each option in turn, and &quot;&lt;tmpl_var label&gt;&quot; is expanded to the label for that value. In this case, since &quot;nameopts&quot; was specified to field(), the labels are automatically generated from the options.</p>
<p>Let's look at one last example. Here we want a radio group that allows a person to remove themself from a mailing list. Here's our template:</p>

<pre>    Do you want to be on our mailing list?
    &lt;p&gt;&lt;table&gt;
    &lt;tmpl_loop loop-mailopt&gt;
    &lt;td bgcolor=&quot;silver&quot;&gt;
      &lt;input type=&quot;radio&quot; name=&quot;mailopt&quot; value=&quot;&lt;tmpl_var value&gt;&quot;&gt;
    &lt;/td&gt;
    &lt;td bgcolor=&quot;white&quot;&gt;&lt;tmpl_var label&gt;&lt;/td&gt;
    &lt;/tmpl_loop&gt;
    &lt;/table&gt;
</pre>
<p>Then, we would twiddle our &quot;mailopt&quot; field via field():</p>

<pre>    $form-&gt;field(
              name =&gt; 'mailopt',
              options =&gt; [
                 [ 1 =&gt; 'Yes, please keep me on it!' ],
                 [ 0 =&gt; 'No, remove me immediately.' ]
              ]
           );
</pre>
<p>When the template is rendered, the result would be something like this:</p>

<pre>    Do you want to be on our mailing list?
    &lt;p&gt;&lt;table&gt;
    &lt;td bgcolor=&quot;silver&quot;&gt;
      &lt;input type=&quot;radio&quot; name=&quot;mailopt&quot; value=&quot;1&quot;&gt;
    &lt;/td&gt;
    &lt;td bgcolor=&quot;white&quot;&gt;Yes, please keep me on it!&lt;/td&gt;
    &lt;td bgcolor=&quot;silver&quot;&gt;
      &lt;input type=&quot;radio&quot; name=&quot;mailopt&quot; value=&quot;0&quot;&gt;
    &lt;/td&gt;
    &lt;td bgcolor=&quot;white&quot;&gt;No, remove me immediately&lt;/td&gt;
    &lt;/table&gt;
</pre>
<p>When the form was then submitted, you would access the values just like any other field:</p>

<pre>    if ($form-&gt;field('mailopt')) {
        # is 1, so add them
    } else {
        # is 0, remove them
    }
</pre>
<p>Finally, you can also loop through each of the fields using the top-level &quot;fields&quot; loop in your template. This allows you to reuse the same template even if your parameters change. The following template code would loop through each field, creating a table row for each:</p>

<pre>    &lt;table&gt;
    &lt;tmpl_loop fields&gt;
    &lt;tr&gt;
    &lt;td class=&quot;small&quot;&gt;&lt;tmpl_if required&gt;&lt;b&gt;&lt;tmpl_var label&gt;&lt;/b&gt;&lt;tmpl_else&gt;&lt;tmpl_var label&gt;&lt;/tmpl_if&gt;&lt;/td&gt;
    &lt;td&gt;&lt;tmpl_var field&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;/tmpl_loop&gt;
    &lt;/table&gt;
</pre>
<p>Each loop will have a &quot;label&quot;, &quot;field&quot;, &quot;value&quot;, etc, just like above.</p>
<p>For more information on templates, see HTML::Template.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template, HTML::Template</p> <h2>REVISION</h2>
<p>$Id: HTML.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
