---
title: "CGI::FormBuilder::Messages(3)"
name: "cgi-formbuilder-messages"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-messages/"
description: "CGI::FormBuilder::Messages – Localized message support for FormBuilder"
---

<p>CGI::FormBuilder::Messages – Localized message support for FormBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder::Messages;
    my $mesg = CGI::FormBuilder::Messages-&gt;new(
                    $file || \%hash || ':locale'
               );
    print $mesg-&gt;js_invalid_text;</code></pre><h2>DESCRIPTION</h2>
<p>This module handles localization for <b>FormBuilder</b>. It is invoked by specifying the &quot;messages&quot; option to <b>FormBuilder</b>'s new() method. Currently included with <b>FormBuilder</b> are several different locales:</p>

<pre>    English (default)    en_US
    Danish               da_DK
    German/Deutsch       de_DE
    Spanish/Espanol      es_ES
    Japanese             ja_JP
    Norwegian/Norvegian  no_NO
    Turkish              tr_TR
    Russian              ru_RU
</pre>
<p>To enable automatic localization that will detect the client's locale and use one of these included locales, simply turn on &quot;auto&quot; messages:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(messages =&gt; 'auto');
</pre>
<p>Or, to use a specific locale, specify it as &quot;:locale&quot;</p>

<pre>    # Force Danish messages
    my $form = CGI::FormBuilder-&gt;new(messages =&gt; ':da_DK');
</pre>
<p>In addition to these included locales, you can completely customize your own messages. Each message that <b>FormBuilder</b> outputs is given a unique key. You can selectively override <b>FormBuilder</b> messages by specifying a different message string for a given message key.</p>
<p>To do so, first create a file and give it a unique name. In this example we will use a shortened locale as the suffix:</p>

<pre>    # messages.en
    # FormBuilder messages for &quot;en&quot; locale
    js_invalid_start      %s error(s) were found in your form:\n
    js_invalid_end        Fix these fields and try again!
    js_invalid_select     - You must choose an option for the &quot;%s&quot; field\n
</pre>
<p>Then, specify this file to new().</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(messages =&gt; 'messages.en');
</pre>
<p>Alternatively, you could specify this directly as a hashref:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
          messages =&gt; {
              js_invalid_start  =&gt; '%s error(s) were found in your form:\n',
              js_invalid_end    =&gt; 'Fix these fields and try again!',
              js_invalid_select =&gt; '- Choose an option from the &quot;%s&quot; list\n',
          }
       );
</pre>
<p>Although in practice this is rarely useful, unless you just want to tweak one or two things.</p>
<p>This system is easy, and there are many many messages that can be customized. Here is a list of messages, along with their default values:</p>

<pre>    form_invalid_input          Invalid entry
    form_invalid_checkbox       Check one or more options
    form_invalid_file           Invalid filename
    form_invalid_password       Invalid entry
    form_invalid_radio          Choose an option
    form_invalid_select         Select an option from this list
    form_invalid_textarea       Please fill this in
    form_invalid_default        Invalid entry
    form_invalid_text           %s error(s) were encountered with your submission.
                                Please correct the fields %shighlighted%s below.
    form_required_text          Fields that are %shighlighted%s are required.
    form_confirm_text           Success! Your submission has been received %s.
    form_select_default         -select-
    form_grow_default           Additional %s
    form_other_default          Other:
    form_reset_default          Reset
    form_submit_default         Submit
    js_noscript                 Please enable JavaScript or use a newer browser.
    js_invalid_start            %s error(s) were encountered with your submission:
    js_invalid_end              Please correct these fields and try again.
    js_invalid_checkbox         - Check one or more of the &quot;%s&quot; options
    js_invalid_default          - Invalid entry for the &quot;%s&quot; field
    js_invalid_file             - Invalid filename for the &quot;%s&quot; field
    js_invalid_input            - Invalid entry for the &quot;%s&quot; field
    js_invalid_multiple         - Select one or more options from the &quot;%s&quot; list
    js_invalid_password         - Invalid entry for the &quot;%s&quot; field
    js_invalid_radio            - Choose one of the &quot;%s&quot; options
    js_invalid_select           - Select an option from the &quot;%s&quot; list
    js_invalid_textarea         - Please fill in the &quot;%s&quot; field
    mail_confirm_subject        %s Submission Confirmation
    mail_confirm_text           Your submission has been received %s, and will be processed shortly.
    mail_results_subject        %s Submission Results
</pre>
<p>The &quot;js_&quot; tags are used in JavaScript alerts, whereas the &quot;form_&quot; tags are used in HTML and templates managed by FormBuilder.</p>
<p>In some of the messages, you will notice a %s &quot;printf&quot; format. This is because these messages will include certain details for you. For example, the &quot;js_invalid_start&quot; tag will print the number of errors if you include the %s format tag. Of course, this is optional, and you can leave it out.</p>
<p>The best way to get an idea of how these work is to experiment a little. It should become obvious really quickly.</p> <h2>TRANSLATORS</h2>
<p>Foreign language translations were contributed by the following people:</p>
<dl> 
<dt>Danish translation (da_DK)</dt> 
<dd>Jonas Smedegaard</dd> 
<dt>German translation (de_DE)</dt> 
<dd>Thilo Planz</dd> 
<dt>Spanish translation (es_ES)</dt> 
<dd>Florian Merges</dd> 
<dt>French translation (fr_FR)</dt> 
<dd>Laurent Dami</dd> 
<dt>Japanese translation (ja_JP)</dt> 
<dd>Toru Yamaguchi and Thilo Planz</dd> 
<dt>Norwegian translation (no_NO)</dt> 
<dd>Steinar Fremme</dd> 
<dt>Turkish translation (tr_TR)</dt> 
<dd>Recai Oktaş</dd>
</dl>
<p>Thanks!</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder</p> <h2>REVISION</h2>
<p>$Id: Messages.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
