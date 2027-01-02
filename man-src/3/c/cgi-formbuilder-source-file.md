---
title: "CGI::FormBuilder::Source::File(3)"
name: "cgi-formbuilder-source-file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-source-file/"
description: "CGI::FormBuilder::Source::File – Initialize FormBuilder from external file"
---

<p>CGI::FormBuilder::Source::File – Initialize FormBuilder from external file</p> <h2>SYNOPSIS</h2>
<pre><code>    # use the main module
    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(source =&gt; 'form.conf');
    my $lname = $form-&gt;field('lname');  # like normal</code></pre><h2>DESCRIPTION</h2>
<p>This parses a file that contains <b>FormBuilder</b> configuration options, and returns a hash suitable for creating a new $form object. Usually, you should not use this directly, but instead pass a $filename into &quot;CGI::FormBuilder&quot;, which calls this module.</p>
<p>The configuration format steals from Python (ack!) which is sensitive to indentation and newlines. This saves you work in the long run. Here's a complete form:</p>

<pre>    # form basics
    method: POST
    header: 1
    title:  Account Information
    # define fields
    fields:
        fname:
            label:   First Name
            size:    40
        minit:
            label:   Middle Initial
            size:    1
        lname:
            label:   Last Name
            size:    60
        email:
            size:    80
        phone:
            label:    Home Phone
            comment:  (optional)
            required: 0
        sex:
            label:   Gender
            options: M=Male, F=Female
            jsclick: javascript:alert('Change your mind??')
        # custom options and sorting sub
        state:
            options:  \&amp;getstates
            sortopts: \&amp;sortstates
        datafile:
            label:   Upload Survey Data
            type:    file
            growable:   1
    # validate our above fields
    validate:
        email:  EMAIL
        phone:  /^1?-?\d{3}-?\d{3}-?\d{4}$/
    required: ALL
    # create two submit buttons, and skip validation on &quot;Cancel&quot;
    submit:  Update, Cancel
    jsfunc:  &lt;&lt;EOJS
  // skip validation
  if (this._submit.value == 'Cancel') return true;
EOJS
    # CSS
    styleclass: acctInfoForm
    stylesheet: /style/acct.css
</pre>
<p>Any option that <b>FormBuilder</b> accepts is supported by this configuration file. Basically, any time that you would place a new bracket to create a nested data structure in <b>FormBuilder</b>, you put a newline and indent instead.</p>
<p><b>Multiple options MUST be separated by commas</b>. All whitespace is preserved intact, so don't be confused and do something like this:</p>

<pre>    fields:
        send_me_emails:
            options: Yes No
</pre>
<p>Which will result in a single &quot;Yes No&quot; option. You want:</p>

<pre>    fields:
        send_me_emails:
            options: Yes, No
</pre>
<p>Or even better:</p>

<pre>    fields:
        send_me_emails:
            options: 1=Yes, 0=No
</pre>
<p>Or perhaps best of all:</p>

<pre>    fields:
        send_me_emails:
            options: 1=Yes Please, 0=No Thanks
</pre>
<p>If you're confused, please join the mailing list:</p>

<pre>    fbusers-subscribe@formbuilder.org
</pre>
<p>We'll be able to help you out.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>This creates a new &quot;CGI::FormBuilder::Source::File&quot; object.</p>

<pre>    my $source = CGI::FormBuilder::Source::File-&gt;new;
</pre>
<p>Any arguments specified are taken as defaults, which the file then overrides. For example, to always turn off &quot;javascript&quot; (so you don't have to in all your config files), use:</p>

<pre>    my $source = CGI::FormBuilder::Source::File-&gt;new(
                      javascript =&gt; 0
                 );
</pre>
<p>Then, every file parsed by $source will have &quot;javascript =&gt; 0&quot; in it, unless that file has a &quot;javascript:&quot; setting itself.</p> <h3>parse($source)</h3>
<p>This parses the specified source, which is either a $file, &quot;\$string&quot;, or &quot;\@array&quot;, and returns a hash which can be passed directly into &quot;CGI::FormBuilder&quot;:</p>

<pre>    my %conf = $source-&gt;parse('myform.conf');
    my $form = CGI::FormBuilder-&gt;new(%conf);
</pre> <h3>write_module($modname)</h3>
<p>This will actually write a module in the current directory which you can then use in subsequent scripts to get the same form:</p>

<pre>    $source-&gt;parse('myform.conf');
    $source-&gt;write_module('MyForm');    # write MyForm.pm
    # then in your Perl code
    use MyForm;
    my $form = MyForm-&gt;new;
</pre>
<p>You can also override settings from &quot;MyForm&quot; the same as you would in <b>FormBuilder</b>:</p>

<pre>    my $form = MyForm-&gt;new(
                    header =&gt; 1,
                    submit =&gt; ['Save Changes', 'Abort']
               );
</pre>
<p>This will speed things up, since you don't have to re-parse the file every time. Nice idea Peter.</p> <h2>NOTES</h2>
<p>This module was completely inspired by Peter Eichman's &quot;Text::FormBuilder&quot;, though the syntax is different.</p>
<p>Remember that to get a new level in a hashref, you need to add a newline and indent. So to get something like this:</p>

<pre>    table =&gt; {cellpadding =&gt; 1, cellspacing =&gt; 4},
    td    =&gt; {align =&gt; 'center', bgcolor =&gt; 'gray'},
    font  =&gt; {face =&gt; 'arial,helvetica', size =&gt; '+1'},
</pre>
<p>You need to say:</p>

<pre>    table:
        cellpadding: 1
        cellspacing: 4
    td:
        align: center
        bgcolor: gray
    font:
        face: arial,helvetica
        size: +1
</pre>
<p>You get the idea...</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, Text::FormBuilder</p> <h2>REVISION</h2>
<p>$Id: File.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
