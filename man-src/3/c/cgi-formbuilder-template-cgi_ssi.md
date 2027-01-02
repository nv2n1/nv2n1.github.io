---
title: "CGI::FormBuilder::Template::CGI_SSI(3)"
name: "cgi-formbuilder-template-cgi_ssi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-template-cgi_ssi/"
description: "CGI::FormBuilder::Template::CGI_SSI – FormBuilder interface to CGI::SSI"
---

<p>CGI::FormBuilder::Template::CGI_SSI – FormBuilder interface to CGI::SSI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields,
                    template =&gt; {
                      type =&gt; 'CGI_SSI',
                      file =&gt; "template.html",
                    },
               );</code></pre><h2>DESCRIPTION</h2>
<p>This engine adapts <b>FormBuilder</b> to use &quot;CGI::SSI&quot;.</p>
<p>You can specify any options which &quot;CGI::SSI-&gt;new&quot; accepts by using a hashref:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    template =&gt; {
                        type =&gt; 'CGI::SSI',
                        file =&gt; 'form.shtml',
                        sizefmt =&gt; 'abbrev'
                    }
                );
</pre>
<p>In addition to CGI::SSI <b>new</b> arguments, you can also specify &quot;file&quot;, &quot;virtual&quot;, or &quot;string&quot; argument.</p>
<p>The following methods are provided (usually only used internally):</p> <h3>engine</h3>
<p>Returns a reference to the &quot;CGI::SSI&quot; object</p> <h3>prepare</h3>
<p>Returns a hash of all the fields ready to be rendered.</p> <h3>render</h3>
<p>Uses the prepared hash and expands the template, returning a string of HTML.</p> <h2>TEMPLATES</h2>
<p>In your template, each of the form fields will correspond directly to a &quot;&lt;!--#echo --&gt;&quot; of the same name prefixed with &quot;field-&quot; in the template. So, if you defined a field called &quot;email&quot;, then you would setup a variable called &quot;&lt;!--#echo var=&quot;field-email&quot; --&gt;&quot; in your template.</p>
<p>In addition, there are a couple special fields:</p>

<pre>    &lt;!--#echo var=&quot;js-head&quot; --&gt;     -  JavaScript to stick in &lt;head&gt;
    &lt;!--#echo var=&quot;form-title&quot; --&gt;  -  The &lt;title&gt; of the HTML form
    &lt;!--#echo var=&quot;form-start&quot; --&gt;  -  Opening &lt;form&gt; tag and internal fields
    &lt;!--#echo var=&quot;form-submit&quot; --&gt; -  The submit button(s)
    &lt;!--#echo var=&quot;form-reset&quot; --&gt;  -  The reset button
    &lt;!--#echo var=&quot;form-end&quot; --&gt;    -  Just the closing &lt;/form&gt; tag
</pre>
<p>Let's look at an example &quot;form.html&quot; template we could use:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;
    &lt;title&gt;User Information&lt;/title&gt;
    &lt;!--#echo var=&quot;js-head&quot; --&gt;&lt;!-- this holds the JavaScript code --&gt;
    &lt;/head&gt;
    &lt;!--#echo var=&quot;form-start&quot; --&gt;&lt;!-- this holds the initial form tag --&gt;
    &lt;h3&gt;User Information&lt;/h3&gt;
    Please fill out the following information:
    &lt;!-- each of these &lt;!--#echo --&gt;'s corresponds to a field --&gt;
    &lt;p&gt;Your full name: &lt;!--#echo var=&quot;field-name&quot; --&gt;
    &lt;p&gt;Your email address: &lt;!--#echo var=&quot;field-email&quot; --&gt;
    &lt;p&gt;Choose a password: &lt;!--#echo var=&quot;field-password&quot; --&gt;
    &lt;p&gt;Please confirm it: &lt;!--#echo var=&quot;field-confirm_password--&gt;
    &lt;p&gt;Your home zipcode: &lt;!--#echo var=&quot;field-zipcode --&gt;
    &lt;p&gt;
    &lt;!--#echo var=&quot;form-submit&quot; --&gt;&lt;!-- this holds the form submit button --&gt;
    &lt;/form&gt;&lt;!-- can also use &quot;tmpl_var form-end&quot;, same thing --&gt;
</pre>
<p>As you see, you get a &quot;&lt;!--#echo --&gt;&quot; for each for field you define.</p>
<p>However, you may want even more control. That is, maybe you want to specify every nitty-gritty detail of your input fields, and just want this module to take care of the statefulness of the values. This is no problem, since this module also provides several other &quot;&lt;tmpl_var&gt;&quot; tags as well:</p>

<pre>    &lt;!--#echo var=&quot;value-[field] --&gt;   - The value of a given field
    &lt;!--#echo var=&quot;label-[field] --&gt;   - The human-readable label
    &lt;!--#echo var=&quot;comment-[field] --&gt; - Any optional comment
    &lt;!--#echo var=&quot;error-[field] --&gt;   - Error text if validation fails
    &lt;!--#echo var=&quot;required-[field] --&gt; - See if the field is required
</pre>
<p>This means you could say something like this in your template:</p>

<pre>    &lt;!--#echo var=&quot;label-email&quot; --&gt;:
    &lt;input type=&quot;text&quot; name=&quot;email&quot; value=&quot;&lt;!--#echo var=&quot;value-email&quot; --&gt;&quot;&gt;
    &lt;font size=&quot;-1&quot;&gt;&lt;i&gt;&lt;!--#echo var=&quot;error-email&quot; --&gt;&lt;/i&gt;&lt;/font&gt;
</pre>
<p>And <b>FormBuilder</b> would take care of the value stickiness for you, while you have control over the specifics of the &quot;&lt;input&gt;&quot; tag. A sample expansion may create HTML like the following:</p>

<pre>    Email:
    &lt;input type=&quot;text&quot; name=&quot;email&quot; value=&quot;nate@wiger.org&quot;&gt;
    &lt;font size=&quot;-1&quot;&gt;&lt;i&gt;You must enter a valid value&lt;/i&gt;&lt;/font&gt;
</pre>
<p>Note, though, that this will only get the <i>first</i> value in the case of a multi-value parameter (for example, a multi-select list). Multiple values (loops) in &quot;CGI_SSI&quot; are not yet implemented.</p>
<p>For more information on templates, see HTML::Template.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Template, HTML::Template</p> <h2>REVISION</h2>
<p>$Id: HTML.pm 97 2007-02-06 17:10:39Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
