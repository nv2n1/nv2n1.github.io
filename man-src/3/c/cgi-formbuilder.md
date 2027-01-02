---
title: "CGI::FormBuilder(3)"
name: "cgi-formbuilder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder/"
description: "CGI::FormBuilder – Easily generate and process stateful forms"
---

<p>CGI::FormBuilder – Easily generate and process stateful forms</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::FormBuilder;
    # Assume we did a DBI query to get existing values
    my $dbval = $sth-&gt;fetchrow_hashref;
    # First create our form
    my $form = CGI::FormBuilder-&gt;new(
                    name     =&gt; 'acctinfo',
                    method   =&gt; 'post',
                    stylesheet =&gt; '/path/to/style.css',
                    values   =&gt; $dbval,   # defaults
               );
    # Now create form fields, in order
    # FormBuilder will automatically determine the type for you
    $form-&gt;field(name =&gt; 'fname', label =&gt; 'First Name');
    $form-&gt;field(name =&gt; 'lname', label =&gt; 'Last Name');
    # Setup gender field to have options
    $form-&gt;field(name =&gt; 'gender',
                 options =&gt; [qw(Male Female)] );
    # Include validation for the email field
    $form-&gt;field(name =&gt; 'email',
                 size =&gt; 60,
                 validate =&gt; 'EMAIL',
                 required =&gt; 1);
    # And the (optional) phone field
    $form-&gt;field(name =&gt; 'phone',
                 size =&gt; 10,
                 validate =&gt; '/^1?-?\d{3}-?\d{3}-?\d{4}$/',
                 comment  =&gt; '&lt;i&gt;optional&lt;/i&gt;');
    # Check to see if we're submitted and valid
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # Get form fields as hashref
        my $field = $form-&gt;fields;
        # Do something to update your data (you would write this)
        do_data_update($field-&gt;{lname}, $field-&gt;{fname},
                       $field-&gt;{email}, $field-&gt;{phone},
                       $field-&gt;{gender});
        # Show confirmation screen
        print $form-&gt;confirm(header =&gt; 1);
    } else {
        # Print out the form
        print $form-&gt;render(header =&gt; 1);
    }</code></pre><h2>DESCRIPTION</h2>
<p>If this is your first time using <b>FormBuilder</b>, you should check out the website for tutorials and examples at &lt;http://formbuilder.org&gt;.</p>
<p>You should also consider joining the google group at &lt;http://groups.google.com/group/perl-formbuilder&gt;. There are some pretty smart people on the list that can help you out.</p> <h3>Overview</h3>
<p>I hate generating and processing forms. Hate it, hate it, hate it, hate it. My forms almost always end up looking the same, and almost always end up doing the same thing. Unfortunately, there haven't really been any tools out there that streamline the process. Many modules simply substitute Perl for HTML code:</p>

<pre>    # The manual way
    print qq(&lt;input name=&quot;email&quot; type=&quot;text&quot; size=&quot;20&quot;&gt;);
    # The module way
    print input(-name =&gt; 'email', -type =&gt; 'text', -size =&gt; '20');
</pre>
<p>The problem is, that doesn't really gain you anything - you still have just as much code. Modules like &quot;CGI.pm&quot; are great for decoding parameters, but not for generating and processing whole forms.</p>
<p>The goal of CGI::FormBuilder (<b>FormBuilder</b>) is to provide an easy way for you to generate and process entire CGI form-based applications. Its main features are:</p>
<dl> 
<dt>Field Abstraction</dt> 
<dd>Viewing fields as entities (instead of just params), where the HTML representation, CGI values, validation, and so on are properties of each field.</dd> 
<dt>DWIMmery</dt> 
<dd>Lots of built-in &quot;intelligence&quot; (such as automatic field typing), giving you about a 4:1 ratio of the code it generates versus what you have to write.</dd> 
<dt>Built-in Validation</dt> 
<dd>Full-blown regex validation for fields, even including JavaScript code generation.</dd> 
<dt>Template Support</dt> 
<dd>Pluggable support for external template engines, such as &quot;HTML::Template&quot;, &quot;Text::Template&quot;, &quot;Template Toolkit&quot;, and &quot;CGI::FastTemplate&quot;.</dd>
</dl>
<p>Plus, the native HTML generated is valid XHTML 1.0 Transitional.</p> <h3>Quick Reference</h3>
<p>For the incredibly impatient, here's the quickest reference you can get:</p>

<pre>    # Create form
    my $form = CGI::FormBuilder-&gt;new(
       # Important options
       fields     =&gt; \@array | \%hash,   # define form fields
       header     =&gt; 0 | 1,              # send Content-type?
       method     =&gt; 'post' | 'get',     # default is get
       name       =&gt; $string,            # namespace (recommended)
       reset      =&gt; 0 | 1 | $str,            # &quot;Reset&quot; button
       submit     =&gt; 0 | 1 | $str | \@array,  # &quot;Submit&quot; button(s)
       text       =&gt; $text,              # printed above form
       title      =&gt; $title,             # printed up top
       required   =&gt; \@array | 'ALL' | 'NONE',  # required fields?
       values     =&gt; \%hash | \@array,   # from DBI, session, etc
       validate   =&gt; \%hash,             # automatic field validation
       # Lesser-used options
       action     =&gt; $script,            # not needed (loops back)
       cookies    =&gt; 0 | 1,              # use cookies for sessionid?
       debug      =&gt; 0 | 1 | 2 | 3,      # gunk into error_log?
       fieldsubs  =&gt; 0 | 1,              # allow $form-&gt;$field()
       javascript =&gt; 0 | 1 | 'auto',     # generate JS validate() code?
       keepextras =&gt; 0 | 1 | \@array,    # keep non-field params?
       params     =&gt; $object,            # instead of CGI.pm
       sticky     =&gt; 0 | 1,              # keep CGI values &quot;sticky&quot;?
       messages   =&gt; $file | \%hash | $locale | 'auto',
       template   =&gt; $file | \%hash | $object,   # custom HTML
       # HTML formatting and JavaScript options
       body       =&gt; \%attr,             # {background =&gt; 'black'}
       disabled   =&gt; 0 | 1,              # display as grayed-out?
       fieldsets  =&gt; \@arrayref          # split form into &lt;fieldsets&gt;
       font       =&gt; $font | \%attr,     # 'arial,helvetica'
       jsfunc     =&gt; $jscode,            # JS code into validate()
       jshead     =&gt; $jscode,            # JS code into &lt;head&gt;
       linebreaks =&gt; 0 | 1,              # put breaks in form?
       selectnum  =&gt; $threshold,         # for auto-type generation
       smartness  =&gt; 0 | 1 | 2,          # tweak &quot;intelligence&quot;
       static     =&gt; 0 | 1 | 2,          # show non-editable form?
       styleclass =&gt; $string,            # style class to use (&quot;fb&quot;)
       stylesheet =&gt; 0 | 1 | $path,      # turn on style class=
       table      =&gt; 0 | 1 | \%attr,     # wrap form in &lt;table&gt;?
       td         =&gt; \%attr,             # &lt;td&gt; options
       tr         =&gt; \%attr,             # &lt;tr&gt; options
       # These are deprecated and you should use field() instead
       fieldtype  =&gt; 'type',
       fieldattr  =&gt; \%attr,
       labels     =&gt; \%hash,
       options    =&gt; \%hash,
       sortopts   =&gt; 'NAME' | 'NUM' | 1 | \&amp;sub,
       # External source file (see CGI::FormBuilder::Source::File)
       source     =&gt; $file,
    );
    # Tweak fields individually
    $form-&gt;field(
       # Important options
       name       =&gt; $name,          # name of field (required)
       label      =&gt; $string,        # shown in front of &lt;input&gt;
       type       =&gt; $type,          # normally auto-determined
       multiple   =&gt; 0 | 1,          # allow multiple values?
       options    =&gt; \@options | \%options,   # radio/select/checkbox
       value      =&gt; $value | \@values,       # default value
       # Lesser-used options
       fieldset   =&gt; $string,        # put field into &lt;fieldset&gt;
       force      =&gt; 0 | 1,          # override CGI value?
       growable   =&gt; 0 | 1 | $limit, # expand text/file inputs?
       jsclick    =&gt; $jscode,        # instead of onclick
       jsmessage  =&gt; $string,        # on JS validation failure
       message    =&gt; $string,        # other validation failure
       other      =&gt; 0 | 1,          # create &quot;Other:&quot; input?
       required   =&gt; 0 | 1,          # must fill field in?
       validate   =&gt; '/regex/',      # validate user input
       # HTML formatting options
       cleanopts  =&gt; 0 | 1,          # HTML-escape options?
       columns    =&gt; 0 | $width,     # wrap field options at $width
       comment    =&gt; $string,        # printed after field
       disabled   =&gt; 0 | 1,          # display as grayed-out?
       labels     =&gt; \%hash,         # deprecated (use &quot;options&quot;)
       linebreaks =&gt; 0 | 1,          # insert breaks in options?
       nameopts   =&gt; 0 | 1,          # auto-name options?
       sortopts   =&gt; 'NAME' | 'NUM' | 1 | \&amp;sub,   # sort options?
       # Change size, maxlength, or any other HTML attr
       $htmlattr  =&gt; $htmlval,
    );
    # Check for submission
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # Get single value
        my $value = $form-&gt;field('name');
        # Get list of fields
        my @field = $form-&gt;field;
        # Get hashref of key/value pairs
        my $field = $form-&gt;field;
        my $value = $field-&gt;{name};
    }
    # Print form
    print $form-&gt;render(any_opt_from_new =&gt; $some_value);
</pre>
<p>That's it. Keep reading.</p> <h3>Walkthrough</h3>
<p>Let's walk through a whole example to see how <b>FormBuilder</b> works. We'll start with this, which is actually a complete (albeit simple) form application:</p>

<pre>    use CGI::FormBuilder;
    my @fields = qw(name email password confirm_password zipcode);
    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    header =&gt; 1
               );
    print $form-&gt;render;
</pre>
<p>The above code will render an entire form, and take care of maintaining state across submissions. But it doesn't really <i>do</i> anything useful at this point.</p>
<p>So to start, let's add the &quot;validate&quot; option to make sure the data entered is valid:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields, 
                    header   =&gt; 1,
                    validate =&gt; {
                       name  =&gt; 'NAME',
                       email =&gt; 'EMAIL'
                    }
               );
</pre>
<p>We now get a whole bunch of JavaScript validation code, and the appropriate hooks are added so that the form is validated by the browser &quot;onsubmit&quot; as well.</p>
<p>Now, we also want to validate our form on the server side, since the user may not be running JavaScript. All we do is add the statement:</p>

<pre>    $form-&gt;validate;
</pre>
<p>Which will go through the form, checking each field specified to the &quot;validate&quot; option to see if it's ok. If there's a problem, then that field is highlighted, so that when you print it out the errors will be apparent.</p>
<p>Of course, the above returns a truth value, which we should use to see if the form was valid. That way, we only update our database if everything looks good:</p>

<pre>    if ($form-&gt;validate) {
        # print confirmation screen
        print $form-&gt;confirm;
    } else {
        # print the form for them to fill out
        print $form-&gt;render;
    }
</pre>
<p>However, we really only want to do this after our form has been submitted, since otherwise this will result in our form showing errors even though the user hasn't gotten a chance to fill it out yet. As such, we want to check for whether the form has been submitted() yet:</p>

<pre>    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # print confirmation screen
        print $form-&gt;confirm;
    } else {
        # print the form for them to fill out
        print $form-&gt;render;
    }
</pre>
<p>Now that know that our form has been submitted and is valid, we need to get our values. To do so, we use the field() method along with the name of the field we want:</p>

<pre>    my $email = $form-&gt;field(name =&gt; 'email');
</pre>
<p>Note we can just specify the name of the field if it's the only option:</p>

<pre>    my $email = $form-&gt;field('email');   # same thing
</pre>
<p>As a very useful shortcut, we can get all our fields back as a hashref of field/value pairs by calling field() with no arguments:</p>

<pre>    my $fields = $form-&gt;field;      # all fields as hashref
</pre>
<p>To make things easy, we'll use this form so that we can pass it easily into a sub of our choosing:</p>

<pre>    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # form was good, let's update database
        my $fields = $form-&gt;field;
        # update database (you write this part)
        do_data_update($fields); 
        # print confirmation screen
        print $form-&gt;confirm;
    }
</pre>
<p>Finally, let's say we decide that we like our form fields, but we need the HTML to be laid out very precisely. No problem! We simply create an &quot;HTML::Template&quot; compatible template and tell <b>FormBuilder</b> to use it. Then, in our template, we include a couple special tags which <b>FormBuilder</b> will automatically expand:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;
    &lt;title&gt;&lt;tmpl_var form-title&gt;&lt;/title&gt;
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
<p>Then, all we need to do add the &quot;template&quot; option, and the rest of the code stays the same:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields, 
                    header   =&gt; 1,
                    validate =&gt; {
                       name  =&gt; 'NAME',
                       email =&gt; 'EMAIL'
                    },
                    template =&gt; 'userinfo.tmpl'
               );
</pre>
<p>So, our complete code thus far looks like this:</p>

<pre>    use CGI::FormBuilder;
    my @fields = qw(name email password confirm_password zipcode);
    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields, 
                    header   =&gt; 1,
                    validate =&gt; {
                       name  =&gt; 'NAME',
                       email =&gt; 'EMAIL'
                    },
                    template =&gt; 'userinfo.tmpl',
               );
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # form was good, let's update database
        my $fields = $form-&gt;field;
        # update database (you write this part)
        do_data_update($fields); 
        # print confirmation screen
        print $form-&gt;confirm;
    } else {
        # print the form for them to fill out
        print $form-&gt;render;
    }
</pre>
<p>You may be surprised to learn that for many applications, the above is probably all you'll need. Just fill in the parts that affect what you want to do (like the database code), and you're on your way.</p>
<p><b>Note:</b> If you are confused at all by the backslashes you see in front of some data pieces above, such as &quot;\@fields&quot;, skip down to the brief section entitled &quot;REFERENCES&quot; at the bottom of this document (it's short).</p> <h2>METHODS</h2>
<p>This documentation is very extensive, but can be a bit dizzying due to the enormous number of options that let you tweak just about anything. As such, I recommend that you stop and visit:</p>

<pre>    www.formbuilder.org
</pre>
<p>And click on &quot;Tutorials&quot; and &quot;Examples&quot;. Then, use the following section as a reference later on.</p> <h3><b>new()</b></h3>
<p>This method creates a new $form object, which you then use to generate and process your form. In the very shortest version, you can just specify a list of fields for your form:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; [qw(first_name birthday favorite_car)]
               );
</pre>
<p>As of 3.02:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    source =&gt; 'myform.conf'   # form and field options
               );
</pre>
<p>For details on the external file format, see CGI::FormBuilder::Source::File.</p>
<p>Any of the options below, in addition to being specified to new(), can also be manipulated directly with a method of the same name. For example, to change the &quot;header&quot; and &quot;stylesheet&quot; options, either of these works:</p>

<pre>    # Way 1
    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    header =&gt; 1,
                    stylesheet =&gt; '/path/to/style.css',
               );
    # Way 2
    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields
               );
    $form-&gt;header(1);
    $form-&gt;stylesheet('/path/to/style.css');
</pre>
<p>The second form is useful if you want to wrap certain options in conditionals:</p>

<pre>    if ($have_template) {
        $form-&gt;header(0);
        $form-&gt;template('template.tmpl');
    } else {
        $form-&gt;header(1);
        $form-&gt;stylesheet('/path/to/style.css');
    }
</pre>
<p>The following is a description of each option, in alphabetical order:</p>
<dl> 
<dt>action =&gt; $script</dt> 
<dd>What script to point the form to. Defaults to itself, which is the recommended setting.</dd> 
<dt>body =&gt; \%attr</dt> 
<dd>This takes a hashref of attributes that will be stuck in the &quot;&lt;body&gt;&quot; tag verbatim (for example, bgcolor, alink, etc). See the &quot;fieldattr&quot; tag for more details, and also the &quot;template&quot; option.</dd> 
<dt>charset</dt> 
<dd>This forcibly overrides the charset. Better handled by loading an appropriate &quot;messages&quot; module, which will set this for you. See CGI::FormBuilder::Messages for more details.</dd> 
<dt>debug =&gt; 0 | 1 | 2 | 3</dt> 
<dd>If set to 1, the module spits copious debugging info to STDERR. If set to 2, it spits out even more gunk. 3 is too much. Defaults to 0.</dd> 
<dt>fields =&gt; \@array | \%hash</dt> 
<dd>As shown above, the &quot;fields&quot; option takes an arrayref of fields to use in the form. The fields will be printed out in the same order they are specified. This option is needed if you expect your form to have any fields, and is <i>the</i> central option to FormBuilder. <p>You can also specify a hashref of key/value pairs. The advantage is you can then bypass the &quot;values&quot; option. However, the big disadvantage is you cannot control the order of the fields. This is ok if you're using a template, but in real-life it turns out that passing a hashref to &quot;fields&quot; is not very useful.</p> </dd> 
<dt>fieldtype =&gt; 'type'</dt> 
<dd>This can be used to set the default type for all fields in the form. You can then override it on a per-field basis using the field() method.</dd> 
<dt>fieldattr =&gt; \%attr</dt> 
<dd>This option allows you to specify <i>any</i> HTML attribute and have it be the default for all fields. This used to be good for stylesheets, but now that there is a &quot;stylesheet&quot; option, this is fairly useless.</dd> 
<dt>fieldsets =&gt; \@attr</dt> 
<dd>This allows you to define fieldsets for your form. Fieldsets are used to group fields together. Fields are rendered in order, inside the fieldset they belong to. If a field does not have a fieldset, it is appended to the end of the form. <p>To use fieldsets, specify an arrayref of &quot;&lt;fieldset&gt;&quot; names:</p>  <pre>    fieldsets =&gt; [qw(account preferences contacts)]
    </pre> <p>You can get a different &quot;&lt;legend&gt;&quot; tag if you specify a nested arrayref:</p>  <pre>    fieldsets =&gt; [
        [ account  =&gt; 'Account Information' ],
        [ preferences =&gt; 'Website Preferences' ],
        [ contacts =&gt; 'Email and Phone Numbers' ],
    ]
    </pre> <p>If you're using the source file, that looks like this:</p>  <pre>    fieldsets: account=Account Information,preferences=...
    </pre> <p>Then, for each field, specify which fieldset it belongs to:</p>  <pre>    $form-&gt;field(name =&gt; 'first_name', fieldset =&gt; 'account');
    $form-&gt;field(name =&gt; 'last_name',  fieldset =&gt; 'account');
    $form-&gt;field(name =&gt; 'email_me',   fieldset =&gt; 'preferences');
    $form-&gt;field(name =&gt; 'home_phone', fieldset =&gt; 'contacts');
    $form-&gt;field(name =&gt; 'work_phone', fieldset =&gt; 'contacts');
    </pre> <p>You can also automatically create a new &quot;fieldset&quot; on the fly by specifying a new one:</p>  <pre>    $form-&gt;field(name =&gt; 'remember_me', fieldset =&gt; 'advanced');
    </pre> <p>To set the &quot;&lt;legend&gt;&quot; in this case, you have two options. First, you can just choose a more readable &quot;fieldset&quot; name:</p>  <pre>    $form-&gt;field(name =&gt; 'remember_me',
                 fieldset =&gt; 'Advanced');
    </pre> <p>Or, you can change the name using the &quot;fieldset&quot; accessor:</p>  <pre>    $form-&gt;fieldset(advanced =&gt; 'Advanced Options');
    </pre> <p>Note that fieldsets without fields are silently ignored, so you can also just specify a huge list of possible fieldsets to new(), and then only add fields as you need them.</p> </dd> 
<dt>fieldsubs =&gt; 0 | 1</dt> 
<dd>This allows autoloading of field names so you can directly access them as:  <pre>    $form-&gt;$fieldname(opt =&gt; 'val');
    </pre> <p>Instead of:</p>  <pre>    $form-&gt;field(name =&gt; $fieldname, opt =&gt; 'val');
    </pre> <p>Warning: If present, it will hide any attributes of the same name. For example, if you define &quot;name&quot; field, you won't be able to change your form's name dynamically. Also, you cannot use this format to create new fields. Use with caution.</p> </dd> 
<dt>font =&gt; $font | \%attr</dt> 
<dd>The font face to use for the form. This is output as a series of &quot;&lt;font&gt;&quot; tags for old browser compatibility, and will properly nest them in all of the table elements. If you specify a hashref instead of just a font name, then each key/value pair will be taken as part of the &quot;&lt;font&gt;&quot; tag:  <pre>    font =&gt; {face =&gt; 'verdana', size =&gt; '-1', color =&gt; 'gray'}
    </pre> <p>The above becomes:</p>  <pre>    &lt;font face=&quot;verdana&quot; size=&quot;-1&quot; color=&quot;gray&quot;&gt;
    </pre> <p>I used to use this all the time, but the &quot;stylesheet&quot; option is <b>SO MUCH BETTER</b>. Trust me, take a day and learn the basics of CSS, it's totally worth it.</p> </dd> 
<dt>header =&gt; 0 | 1</dt> 
<dd>If set to 1, a valid &quot;Content-type&quot; header will be printed out, along with a whole bunch of HTML &quot;&lt;body&gt;&quot; code, a &quot;&lt;title&gt;&quot; tag, and so on. This defaults to 0, since often people end up using templates or embedding forms in other HTML.</dd> 
<dt>javascript =&gt; 0 | 1</dt> 
<dd>If set to 1, JavaScript is generated in addition to HTML, the default setting.</dd> 
<dt>jserror =&gt; 'function_name'</dt> 
<dd>If specified, this will get called instead of the standard JS alert() function on error. The function signature is:  <pre>    function_name(form, invalid, alertstr, invalid_fields)
    </pre> <p>The function can be named anything you like. A simple one might look like this:</p>  <pre>    my $form = CGI::FormBuilder-&gt;new(
        jserror =&gt; 'field_errors',
        jshead =&gt; &lt;&lt;'EOJS',
function field_errors(form, invalid, alertstr, invalid_fields) {
    // first reset all fields
    for (var i=0; i &lt; form.elements.length; i++) {
        form.elements[i].className = 'normal_field';
    }
    // now attach a special style class to highlight the field
    for (var i=0; i &lt; invalid_fields.length; i++) {
        form.elements[invalid_fields[i]].className = 'invalid_field';
    }
    alert(alertstr);
    return false;
}
EOJS
    );
    </pre> <p>Note that it should return false to prevent form submission.</p> <p>This can be used in conjunction with &quot;jsfunc&quot;, which can add additional manual validations before &quot;jserror&quot; is called.</p> </dd> 
<dt>jsfunc =&gt; $jscode</dt> 
<dd>This is verbatim JavaScript that will go into the &quot;validate&quot; JavaScript function. It is useful for adding your own validation code, while still getting all the automatic hooks. If something fails, you should do two things:  <pre>    1. append to the JavaScript string &quot;alertstr&quot;
    2. increment the JavaScript number &quot;invalid&quot;
    </pre> <p>For example:</p>  <pre>    my $jsfunc = &lt;&lt;'EOJS';   # note single quote (see Hint)
      if (form.password.value == 'password') {
        alertstr += &quot;Moron, you can't use 'password' for your password!\\n&quot;;
        invalid++;
      }
    EOJS
    my $form = CGI::FormBuilder-&gt;new(... jsfunc =&gt; $jsfunc);
    </pre> <p>Then, this code will be automatically called when form validation is invoked. I find this option can be incredibly useful. Most often, I use it to bypass validation on certain submit modes. The submit button that was clicked is &quot;form._submit.value&quot;:</p>  <pre>    my $jsfunc = &lt;&lt;'EOJS';   # note single quotes (see Hint)
      if (form._submit.value == 'Delete') {
         if (confirm(&quot;Really DELETE this entry?&quot;)) return true;
         return false;
      } else if (form._submit.value == 'Cancel') {
         // skip validation since we're cancelling
         return true;
      }
    EOJS
    </pre> <p>Hint: To prevent accidental expansion of embedding strings and escapes, you should put your &quot;HERE&quot; string in single quotes, as shown above.</p> </dd> 
<dt>jshead =&gt; $jscode</dt> 
<dd>If using JavaScript, you can also specify some JavaScript code that will be included verbatim in the &lt;head&gt; section of the document. I'm not very fond of this one, what you probably want is the previous option.</dd> 
<dt>keepextras =&gt; 0 | 1 | \@array</dt> 
<dd>If set to 1, then extra parameters not set in your fields declaration will be kept as hidden fields in the form. However, you will need to use cgi_param(), <b>NOT</b> field(), to access the values. <p>This is useful if you want to keep some extra parameters like mode or company available but not have them be valid form fields:</p>  <pre>    keepextras =&gt; 1
    </pre> <p>That will preserve any extra params. You can also specify an arrayref, in which case only params in that list will be preserved. For example:</p>  <pre>    keepextras =&gt; [qw(mode company)]
    </pre> <p>Will only preserve the params &quot;mode&quot; and &quot;company&quot;. Again, to access them:</p>  <pre>    my $mode = $form-&gt;cgi_param('mode');
    $form-&gt;cgi_param(name =&gt; 'mode', value =&gt; 'relogin');
    </pre> <p>See &quot;CGI.pm&quot; for details on param() usage.</p> </dd> 
<dt>labels =&gt; \%hash</dt> 
<dd>Like &quot;values&quot;, this is a list of key/value pairs where the keys are the names of &quot;fields&quot; specified above. By default, <b>FormBuilder</b> does some snazzy case and character conversion to create pretty labels for you. However, if you want to explicitly name your fields, use this option. <p>For example:</p>  <pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; [qw(name email)],
                    labels =&gt; {
                        name  =&gt; 'Your Full Name',
                        email =&gt; 'Primary Email Address'
                    }
               );
    </pre> <p>Usually you'll find that if you're contemplating this option what you really want is a template.</p> </dd> 
<dt>lalign =&gt; 'left' | 'right' | 'center'</dt> 
<dd>A legacy shortcut for:  <pre>    th =&gt; { align =&gt; 'left' }
    </pre> <p>Even better, use the &quot;stylesheet&quot; option and tweak the &quot;.fb_label&quot; class. Either way, don't use this.</p> </dd> 
<dt>lang</dt> 
<dd>This forcibly overrides the lang. Better handled by loading an appropriate &quot;messages&quot; module, which will set this for you. See CGI::FormBuilder::Messages for more details.</dd> 
<dt>method =&gt; 'post' | 'get'</dt> 
<dd>The type of CGI method to use, either &quot;post&quot; or &quot;get&quot;. Defaults to &quot;get&quot; if nothing is specified. Note that for forms that cause changes on the server, such as database inserts, you should use the &quot;post&quot; method.</dd> 
<dt>messages =&gt; 'auto' | $file | \%hash | $locale</dt> 
<dd>This option overrides the default <b>FormBuilder</b> messages in order to provide multilingual locale support (or just different text for the picky ones). For details on this option, please refer to CGI::FormBuilder::Messages.</dd> 
<dt>name =&gt; $string</dt> 
<dd>This names the form. It is optional, but when used, it renames several key variables and functions according to the name of the form. In addition, it also adds the following &quot;&lt;div&gt;&quot; tags to each row of the table:  <pre>    &lt;tr id=&quot;${form}_${field}_row&quot;&gt;
        &lt;td id=&quot;${form}_${field}_label&quot;&gt;Label&lt;/td&gt;
        &lt;td id=&quot;${form}_${field}_input&quot;&gt;&lt;input tag&gt;&lt;/td&gt;
        &lt;td id=&quot;${form}_${field}_error&quot;&gt;Error&lt;/td&gt;&lt;!-- if invalid --&gt;
    &lt;/tr&gt;
    </pre> <p>These changes allow you to (a) use multiple forms in a sequential application and/or (b) display multiple forms inline in one document. If you're trying to build a complex multi-form app and are having problems, try naming your forms.</p> </dd> 
<dt>options =&gt; \%hash</dt> 
<dd>This is one of several <i>meta-options</i> that allows you to specify stuff for multiple fields at once:  <pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; [qw(part_number department in_stock)],
                    options =&gt; {
                        department =&gt; [qw(hardware software)],
                        in_stock   =&gt; [qw(yes no)],
                    }
               );
    </pre> <p>This has the same effect as using field() for the &quot;department&quot; and &quot;in_stock&quot; fields to set options individually.</p> </dd> 
<dt>params =&gt; $object</dt> 
<dd>This specifies an object from which the parameters should be derived. The object must have a param() method which will return values for each parameter by name. By default a CGI object will be automatically created and used. <p>However, you will want to specify this if you're using &quot;mod_perl&quot;:</p>  <pre>    use Apache::Request;
    use CGI::FormBuilder;
    sub handler {
        my $r = Apache::Request-&gt;new(shift);
        my $form = CGI::FormBuilder-&gt;new(... params =&gt; $r);
        print $form-&gt;render;
    }
    </pre> <p>Or, if you need to initialize a &quot;CGI.pm&quot; object separately and are using a &quot;post&quot; form method:</p>  <pre>    use CGI;
    use CGI::FormBuilder;
    my $q = new CGI;
    my $form = CGI::FormBuilder-&gt;new(... params =&gt; $q);
    </pre> <p>Usually you don't need to do this, unless you need to access other parameters outside of <b>FormBuilder</b>'s control.</p> </dd> 
<dt>required =&gt; \@array | 'ALL' | 'NONE'</dt> 
<dd>This is a list of those values that are required to be filled in. Those fields named must be included by the user. If the &quot;required&quot; option is not specified, by default any fields named in &quot;validate&quot; will be required. <p>In addition, the &quot;required&quot; option also takes two other settings, the strings &quot;ALL&quot; and &quot;NONE&quot;. If you specify &quot;ALL&quot;, then all fields are required. If you specify &quot;NONE&quot;, then none of them are <i>in spite of what may be set via the &quot;validate&quot; option</i>.</p> <p>This is useful if you have fields that are optional, but that you want to be validated if filled in:</p>  <pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; qw[/name email/],
                    validate =&gt; { email =&gt; 'EMAIL' },
                    required =&gt; 'NONE'
               );
    </pre> <p>This would make the &quot;email&quot; field optional, but if filled in then it would have to match the &quot;EMAIL&quot; pattern.</p> <p>In addition, it is <i>very</i> important to note that if the &quot;required&quot; <i>and</i> &quot;validate&quot; options are specified, then they are taken as an intersection. That is, only those fields specified as &quot;required&quot; must be filled in, and the rest are optional. For example:</p>  <pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; qw[/name email/],
                    validate =&gt; { email =&gt; 'EMAIL' },
                    required =&gt; [qw(name)]
               );
    </pre> <p>This would make the &quot;name&quot; field mandatory, but the &quot;email&quot; field optional. However, if &quot;email&quot; is filled in, then it must match the builtin &quot;EMAIL&quot; pattern.</p> </dd> 
<dt>reset =&gt; 0 | 1 | $string</dt> 
<dd>If set to 0, then the &quot;Reset&quot; button is not printed. If set to text, then that will be printed out as the reset button. Defaults to printing out a button that says &quot;Reset&quot;.</dd> 
<dt>selectnum =&gt; $threshold</dt> 
<dd>This detects how <b>FormBuilder</b>'s auto-type generation works. If a given field has options, then it will be a radio group by default. However, if more than &quot;selectnum&quot; options are present, then it will become a select list. The default is 5 or more options. For example:  <pre>    # This will be a radio group
    my @opt = qw(Yes No);
    $form-&gt;field(name =&gt; 'answer', options =&gt; \@opt);
    # However, this will be a select list
    my @states = qw(AK CA FL NY TX);
    $form-&gt;field(name =&gt; 'state', options =&gt; \@states);
    # Single items are checkboxes (allows unselect)
    $form-&gt;field(name =&gt; 'answer', options =&gt; ['Yes']);
    </pre> <p>There is no threshold for checkboxes since, if you think about it, they are really a multi-radio select group. As such, a radio group becomes a checkbox group if the &quot;multiple&quot; option is specified and the field has <i>less</i> than &quot;selectnum&quot; options. Got it?</p> </dd> 
<dt>smartness =&gt; 0 | 1 | 2</dt> 
<dd>By default CGI::FormBuilder tries to be pretty smart for you, like figuring out the types of fields based on their names and number of options. If you don't want this behavior at all, set &quot;smartness&quot; to 0. If you want it to be <b>really</b> smart, like figuring out what type of validation routines to use for you, set it to 2. It defaults to 1.</dd> 
<dt>sortopts =&gt; BUILTIN | 1 | \&amp;sub</dt> 
<dd>If specified to new(), this has the same effect as the same-named option to field(), only it applies to all fields.</dd> 
<dt>source =&gt; $filename</dt> 
<dd>You can use this option to initialize <b>FormBuilder</b> from an external configuration file. This allows you to separate your field code from your form layout, which is pretty cool. See CGI::FormBuilder::Source::File for details on the format of the external file.</dd> 
<dt>static =&gt; 0 | 1 | 2</dt> 
<dd>If set to 1, then the form will be output with static hidden fields. If set to 2, then in addition fields without values will be omitted. Defaults to 0.</dd> 
<dt>sticky =&gt; 0 | 1</dt> 
<dd>Determines whether or not form values should be sticky across submissions. This defaults to 1, meaning values are sticky. However, you may want to set it to 0 if you have a form which does something like adding parts to a database. See the &quot;EXAMPLES&quot; section for a good example.</dd> 
<dt>submit =&gt; 0 | 1 | $string | \@array</dt> 
<dd>If set to 0, then the &quot;Submit&quot; button is not printed. It defaults to creating a button that says &quot;Submit&quot; verbatim. If given an argument, then that argument becomes the text to show. For example:  <pre>    print $form-&gt;render(submit =&gt; 'Do Lookup');
    </pre> <p>Would make it so the submit button says &quot;Do Lookup&quot; on it.</p> <p>If you pass an arrayref of multiple values, you get a key benefit. This will create multiple submit buttons, each with a different value. In addition, though, when submitted only the one that was clicked will be sent across CGI via some JavaScript tricks. So this:</p>  <pre>    print $form-&gt;render(submit =&gt; ['Add A Gift', 'No Thank You']);
    </pre> <p>Would create two submit buttons. Clicking on either would submit the form, but you would be able to see which one was submitted via the submitted() function:</p>  <pre>    my $clicked = $form-&gt;submitted;
    </pre> <p>So if the user clicked &quot;Add A Gift&quot; then that is what would end up in the variable $clicked above. This allows nice conditionality:</p>  <pre>    if ($form-&gt;submitted eq 'Add A Gift') {
        # show the gift selection screen
    } elsif ($form-&gt;submitted eq 'No Thank You')
        # just process the form
    }
    </pre> <p>See the &quot;EXAMPLES&quot; section for more details.</p> </dd> 
<dt>styleclass =&gt; $string</dt> 
<dd>The string to use as the &quot;style&quot; name, if the following option is enabled.</dd> 
<dt>stylesheet =&gt; 0 | 1 | $path</dt> 
<dd>This option turns on stylesheets in the HTML output by <b>FormBuilder</b>. Each element is printed with the &quot;class&quot; of &quot;styleclass&quot; (&quot;fb&quot; by default). It is up to you to provide the actual style definitions. If you provide a $path rather than just a 1/0 toggle, then that $path will be included in a &quot;&lt;link&gt;&quot; tag as well. <p>The following tags are created by this option:</p>  <pre>    ${styleclass}           top-level table/form class
    ${styleclass}_required  labels for fields that are required
    ${styleclass}_invalid   any fields that failed validate()
    </pre> <p>If you're contemplating stylesheets, the best thing is to just turn this option on, then see what's spit out.</p> <p>See the section on &quot;STYLESHEETS&quot; for more details on FormBuilder style sheets.</p> </dd> 
<dt>table =&gt; 0 | 1 | \%tabletags</dt> 
<dd>By default <b>FormBuilder</b> decides how to layout the form based on the number of fields, values, etc. You can force it into a table by specifying 1, or force it out of one with 0. <p>If you specify a hashref instead, then these will be used to create the &quot;&lt;table&gt;&quot; tag. For example, to create a table with no cellpadding or cellspacing, use:</p>  <pre>    table =&gt; {cellpadding =&gt; 0, cellspacing =&gt; 0}
    </pre> <p>Also, you can specify options to the &quot;&lt;td&gt;&quot; and &quot;&lt;tr&gt;&quot; elements as well in the same fashion.</p> </dd> 
<dt>template =&gt; $filename | \%hash | \&amp;sub | $object</dt> 
<dd>This points to a filename that contains an &quot;HTML::Template&quot; compatible template to use to layout the HTML. You can also specify the &quot;template&quot; option as a reference to a hash, allowing you to further customize the template processing options, or use other template engines. <p>If &quot;template&quot; points to a sub reference, that routine is called and its return value directly returned. If it is an object, then that object's render() routine is called and its value returned.</p> <p>For lots more information, please see CGI::FormBuilder::Template.</p> </dd> 
<dt>text =&gt; $text</dt> 
<dd>This is text that is included below the title but above the actual form. Useful if you want to say something simple like &quot;Contact $adm for more help&quot;, but if you want lots of text check out the &quot;template&quot; option above.</dd> 
<dt>title =&gt; $title</dt> 
<dd>This takes a string to use as the title of the form.</dd> 
<dt>values =&gt; \%hash | \@array</dt> 
<dd>The &quot;values&quot; option takes a hashref of key/value pairs specifying the default values for the fields. These values will be overridden by the values entered by the user across the CGI. The values are used case-insensitively, making it easier to use DBI hashref records (which are in upper or lower case depending on your database). <p>This option is useful for selecting a record from a database or hardwiring some sensible defaults, and then including them in the form so that the user can change them if they wish. For example:</p>  <pre>    my $rec = $sth-&gt;fetchrow_hashref;
    my $form = CGI::FormBuilder-&gt;new(fields =&gt; \@fields,
                                     values =&gt; $rec);
    </pre> <p>You can also pass an arrayref, in which case each value is used sequentially for each field as specified to the &quot;fields&quot; option.</p> </dd> 
<dt>validate =&gt; \%hash | $object</dt> 
<dd>This option takes either a hashref of key/value pairs or a Data::FormValidator object. <p>In the case of the hashref, each key is the name of a field from the &quot;fields&quot; option, or the string &quot;ALL&quot; in which case it applies to all fields. Each value is one of the following:</p>  <pre>    - a regular expression in 'quotes' to match against
    - an arrayref of values, of which the field must be one
    - a string that corresponds to one of the builtin patterns
    - a string containing a literal code comparison to do
    - a reference to a sub to be used to validate the field
      (the sub will receive the value to check as the first arg)
    </pre> <p>In addition, each of these can also be grouped together as:</p>  <pre>    - a hashref containing pairings of comparisons to do for
      the two different languages, &quot;javascript&quot; and &quot;perl&quot;
    </pre> <p>By default, the &quot;validate&quot; option also toggles each field to make it required. However, you can use the &quot;required&quot; option to change this, see it for more details.</p> <p>Let's look at a concrete example. Note that the javascript validation is a negative match, while the perl validation is a positive match.</p>  <pre>    my $form = CGI::FormBuilder-&gt;new(
        fields =&gt; [qw(
            username    password    confirm_password
            first_name  last_name   email
        )],
        validate =&gt; {
            username   =&gt; [qw(nate jim bob)],
            first_name =&gt; '/^\w+$/',    # note the 
            last_name  =&gt; '/^\w+$/',    # single quotes!
            email      =&gt; 'EMAIL',
            password   =&gt; \&amp;check_password,
            confirm_password =&gt; {
                javascript =&gt; '!= form.password.value',       # neg
                perl       =&gt; 'eq $form-&gt;field(&quot;password&quot;)',  # pos
            },
        },
    );
    # simple sub example to check the password
    sub check_password ($) {
        my $v = shift;                   # first arg is value
        return unless $v =~ /^.{6,8}/;   # 6-8 chars
        return if $v eq &quot;password&quot;;      # dummy check
        return unless passes_crack($v);  # you write &quot;passes_crack()&quot;
        return 1;                        # success
    }
    </pre> <p>This would create both JavaScript and Perl routines on the fly that would ensure:</p>  <pre>    - &quot;username&quot; was either &quot;nate&quot;, &quot;jim&quot;, or &quot;bob&quot;
    - &quot;first_name&quot; and &quot;last_name&quot; both match the regex's specified
    - &quot;email&quot; is a valid EMAIL format
    - &quot;password&quot; passes the checks done by check_password(), meaning
       that the sub returns true
    - &quot;confirm_password&quot; is equal to the &quot;password&quot; field
    </pre> <p><b>Any regular expressions you specify must be enclosed in single quotes</b> <b>because they need to be used in both JavaScript and Perl code.</b> As such, specifying a &quot;qr//&quot; will NOT work.</p> <p>Note that for both the &quot;javascript&quot; and &quot;perl&quot; hashref code options, the form will be present as the variable named &quot;form&quot;. For the Perl code, you actually get a complete $form object meaning that you have full access to all its methods (although the field() method is probably the only one you'll need for validation).</p> <p>In addition to taking any regular expression you'd like, the &quot;validate&quot; option also has many builtin defaults that can prove helpful:</p>  <pre>    VALUE   -  is any type of non-null value
    WORD    -  is a word (\w+)
    NAME    -  matches [a-zA-Z] only
    FNAME   -  person's first name, like &quot;Jim&quot; or &quot;Joe-Bob&quot;
    LNAME   -  person's last name, like &quot;Smith&quot; or &quot;King, Jr.&quot;
    NUM     -  number, decimal or integer
    INT     -  integer
    FLOAT   -  floating-point number
    PHONE   -  phone number in form &quot;123-456-7890&quot; or &quot;(123) 456-7890&quot;
    INTPHONE-  international phone number in form &quot;+prefix local-number&quot;
    EMAIL   -  email addr in form &quot;name@host.domain&quot;
    CARD    -  credit card, including Amex, with or without -'s
    DATE    -  date in format MM/DD/YYYY
    EUDATE  -  date in format DD/MM/YYYY
    MMYY    -  date in format MM/YY or MMYY
    MMYYYY  -  date in format MM/YYYY or MMYYYY
    CCMM    -  strict checking for valid credit card 2-digit month ([0-9]|1[012])
    CCYY    -  valid credit card 2-digit year
    ZIPCODE -  US postal code in format 12345 or 12345-6789
    STATE   -  valid two-letter state in all uppercase
    IPV4    -  valid IPv4 address
    NETMASK -  valid IPv4 netmask
    FILE    -  UNIX format filename (/usr/bin)
    WINFILE -  Windows format filename (C:\windows\system)
    MACFILE -  MacOS format filename (folder:subfolder:subfolder)
    HOST    -  valid hostname (some-name)
    DOMAIN  -  valid domainname (www.i-love-bacon.com)
    ETHER   -  valid ethernet address using either : or . as separators
    </pre> <p>I know some of the above are US-centric, but then again that's where I live. :-) So if you need different processing just create your own regular expression and pass it in. If there's something really useful let me know and maybe I'll add it.</p> <p>You can also pass a Data::FormValidator object as the value of &quot;validate&quot;. This allows you to do things like requiring any one of several fields (but where you don't care which one). In this case, the &quot;required&quot; option to new() is ignored, since you should be setting the required fields through your FormValidator profile.</p> <p>By default, FormBuilder will try to use a profile named `fb' to validate itself. You can change this by providing a different profile name when you call validate().</p> <p>Note that currently, doing validation through a FormValidator object doesn't generate any JavaScript validation code for you.</p> </dd>
</dl>
<p>Note that any other options specified are passed to the &quot;&lt;form&gt;&quot; tag verbatim. For example, you could specify &quot;onsubmit&quot; or &quot;enctype&quot; to add the respective attributes.</p> <h3><b>prepare()</b></h3>
<p>This function prepares a form for rendering. It is automatically called by render(), but calling it yourself may be useful if you are using <b>Catalyst</b> or some other large framework. It returns the same hash that will be used by render():</p>

<pre>    my %expanded = $form-&gt;prepare;
</pre>
<p>You could use this to, say, tweak some custom values and then pass it to your own rendering object.</p> <h3><b>render()</b></h3>
<p>This function renders the form into HTML, and returns a string containing the form. The most common use is simply:</p>

<pre>    print $form-&gt;render;
</pre>
<p>You can also supply options to render(), just like you had called the accessor functions individually. These two uses are equivalent:</p>

<pre>    # this code:
    $form-&gt;header(1);
    $form-&gt;stylesheet('style.css');
    print $form-&gt;render;
    # is the same as:
    print $form-&gt;render(header =&gt; 1,
                        stylesheet =&gt; 'style.css');
</pre>
<p>Note that both forms make permanent changes to the underlying object. So the next call to render() will still have the header and stylesheet options in either case.</p> <h3><b>field()</b></h3>
<p>This method is used to both get at field values:</p>

<pre>    my $bday = $form-&gt;field('birthday');
</pre>
<p>As well as make changes to their attributes:</p>

<pre>    $form-&gt;field(name  =&gt; 'fname',
                 label =&gt; &quot;First Name&quot;);
</pre>
<p>A very common use is to specify a list of options and/or the field type:</p>

<pre>    $form-&gt;field(name    =&gt; 'state',
                 type    =&gt; 'select',
                 options =&gt; \@states);      # you supply @states
</pre>
<p>In addition, when you call field() without any arguments, it returns a list of valid field names in an array context:</p>

<pre>    my @fields = $form-&gt;field;
</pre>
<p>And a hashref of field/value pairs in scalar context:</p>

<pre>    my $fields = $form-&gt;field;
    my $name = $fields-&gt;{name};
</pre>
<p>Note that if you call it in this manner, you only get one single value per field. This is fine as long as you don't have multiple values per field (the normal case). However, if you have a field that allows multiple options:</p>

<pre>    $form-&gt;field(name =&gt; 'color', options =&gt; \@colors,
                 multiple =&gt; 1);        # allow multi-select
</pre>
<p>Then you will only get one value for &quot;color&quot; in the hashref. In this case you'll need to access it via field() to get them all:</p>

<pre>    my @colors = $form-&gt;field('color');
</pre>
<p>The &quot;name&quot; option is described first, and the remaining options are in order:</p>
<dl> 
<dt>name =&gt; $name</dt> 
<dd>The field to manipulate. The &quot;name =&gt;&quot; part is optional if it's the only argument. For example:  <pre>    my $email = $form-&gt;field(name =&gt; 'email');
    my $email = $form-&gt;field('email');   # same thing
    </pre> <p>However, if you're specifying more than one argument, then you must include the &quot;name&quot; part:</p>  <pre>    $form-&gt;field(name =&gt; 'email', size =&gt; '40');
    </pre> </dd> 
<dt>add_after_option =&gt; $html</dt> 
<dd>Adds the specified HTML code after each checkbox (or radio) option.</dd> 
<dt>add_before_option =&gt; $html</dt> 
<dd>Adds the specified HTML code before each checkbox (or radio) option.</dd> 
<dt>columns =&gt; 0 | $width</dt> 
<dd>If set and the field is of type 'checkbox' or 'radio', then the options will be wrapped at the given width.</dd> 
<dt>comment =&gt; $string</dt> 
<dd>This prints out the given comment <i>after</i> the field. A good use of this is for additional help on what the field should contain:  <pre>    $form-&gt;field(name    =&gt; 'dob',
                 label   =&gt; 'D.O.B.',
                 comment =&gt; 'in the format MM/DD/YY');
    </pre> <p>The above would yield something like this:</p>  <pre>    D.O.B. [____________] in the format MM/DD/YY
    </pre> <p>The comment is rendered verbatim, meaning you can use HTML links or code in it if you want.</p> </dd> 
<dt>cleanopts =&gt; 0 | 1</dt> 
<dd>If set to 1 (the default), field options are escaped to make sure any special chars don't screw up the HTML. Set to 0 if you want to include verbatim HTML in your options, and know what you're doing.</dd> 
<dt>cookies =&gt; 0 | 1</dt> 
<dd>Controls whether to generate a cookie if &quot;sessionid&quot; has been set. This also requires that &quot;header&quot; be set as well, since the cookie is wrapped in the header. Defaults to 1, meaning it will automatically work if you turn on &quot;header&quot;.</dd> 
<dt>force =&gt; 0 | 1</dt> 
<dd>This is used in conjunction with the &quot;value&quot; option to forcibly override a field's value. See below under the &quot;value&quot; option for more details. For compatibility with &quot;CGI.pm&quot;, you can also call this option &quot;override&quot; instead, but don't tell anyone.</dd> 
<dt>growable =&gt; 0 | 1 | $limit</dt> 
<dd>This option adds a button and the appropriate JavaScript code to your form to allow the additional copies of the field to be added by the client filling out the form. Currently, this only works with &quot;text&quot; and &quot;file&quot; field types. <p>If you set &quot;growable&quot; to a positive integer greater than 1, that will become the limit of growth for that field. You won't be able to add more than $limit extra inputs to the form, and FormBuilder will issue a warning if the CGI params come in with more than the allowed number of values.</p> </dd> 
<dt>jsclick =&gt; $jscode</dt> 
<dd>This is a cool abstraction over directly specifying the JavaScript action. This turns out to be extremely useful, since if a field type changes from &quot;select&quot; to &quot;radio&quot; or &quot;checkbox&quot;, then the action changes from &quot;onchange&quot; to &quot;onclick&quot;. Why?!?! <p>So if you said:</p>  <pre>    $form-&gt;field(name    =&gt; 'credit_card', 
                 options =&gt; \@cards,
                 jsclick =&gt; 'recalc_total();');
    </pre> <p>This would generate the following code, depending on the number of @cards:</p>  <pre>    &lt;select name=&quot;credit_card&quot; onchange=&quot;recalc_total();&quot;&gt; ...
    &lt;radio name=&quot;credit_card&quot; onclick=&quot;recalc_total();&quot;&gt; ...
    </pre> <p>You get the idea.</p> </dd> 
<dt>jsmessage =&gt; $string</dt> 
<dd>You can use this to specify your own custom message for the field, which will be printed if it fails validation. The &quot;jsmessage&quot; option affects the JavaScript popup box, and the &quot;message&quot; option affects what is printed out if the server-side validation fails. If &quot;message&quot; is specified but not &quot;jsmessage&quot;, then &quot;message&quot; will be used for JavaScript as well.  <pre>    $form-&gt;field(name      =&gt; 'cc',
                 label     =&gt; 'Credit Card',
                 message   =&gt; 'Invalid credit card number',
                 jsmessage =&gt; 'The card number in &quot;%s&quot; is invalid');
    </pre> <p>The %s will be filled in with the field's &quot;label&quot;.</p> </dd> 
<dt>label =&gt; $string</dt> 
<dd>This is the label printed out before the field. By default it is automatically generated from the field name. If you want to be really lazy, get in the habit of naming your database fields as complete words so you can pass them directly to/from your form.</dd> 
<dt>labels =&gt; \%hash</dt> 
<dd><b>This option to field() is outdated.</b> You can get the same effect by passing data structures directly to the &quot;options&quot; argument (see below). If you have well-named data, check out the &quot;nameopts&quot; option. <p>This takes a hashref of key/value pairs where each key is one of the options, and each value is what its printed label should be:</p>  <pre>    $form-&gt;field(name    =&gt; 'state',
                 options =&gt; [qw(AZ CA NV OR WA)],
                 labels  =&gt; {
                      AZ =&gt; 'Arizona',
                      CA =&gt; 'California',
                      NV =&gt; 'Nevada',
                      OR =&gt; 'Oregon',
                      WA =&gt; 'Washington
                 });
    </pre> <p>When rendered, this would create a select list where the option values were &quot;CA&quot;, &quot;NV&quot;, etc, but where the state's full name was displayed for the user to select. As mentioned, this has the exact same effect:</p>  <pre>    $form-&gt;field(name    =&gt; 'state',
                 options =&gt; [
                    [ AZ =&gt; 'Arizona' ], 
                    [ CA =&gt; 'California' ],
                    [ NV =&gt; 'Nevada' ],
                    [ OR =&gt; 'Oregon' ],
                    [ WA =&gt; 'Washington ],
                 ]);
    </pre> <p>I can think of some rare situations where you might have a set of predefined labels, but only some of those are present in a given field... but usually you should just use the &quot;options&quot; arg.</p> </dd> 
<dt>linebreaks =&gt; 0 | 1</dt> 
<dd>Similar to the top-level &quot;linebreaks&quot; option, this one will put breaks in between options, to space things out more. This is useful with radio and checkboxes especially.</dd> 
<dt>message =&gt; $string</dt> 
<dd>Like &quot;jsmessage&quot;, this customizes the output error string if server-side validation fails for the field. The &quot;message&quot; option will also be used for JavaScript messages if it is specified but &quot;jsmessage&quot; is not. See above under &quot;jsmessage&quot; for details.</dd> 
<dt>multiple =&gt; 0 | 1</dt> 
<dd>If set to 1, then the user is allowed to choose multiple values from the options provided. This turns radio groups into checkboxes and selects into multi-selects. Defaults to automatically being figured out based on number of values.</dd> 
<dt>nameopts =&gt; 0 | 1</dt> 
<dd>If set to 1, then options for select lists will be automatically named using the same algorithm as field labels. For example:  <pre>    $form-&gt;field(name     =&gt; 'department', 
                 options  =&gt; qw[(molecular_biology
                                 philosophy psychology
                                 particle_physics
                                 social_anthropology)],
                 nameopts =&gt; 1);
    </pre> <p>This would create a list like:</p>  <pre>    &lt;select name=&quot;department&quot;&gt;
    &lt;option value=&quot;molecular_biology&quot;&gt;Molecular Biology&lt;/option&gt;
    &lt;option value=&quot;philosophy&quot;&gt;Philosophy&lt;/option&gt;
    &lt;option value=&quot;psychology&quot;&gt;Psychology&lt;/option&gt;
    &lt;option value=&quot;particle_physics&quot;&gt;Particle Physics&lt;/option&gt;
    &lt;option value=&quot;social_anthropology&quot;&gt;Social Anthropology&lt;/option&gt;
    &lt;/select&gt;
    </pre> <p>Basically, you get names for the options that are determined in the same way as the names for the fields. This is designed as a simpler alternative to using custom &quot;options&quot; data structures if your data is regular enough to support it.</p> </dd> 
<dt>other =&gt; 0 | 1 | \%attr</dt> 
<dd>If set, this automatically creates an &quot;other&quot; field to the right of the main field. This is very useful if you want to present a present list, but then also allow the user to enter their own entry:  <pre>    $form-&gt;field(name    =&gt; 'vote_for_president',
                 options =&gt; [qw(Bush Kerry)],
                 other   =&gt; 1);
    </pre> <p>That would generate HTML somewhat like this:</p>  <pre>    Vote For President:  [ ] Bush [ ] Kerry [ ] Other: [______]
    </pre> <p>If the &quot;other&quot; button is checked, then the box becomes editable so that the user can write in their own text. This &quot;other&quot; box will be subject to the same validation as the main field, to make sure your data for that field is consistent.</p> </dd> 
<dt>options =&gt; \@options | \%options | \&amp;sub</dt> 
<dd>This takes an arrayref of options. It also automatically results in the field becoming a radio (if &lt; 5) or select list (if &gt;= 5), unless you explicitly set the type with the &quot;type&quot; parameter:  <pre>    $form-&gt;field(name =&gt; 'opinion',
                 options =&gt; [qw(yes no maybe so)]);
    </pre> <p>From that, you will get something like this:</p>  <pre>    &lt;select name=&quot;opinion&quot;&gt;
    &lt;option value=&quot;yes&quot;&gt;yes&lt;/option&gt;
    &lt;option value=&quot;no&quot;&gt;no&lt;/option&gt;
    &lt;option value=&quot;maybe&quot;&gt;maybe&lt;/option&gt;
    &lt;option value=&quot;so&quot;&gt;so&lt;/option&gt;
    &lt;/select&gt;
    </pre> <p>Also, this can accept more complicated data structures, allowing you to specify different labels and values for your options. If a given item is either an arrayref or hashref, then the first element will be taken as the value and the second as the label. For example, this:</p>  <pre>    push @opt, ['yes', 'You betcha!'];
    push @opt, ['no', 'No way Jose'];
    push @opt, ['maybe', 'Perchance...'];
    push @opt, ['so', 'So'];
    $form-&gt;field(name =&gt; 'opinion', options =&gt; \@opt);
    </pre> <p>Would result in something like the following:</p>  <pre>    &lt;select name=&quot;opinion&quot;&gt;
    &lt;option value=&quot;yes&quot;&gt;You betcha!&lt;/option&gt;
    &lt;option value=&quot;no&quot;&gt;No way Jose&lt;/option&gt;
    &lt;option value=&quot;maybe&quot;&gt;Perchance...&lt;/option&gt;
    &lt;option value=&quot;so&quot;&gt;So&lt;/option&gt;
    &lt;/select&gt;
    </pre> <p>And this code would have the same effect:</p>  <pre>    push @opt, { yes =&gt; 'You betcha!' };
    push @opt, { no  =&gt; 'No way Jose' };
    push @opt, { maybe =&gt; 'Perchance...' };
    push @opt, { so  =&gt; 'So' };
    $form-&gt;field(name =&gt; 'opinion', options =&gt; \@opt);
    </pre> <p>Finally, you can specify a &quot;\&amp;sub&quot; which must return either an &quot;\@arrayref&quot; or &quot;\%hashref&quot; of data, which is then expanded using the same algorithm.</p> </dd> 
<dt>optgroups =&gt; 0 | 1 | \%hashref</dt> 
<dd>If &quot;optgroups&quot; is specified for a field (&quot;select&quot; fields only), then the above &quot;options&quot; array is parsed so that the third argument is taken as the name of the optgroup, and an &quot;&lt;optgroup&gt;&quot; tag is generated appropriately. <p>An example will make this behavior immediately obvious:</p>  <pre>  my $opts = $dbh-&gt;selectall_arrayref(
                &quot;select id, name, category from software
                 order by category, name&quot;
              );
  $form-&gt;field(name =&gt; 'software_title',
               options =&gt; $opts,
               optgroups =&gt; 1);
    </pre> <p>The &quot;optgroups&quot; setting would then parse the third element of $opts so that you'd get an &quot;optgroup&quot; every time that &quot;category&quot; changed:</p>  <pre>  &lt;optgroup label=&quot;antivirus&quot;&gt;
     &lt;option value=&quot;12&quot;&gt;Norton Anti-virus 1.2&lt;/option&gt;
     &lt;option value=&quot;11&quot;&gt;McAfee 1.1&lt;/option&gt;
  &lt;/optgroup&gt;
  &lt;optgroup label=&quot;office&quot;&gt;
     &lt;option value=&quot;3&quot;&gt;Microsoft Word&lt;/option&gt;
     &lt;option value=&quot;4&quot;&gt;Open Office&lt;/option&gt;
     &lt;option value=&quot;6&quot;&gt;WordPerfect&lt;/option&gt;
  &lt;/optgroup&gt;
    </pre> <p>In addition, if &quot;optgroups&quot; is instead a hashref, then the name of the optgroup is gotten from that. Using the above example, this would help if you had the category name in a separate table, and were just storing the &quot;category_id&quot; in the &quot;software&quot; table. You could provide an &quot;optgroups&quot; hash like:</p>  <pre>    my %optgroups = (
        1   =&gt;  'antivirus',
        2   =&gt;  'office',
        3   =&gt;  'misc',
    );
    $form-&gt;field(..., optgroups =&gt; \%optgroups);
    </pre> <p>Note: No attempt is made by <b>FormBuilder</b> to properly sort your option optgroups - it is up to you to provide them in a sensible order.</p> </dd> 
<dt>required =&gt; 0 | 1</dt> 
<dd>If set to 1, the field must be filled in:  <pre>    $form-&gt;field(name =&gt; 'email', required =&gt; 1);
    </pre> <p>This is rarely useful - what you probably want are the &quot;validate&quot; and &quot;required&quot; options to new().</p> </dd> 
<dt>selectname =&gt; 0 | 1 | $string</dt> 
<dd>By default, this is set to 1 and any single-select lists are prefixed by the message &quot;form_select_default&quot; (&quot;-select-&quot; for English). If set to 0, then this string is not prefixed. If set to a $string, then that string is used explicitly. <p>Philosophically, the &quot;-select-&quot; behavior is intentional because it allows a null item to be transmitted (the same as not checking any checkboxes or radio buttons). Otherwise, the first item in a select list is automatically sent when the form is submitted. If you would like an item to be &quot;pre-selected&quot;, consider using the &quot;value&quot; option to specify the default value.</p> </dd> 
<dt>sortopts =&gt; BUILTIN | 1 | \&amp;sub</dt> 
<dd>If set, and there are options, then the options will be sorted in the specified order. There are four possible values for the &quot;BUILTIN&quot; setting:  <pre>    NAME            Sort option values by name
    NUM             Sort option values numerically
    LABELNAME       Sort option labels by name
    LABELNUM        Sort option labels numerically
    </pre> <p>For example:</p>  <pre>    $form-&gt;field(name =&gt; 'category',
                 options =&gt; \@cats,
                 sortopts =&gt; 'NAME');
    </pre> <p>Would sort the @cats options in alphabetic (&quot;NAME&quot;) order. The option &quot;NUM&quot; would sort them in numeric order. If you specify &quot;1&quot;, then an alphabetic sort is done, just like the default Perl sort.</p> <p>In addition, you can specify a sub reference which takes pairs of values to compare and returns the appropriate return value that Perl sort() expects.</p> </dd> 
<dt>type =&gt; $type</dt> 
<dd>The type of input box to create. Default is &quot;text&quot;, and valid values include anything allowed by the HTML specs, including &quot;select&quot;, &quot;radio&quot;, &quot;checkbox&quot;, &quot;textarea&quot;, &quot;password&quot;, &quot;hidden&quot;, and so on. <p>By default, the type is automatically determined by <b>FormBuilder</b> based on the following algorithm:</p>  <pre>    Field options?
        No = text (done)
        Yes:
            Less than 'selectnum' setting?
                No = select (done)
                Yes:
                    Is the 'multiple' option set?
                    Yes = checkbox (done)
                    No:
                        Have just one single option?
                            Yes = checkbox (done)
                            No = radio (done)
    </pre> <p>I recommend you let <b>FormBuilder</b> do this for you in most cases, and only tweak those you really need to.</p> </dd> 
<dt>value =&gt; $value | \@values</dt> 
<dd>The &quot;value&quot; option can take either a single value or an arrayref of multiple values. In the case of multiple values, this will result in the field automatically becoming a multiple select list or radio group, depending on the number of options specified. <p><b>If a CGI value is present it will always win.</b> To forcibly change a value, you need to specify the &quot;force&quot; option:</p>  <pre>    # Example that hides credit card on confirm screen
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        my $val = $form-&gt;field;
        # hide CC number
        $form-&gt;field(name =&gt; 'credit_card',
                     value =&gt; '(not shown)',
                     force =&gt; 1);
        print $form-&gt;confirm;
    }
    </pre> <p>This would print out the string &quot;(not shown)&quot; on the confirm() screen instead of the actual number.</p> </dd> 
<dt>validate =&gt; '/regex/'</dt> 
<dd>Similar to the &quot;validate&quot; option used in new(), this affects the validation just of that single field. As such, rather than a hashref, you would just specify the regex to match against. <p><b>This regex must be specified as a single-quoted string, and</b> <b>NOT as a qr// regex</b>. The reason for this is it needs to be usable by the JavaScript routines as well.</p> </dd> 
<dt>$htmlattr =&gt; $htmlval</dt> 
<dd>In addition to the above tags, the field() function can take any other valid HTML attribute, which will be placed in the tag verbatim. For example, if you wanted to alter the class of the field (if you're using stylesheets and a template, for example), you could say:  <pre>    $form-&gt;field(name =&gt; 'email', class =&gt; 'FormField',
                 size =&gt; 80);
    </pre> <p>Then when you call &quot;$form-&quot;render&gt; you would get a field something like this:</p>  <pre>    &lt;input type=&quot;text&quot; name=&quot;email&quot; class=&quot;FormField&quot; size=&quot;80&quot;&gt;
    </pre> <p>(Of course, for this to really work you still have to create a class called &quot;FormField&quot; in your stylesheet.)</p> <p>See also the &quot;fieldattr&quot; option which provides global attributes to all fields.</p> </dd>
</dl> <h3><b>cgi_param()</b></h3>
<p>The above field() method will only return fields which you have <i>explicitly</i> defined in your form. Excess parameters will be silently ignored, to help ensure users can't mess with your form.</p>
<p>But, you may have some times when you want extra params so that you can maintain state, but you don't want it to appear in your form. Branding is an easy example:</p>

<pre>    http://hr-outsourcing.com/newuser.cgi?company=mr_propane
</pre>
<p>This could change your page's HTML so that it displayed the appropriate company name and logo, without polluting your form parameters.</p>
<p>This call simply redispatches to &quot;CGI.pm&quot;'s param() method, so consult those docs for more information.</p> <h3><b>tmpl_param()</b></h3>
<p>This allows you to manipulate template parameters directly. Extending the above example:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(template =&gt; 'some.tmpl');
    my $company = $form-&gt;cgi_param('company');
    $form-&gt;tmpl_param(company =&gt; $company);
</pre>
<p>Then, in your template:</p>

<pre>    Hello, &lt;tmpl_var company&gt; employee!
    &lt;p&gt;
    Please fill out this form:
    &lt;tmpl_var form-start&gt;
    &lt;!-- etc... --&gt;
</pre>
<p>For really precise template control, you can actually create your own template object and then pass it directly to <b>FormBuilder</b>. See CGI::FormBuilder::Template for more details.</p> <h3><b>sessionid()</b></h3>
<p>This gets and sets the sessionid, which is stored in the special form field &quot;_sessionid&quot;. By default no session ids are generated or used. Rather, this is intended to provide a hook for you to easily integrate this with a session id module like &quot;CGI::Session&quot;.</p>
<p>Since you can set the session id via the &quot;_sessionid&quot; field, you can pass it as an argument when first showing the form:</p>

<pre>    http://mydomain.com/forms/update_info.cgi?_sessionid=0123-091231
</pre>
<p>This would set things up so that if you called:</p>

<pre>    my $id = $form-&gt;sessionid;
</pre>
<p>This would get the value &quot;0123-091231&quot; in your script. Conversely, if you generate a new sessionid on your own, and wish to include it automatically, simply set is as follows:</p>

<pre>    $form-&gt;sessionid($id);
</pre>
<p>If the sessionid is set, and &quot;header&quot; is set, then <b>FormBuilder</b> will also automatically generate a cookie for you.</p>
<p>See &quot;EXAMPLES&quot; for &quot;CGI::Session&quot; example.</p> <h3><b>submitted()</b></h3>
<p>This returns the value of the &quot;Submit&quot; button if the form has been submitted, undef otherwise. This allows you to either test it in a boolean context:</p>

<pre>    if ($form-&gt;submitted) { ... }
</pre>
<p>Or to retrieve the button that was actually clicked on in the case of multiple submit buttons:</p>

<pre>    if ($form-&gt;submitted eq 'Update') {
        ...
    } elsif ($form-&gt;submitted eq 'Delete') {
        ...
    }
</pre>
<p>It's best to call validate() in conjunction with this to make sure the form validation works. To make sure you're getting accurate info, it's recommended that you name your forms with the &quot;name&quot; option described above.</p>
<p>If you're writing a multiple-form app, you should name your forms with the &quot;name&quot; option to ensure that you are getting an accurate return value from this sub. See the &quot;name&quot; option above, under render().</p>
<p>You can also specify the name of an optional field which you want to &quot;watch&quot; instead of the default &quot;_submitted&quot; hidden field. This is useful if you have a search form and also want to be able to link to it from other documents directly, such as:</p>

<pre>    mysearch.cgi?lookup=what+to+look+for
</pre>
<p>Normally, submitted() would return false since the &quot;_submitted&quot; field is not included. However, you can override this by saying:</p>

<pre>    $form-&gt;submitted('lookup');
</pre>
<p>Then, if the lookup field is present, you'll get a true value. (Actually, you'll still get the value of the &quot;Submit&quot; button if present.)</p> <h3><b>validate()</b></h3>
<p>This validates the form based on the validation criteria passed into new() via the &quot;validate&quot; option. In addition, you can specify additional criteria to check that will be valid for just that call of validate(). This is useful is you have to deal with different geos:</p>

<pre>    if ($location eq 'US') {
        $form-&gt;validate(state =&gt; 'STATE', zipcode =&gt; 'ZIPCODE');
    } else {
        $form-&gt;validate(state =&gt; '/^\w{2,3}$/');
    }
</pre>
<p>You can also provide a Data::FormValidator object as the first argument. In that case, the second argument (if present) will be interpreted as the name of the validation profile to use. A single string argument will also be interpreted as a validation profile name.</p>
<p>Note that if you pass args to your validate() function like this, you will not get JavaScript generated or required fields placed in bold. So, this is good for conditional validation like the above example, but for most applications you want to pass your validation requirements in via the &quot;validate&quot; option to the new() function, and just call the validate() function with no arguments.</p> <h3><b>confirm()</b></h3>
<p>The purpose of this function is to print out a static confirmation screen showing a short message along with the values that were submitted. It is actually just a special wrapper around render(), twiddling a couple options.</p>
<p>If you're using templates, you probably want to specify a separate success template, such as:</p>

<pre>    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        print $form-&gt;confirm(template =&gt; 'success.tmpl');
    } else {
        print $form-&gt;render(template =&gt; 'fillin.tmpl');
    }
</pre>
<p>So that you don't get the same screen twice.</p> <h3><b>mailconfirm()</b></h3>
<p>This sends a confirmation email to the named addresses. The &quot;to&quot; argument is required; everything else is optional. If no &quot;from&quot; is specified then it will be set to the address &quot;auto-reply&quot; since that is a common quasi-standard in the web app world.</p>
<p>This does not send any of the form results. Rather, it simply prints out a message saying the submission was received.</p> <h3><b>mailresults()</b></h3>
<p>This emails the form results to the specified address(es). By default it prints out the form results separated by a colon, such as:</p>

<pre>    name: Nate Wiger
    email: nate@wiger.org
    colors: red green blue
</pre>
<p>And so on. You can change this by specifying the &quot;delimiter&quot; and &quot;joiner&quot; options. For example this:</p>

<pre>    $form-&gt;mailresults(to =&gt; $to, delimiter =&gt; '=', joiner =&gt; ',');
</pre>
<p>Would produce an email like this:</p>

<pre>    name=Nate Wiger
    email=nate@wiger.org
    colors=red,green,blue
</pre>
<p>Note that now the last field (&quot;colors&quot;) is separated by commas since you have multiple values and you specified a comma as your &quot;joiner&quot;.</p> <h3><b>mailresults()</b> with plugin</h3>
<p>Now you can also specify a plugin to use with mailresults, in the namespace &quot;CGI::FormBuilder::Mail::*&quot;. These plugins may depend on other libraries. For example, this:</p>

<pre>    $form-&gt;mailresults(
        plugin          =&gt; 'FormatMultiPart',
        from            =&gt; 'Mark Hedges &lt;hedges@ucsd.edu&gt;',
        to              =&gt; 'Nate Wiger &lt;nwiger@gmail.com&gt;',
        smtp            =&gt; $smtp_host_or_ip,
        format          =&gt; 'plain',
    );
</pre>
<p>will send your mail formatted nicely in text using &quot;Text::FormatTable&quot;. (And if you used format =&gt; 'html' it would use &quot;HTML::QuickTable&quot;.)</p>
<p>This particular plugin uses &quot;MIME::Lite&quot; and &quot;Net::SMTP&quot; to communicate directly with the SMTP server, and does not rely on a shell escape. See CGI::FormBuilder::Mail::FormatMultiPart for more information.</p>
<p>This establishes a simple mail plugin implementation standard for your own <b>mailresults()</b> plugins. The plugin should reside under the &quot;CGI::FormBuilder::Mail::*&quot; namespace. It should have a constructor <b>new()</b> which accepts a hash-as-array of named arg parameters, including form =&gt; $form. It should have a <b>mailresults()</b> object method that does the right thing. It should use &quot;CGI::FormBuilder::Util&quot; and <b>puke()</b> if something goes wrong.</p>
<p>Calling $form-&gt;mailresults( plugin =&gt; 'Foo', ... ) will load &quot;CGI::FormBuilder::Mail::Foo&quot; and will pass the FormBuilder object as a named param 'form' with all other parameters passed intact.</p>
<p>If it should croak, confess, die or otherwise break if something goes wrong, FormBuilder.pm will warn any errors and the built-in <b>mailresults()</b> method will still try.</p> <h3><b>mail()</b></h3>
<p>This is a more generic version of the above; it sends whatever is given as the &quot;text&quot; argument via email verbatim to the &quot;to&quot; address. In addition, if you're not running &quot;sendmail&quot; you can specify the &quot;mailer&quot; parameter to give the path of your mailer. This option is accepted by the above functions as well.</p> <h2>COMPATIBILITY</h2>
<p>The following methods are provided to make <b>FormBuilder</b> behave more like other modules, when desired.</p> <h3><b>header()</b></h3>
<p>Returns a &quot;CGI.pm&quot; header, but only if &quot;header =&gt; 1&quot; is set.</p> <h3><b>param()</b></h3>
<p>This is an alias for field(), provided for compatibility. However, while field() <i>does</i> act &quot;compliantly&quot; for easy use in &quot;CGI::Session&quot;, &quot;Apache::Request&quot;, etc, it is <i>not</i> 100% the same. As such, I recommend you use field() in your code, and let receiving objects figure the param() thing out when needed:</p>

<pre>    my $sess = CGI::Session-&gt;new(...);
    $sess-&gt;save_param($form);   # will see param()
</pre> <h3><b>query_string()</b></h3>
<p>This returns a query string similar to &quot;CGI.pm&quot;, but <b>ONLY</b> containing form fields and any &quot;keepextras&quot;, if specified. Other params are ignored.</p> <h3><b>self_url()</b></h3>
<p>This returns a self url, similar to &quot;CGI.pm&quot;, but again <b>ONLY</b> with form fields.</p> <h3><b>script_name()</b></h3>
<p>An alias for &quot;$form-&gt;action&quot;.</p> <h2>STYLESHEETS (CSS)</h2>
<p>If the &quot;stylesheet&quot; option is enabled (by setting it to 1 or the path of a CSS file), then <b>FormBuilder</b> will automatically output style classes for every single form element:</p>

<pre>    fb              main form table
    fb_label        td containing field label
    fb_field        td containing field input tag
    fb_submit       td containing submit button(s)
    fb_input        input types
    fb_select       select types
    fb_checkbox     checkbox types
    fb_radio        radio types
    fb_option       labels for checkbox/radio options
    fb_button       button types
    fb_hidden       hidden types
    fb_static       static types
    fb_required     span around labels for required fields
    fb_invalid      span around labels for invalid fields
    fb_comment      span around field comment
    fb_error        span around field error message
</pre>
<p>Here's a simple example that you can put in &quot;fb.css&quot; which spruces up a couple basic form features:</p>

<pre>    /* FormBuilder */
    .fb {
        background: #ffc;
        font-family: verdana,arial,sans-serif;
        font-size: 10pt;
    }
    .fb_label {
        text-align: right;
        padding-right: 1em;
    }
    .fb_comment {
        font-size: 8pt;
        font-style: italic;
    }
    .fb_submit {
        text-align: center;
    }
    .fb_required {
        font-weight: bold;
    }
    .fb_invalid {
        color: #c00;
        font-weight: bold;
    }
    .fb_error {
        color: #c00;
        font-style: italic;
    }
</pre>
<p>Of course, if you're familiar with CSS, you know a lot more is possible. Also, you can mess with all the id's (if you name your forms) to manipulate fields more exactly.</p> <h2>EXAMPLES</h2>
<p>I find this module incredibly useful, so here are even more examples, pasted from sample code that I've written:</p> <h3>Ex1: order.cgi</h3>
<p>This example provides an order form, complete with validation of the important fields, and a &quot;Cancel&quot; button to abort the whole thing.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::FormBuilder;
    my @states = my_state_list();   # you write this
    my $form = CGI::FormBuilder-&gt;new(
                    method =&gt; 'post',
                    fields =&gt; [
                        qw(first_name last_name
                           email send_me_emails
                           address state zipcode
                           credit_card expiration)
                    ],
                    header =&gt; 1,
                    title  =&gt; 'Finalize Your Order',
                    submit =&gt; ['Place Order', 'Cancel'],
                    reset  =&gt; 0,
                    validate =&gt; {
                         email   =&gt; 'EMAIL',
                         zipcode =&gt; 'ZIPCODE',
                         credit_card =&gt; 'CARD',
                         expiration  =&gt; 'MMYY',
                    },
                    required =&gt; 'ALL',
                    jsfunc =&gt; &lt;&lt;EOJS,
    // skip js validation if they clicked &quot;Cancel&quot;
    if (this._submit.value == 'Cancel') return true;
EOJS
               );
    # Provide a list of states
    $form-&gt;field(name    =&gt; 'state',
                 options =&gt; \@states,
                 sortopts=&gt; 'NAME');
    # Options for mailing list
    $form-&gt;field(name    =&gt; 'send_me_emails',
                 options =&gt; [[1 =&gt; 'Yes'], [0 =&gt; 'No']],
                 value   =&gt; 0);   # &quot;No&quot;
    # Check for valid order
    if ($form-&gt;submitted eq 'Cancel') {
        # redirect them to the homepage
        print $form-&gt;cgi-&gt;redirect('/');
        exit; 
    }
    elsif ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # your code goes here to do stuff...
        print $form-&gt;confirm;
    }
    else {
        # either first printing or needs correction
        print $form-&gt;render;
    }
</pre>
<p>This will create a form called &quot;Finalize Your Order&quot; that will provide a pulldown menu for the &quot;state&quot;, a radio group for &quot;send_me_emails&quot;, and normal text boxes for the rest. It will then validate all the fields, using specific patterns for those fields specified to &quot;validate&quot;.</p> <h3>Ex2: order_form.cgi</h3>
<p>Here's an example that adds some fields dynamically, and uses the &quot;debug&quot; option spit out gook:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(
                    method =&gt; 'post',
                    fields =&gt; [
                        qw(first_name last_name email
                           address state zipcode)
                    ],
                    header =&gt; 1,
                    debug  =&gt; 2,    # gook
                    required =&gt; 'NONE',
               );
    # This adds on the 'details' field to our form dynamically
    $form-&gt;field(name =&gt; 'details',
                 type =&gt; 'textarea',
                 cols =&gt; '50',
                 rows =&gt; '10');
    # And this adds user_name with validation
    $form-&gt;field(name  =&gt; 'user_name',
                 value =&gt; $ENV{REMOTE_USER},
                 validate =&gt; 'NAME');
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # ... more code goes here to do stuff ...
        print $form-&gt;confirm;
    } else {
        print $form-&gt;render;
    }
</pre>
<p>In this case, none of the fields are required, but the &quot;user_name&quot; field will still be validated if filled in.</p> <h3>Ex3: ticket_search.cgi</h3>
<p>This is a simple search script that uses a template to layout the search parameters very precisely. Note that we set our options for our different fields and types.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; [qw(type string status category)],
                    header =&gt; 1,
                    template =&gt; 'ticket_search.tmpl',
                    submit =&gt; 'Search',     # search button
                    reset  =&gt; 0,            # and no reset
               );
    # Need to setup some specific field options
    $form-&gt;field(name    =&gt; 'type',
                 options =&gt; [qw(ticket requestor hostname sysadmin)]);
    $form-&gt;field(name    =&gt; 'status',
                 type    =&gt; 'radio',
                 options =&gt; [qw(incomplete recently_completed all)],
                 value   =&gt; 'incomplete');
    $form-&gt;field(name    =&gt; 'category',
                 type    =&gt; 'checkbox',
                 options =&gt; [qw(server network desktop printer)]);
    # Render the form and print it out so our submit button says &quot;Search&quot;
    print $form-&gt;render;
</pre>
<p>Then, in our &quot;ticket_search.tmpl&quot; HTML file, we would have something like this:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Search Engine&lt;/title&gt;
      &lt;tmpl_var js-head&gt;
    &lt;/head&gt;
    &lt;body bgcolor=&quot;white&quot;&gt;
    &lt;center&gt;
    &lt;p&gt;
    Please enter a term to search the ticket database.
    &lt;p&gt;
    &lt;tmpl_var form-start&gt;
    Search by &lt;tmpl_var field-type&gt; for &lt;tmpl_var field-string&gt;
    &lt;tmpl_var form-submit&gt;
    &lt;p&gt;
    Status: &lt;tmpl_var field-status&gt;
    &lt;p&gt;
    Category: &lt;tmpl_var field-category&gt;
    &lt;p&gt;
    &lt;/form&gt;
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>That's all you need for a sticky search form with the above HTML layout. Notice that you can change the HTML layout as much as you want without having to touch your CGI code.</p> <h3>Ex4: user_info.cgi</h3>
<p>This script grabs the user's information out of a database and lets them update it dynamically. The DBI information is provided as an example, your mileage may vary:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::FormBuilder;
    use DBI;
    use DBD::Oracle
    my $dbh = DBI-&gt;connect('dbi:Oracle:db', 'user', 'pass');
    # We create a new form. Note we've specified very little,
    # since we're getting all our values from our database.
    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; [qw(username password confirm_password
                                  first_name last_name email)]
               );
    # Now get the value of the username from our app
    my $user = $form-&gt;cgi_param('user');
    my $sth = $dbh-&gt;prepare(&quot;select * from user_info where user = '$user'&quot;);
    $sth-&gt;execute;
    my $default_hashref = $sth-&gt;fetchrow_hashref;
    # Render our form with the defaults we got in our hashref
    print $form-&gt;render(values =&gt; $default_hashref,
                        title  =&gt; &quot;User information for '$user'&quot;,
                        header =&gt; 1);
</pre> <h3>Ex5: add_part.cgi</h3>
<p>This presents a screen for users to add parts to an inventory database. Notice how it makes use of the &quot;sticky&quot; option. If there's an error, then the form is presented with sticky values so that the user can correct them and resubmit. If the submission is ok, though, then the form is presented without sticky values so that the user can enter the next part.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(
                    method =&gt; 'post',
                    fields =&gt; [qw(sn pn model qty comments)],
                    labels =&gt; {
                        sn =&gt; 'Serial Number',
                        pn =&gt; 'Part Number'
                    },
                    sticky =&gt; 0,
                    header =&gt; 1,
                    required =&gt; [qw(sn pn model qty)],
                    validate =&gt; {
                         sn  =&gt; '/^[PL]\d{2}-\d{4}-\d{4}$/',
                         pn  =&gt; '/^[AQM]\d{2}-\d{4}$/',
                         qty =&gt; 'INT'
                    },
                    font =&gt; 'arial,helvetica'
               );
    # shrink the qty field for prettiness, lengthen model
    $form-&gt;field(name =&gt; 'qty',   size =&gt; 4);
    $form-&gt;field(name =&gt; 'model', size =&gt; 60);
    if ($form-&gt;submitted) {
        if ($form-&gt;validate) {
            # Add part to database
        } else {
            # Invalid; show form and allow corrections
            print $form-&gt;render(sticky =&gt; 1);
            exit;
        }
    }
    # Print form for next part addition.
    print $form-&gt;render;
</pre>
<p>With the exception of the database code, that's the whole application.</p> <h3>Ex6: Session Management</h3>
<p>This creates a session via &quot;CGI::Session&quot;, and ties it in with <b>FormBuilder</b>:</p>

<pre>    #!/usr/bin/perl
    use CGI::Session;
    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(fields =&gt; \@fields);
    # Initialize session
    my $session = CGI::Session-&gt;new('driver:File',
                                    $form-&gt;sessionid,
                                    { Directory=&gt;'/tmp' });
    if ($form-&gt;submitted &amp;&amp; $form-&gt;validate) {
        # Automatically save all parameters
        $session-&gt;save_param($form);
    }
    # Ensure we have the right sessionid (might be new)
    $form-&gt;sessionid($session-&gt;id);
    print $form-&gt;render;
</pre>
<p>Yes, it's pretty much that easy. See CGI::FormBuilder::Multi for how to tie this into a multi-page form.</p> <h2>FREQUENTLY ASKED QUESTIONS (FAQ)</h2>
<p>There are a couple questions and subtle traps that seem to poke people on a regular basis. Here are some hints.</p> <h3>I'm confused. Why doesn't this work like CGI.pm?</h3>
<p>If you're used to &quot;CGI.pm&quot;, you have to do a little bit of a brain shift when working with this module.</p>
<p><b>FormBuilder</b> is designed to address fields as <i>abstract entities</i>. That is, you don't create a &quot;checkbox&quot; or &quot;radio group&quot; per se. Instead, you create a field for the data you want to collect. The HTML representation is just one property of this field.</p>
<p>So, if you want a single-option checkbox, simply say something like this:</p>

<pre>    $form-&gt;field(name    =&gt; 'join_mailing_list',
                 options =&gt; ['Yes']);
</pre>
<p>If you want it to be checked by default, you add the &quot;value&quot; arg:</p>

<pre>    $form-&gt;field(name    =&gt; 'join_mailing_list',
                 options =&gt; ['Yes'],
                 value   =&gt; 'Yes');
</pre>
<p>You see, you're creating a field that has one possible option: &quot;Yes&quot;. Then, you're saying its current value is, in fact, &quot;Yes&quot;. This will result in <b>FormBuilder</b> creating a single-option field (which is a checkbox by default) and selecting the requested value (meaning that the box will be checked).</p>
<p>If you want multiple values, then all you have to do is specify multiple options:</p>

<pre>    $form-&gt;field(name    =&gt; 'join_mailing_list',
                 options =&gt; ['Yes', 'No'],
                 value   =&gt; 'Yes');
</pre>
<p>Now you'll get a radio group, and &quot;Yes&quot; will be selected for you! By viewing fields as data entities (instead of HTML tags) you get much more flexibility and less code maintenance. If you want to be able to accept multiple values, simply use the &quot;multiple&quot; arg:</p>

<pre>    $form-&gt;field(name     =&gt; 'favorite_colors',
                 options  =&gt; [qw(red green blue)],
                 multiple =&gt; 1);
</pre>
<p>In all of these examples, to get the data back you just use the field() method:</p>

<pre>    my @colors = $form-&gt;field('favorite_colors');
</pre>
<p>And the rest is taken care of for you.</p> <h3>How do I make a multi-screen/multi-mode form?</h3>
<p>This is easily doable, but you have to remember a couple things. Most importantly, that <b>FormBuilder</b> only knows about those fields you've told it about. So, let's assume that you're going to use a special parameter called &quot;mode&quot; to control the mode of your application so that you can call it like this:</p>

<pre>    myapp.cgi?mode=list&amp;...
    myapp.cgi?mode=edit&amp;...
    myapp.cgi?mode=remove&amp;...
</pre>
<p>And so on. You need to do two things. First, you need the &quot;keepextras&quot; option:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(..., keepextras =&gt; 1);
</pre>
<p>This will maintain the &quot;mode&quot; field as a hidden field across requests automatically. Second, you need to realize that since the &quot;mode&quot; is not a defined field, you have to get it via the cgi_param() method:</p>

<pre>    my $mode = $form-&gt;cgi_param('mode');
</pre>
<p>This will allow you to build a large multiscreen application easily, even integrating it with modules like &quot;CGI::Application&quot; if you want.</p>
<p>You can also do this by simply defining &quot;mode&quot; as a field in your &quot;fields&quot; declaration. The reason this is discouraged is because when iterating over your fields you'll get &quot;mode&quot;, which you likely don't want (since it's not &quot;real&quot; data).</p> <h3>Why won't CGI::FormBuilder work with post requests?</h3>
<p>It will, but chances are you're probably doing something like this:</p>

<pre>    use CGI qw(:standard);
    use CGI::FormBuilder;
    # Our &quot;mode&quot; parameter determines what we do
    my $mode = param('mode');
    # Change our form based on our mode
    if ($mode eq 'view') {
        my $form = CGI::FormBuilder-&gt;new(
                        method =&gt; 'post',
                        fields =&gt; [qw(...)],
                   );
    } elsif ($mode eq 'edit') {
        my $form = CGI::FormBuilder-&gt;new(
                        method =&gt; 'post',
                        fields =&gt; [qw(...)],
                   );
    }
</pre>
<p>The problem is this: Once you read a &quot;post&quot; request, it's gone forever. In the above code, what you're doing is having &quot;CGI.pm&quot; read the &quot;post&quot; request (on the first call of param()).</p>
<p>Luckily, there is an easy solution. First, you need to modify your code to use the OO form of &quot;CGI.pm&quot;. Then, simply specify the &quot;CGI&quot; object you create to the &quot;params&quot; option of <b>FormBuilder</b>:</p>

<pre>    use CGI;
    use CGI::FormBuilder;
    my $cgi = CGI-&gt;new;
    # Our &quot;mode&quot; parameter determines what we do
    my $mode = $cgi-&gt;param('mode');
    # Change our form based on our mode
    # Note: since it is post, must specify the 'params' option
    if ($mode eq 'view') {
        my $form = CGI::FormBuilder-&gt;new(
                        method =&gt; 'post',
                        fields =&gt; [qw(...)],
                        params =&gt; $cgi      # get CGI params
                   );
    } elsif ($mode eq 'edit') {
        my $form = CGI::FormBuilder-&gt;new(
                        method =&gt; 'post',
                        fields =&gt; [qw(...)],
                        params =&gt; $cgi      # get CGI params
                   );
    }
</pre>
<p>Or, since <b>FormBuilder</b> gives you a cgi_param() function, you could also modify your code so you use <b>FormBuilder</b> exclusively, as in the previous question.</p> <h3>How can I change option XXX based on a conditional?</h3>
<p>To change an option, simply use its accessor at any time:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    method =&gt; 'post',
                    fields =&gt; [qw(name email phone)]
               );
    my $mode = $form-&gt;cgi_param('mode');
    if ($mode eq 'add') {
        $form-&gt;title('Add a new entry');
    } elsif ($mode eq 'edit') {
        $form-&gt;title('Edit existing entry');
        # do something to select existing values
        my %values = select_values();
        $form-&gt;values(\%values);
    }
    print $form-&gt;render;
</pre>
<p>Using the accessors makes permanent changes to your object, so be aware that if you want to reset something to its original value later, you'll have to first save it and then reset it:</p>

<pre>    my $style = $form-&gt;stylesheet;
    $form-&gt;stylesheet(0);       # turn off
    $form-&gt;stylesheet($style);  # original setting
</pre>
<p>You can also specify options to render(), although using the accessors is the preferred way.</p> <h3>How do I manually override the value of a field?</h3>
<p>You must specify the &quot;force&quot; option:</p>

<pre>    $form-&gt;field(name  =&gt; 'name_of_field',
                 value =&gt; $value,
                 force =&gt; 1);
</pre>
<p>If you don't specify &quot;force&quot;, then the CGI value will always win. This is because of the stateless nature of the CGI protocol.</p> <h3>How do I make it so that the values aren't shown in the form?</h3>
<p>Turn off sticky:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(... sticky =&gt; 0);
</pre>
<p>By turning off the &quot;sticky&quot; option, you will still be able to access the values, but they won't show up in the form.</p> <h3>I can't get &quot;validate&quot; to accept my regular expressions!</h3>
<p>You're probably not specifying them within single quotes. See the section on &quot;validate&quot; above.</p> <h3>Can FormBuilder handle file uploads?</h3>
<p>It sure can, and it's really easy too. Just change the &quot;enctype&quot; as an option to new():</p>

<pre>    use CGI::FormBuilder;
    my $form = CGI::FormBuilder-&gt;new(
                    enctype =&gt; 'multipart/form-data',
                    method  =&gt; 'post',
                    fields  =&gt; [qw(filename)]
               );
    $form-&gt;field(name =&gt; 'filename', type =&gt; 'file');
</pre>
<p>And then get to your file the same way as &quot;CGI.pm&quot;:</p>

<pre>    if ($form-&gt;submitted) {
        my $file = $form-&gt;field('filename');
        # save contents in file, etc ...
        open F, &quot;&gt;$dir/$file&quot; or die $!;
        while (&lt;$file&gt;) {
            print F;
        }
        close F;
        print $form-&gt;confirm(header =&gt; 1);
    } else {
        print $form-&gt;render(header =&gt; 1);
    }
</pre>
<p>In fact, that's a whole file upload program right there.</p> <h2>REFERENCES</h2>
<p>This really doesn't belong here, but unfortunately many people are confused by references in Perl. Don't be - they're not that tricky. When you take a reference, you're basically turning something into a scalar value. Sort of. You have to do this if you want to pass arrays intact into functions in Perl 5.</p>
<p>A reference is taken by preceding the variable with a backslash (\). In our examples above, you saw something similar to this:</p>

<pre>    my @fields = ('name', 'email');   # same as = qw(name email)
    my $form = CGI::FormBuilder-&gt;new(fields =&gt; \@fields);
</pre>
<p>Here, &quot;\@fields&quot; is a reference. Specifically, it's an array reference, or &quot;arrayref&quot; for short.</p>
<p>Similarly, we can do the same thing with hashes:</p>

<pre>    my %validate = (
        name  =&gt; 'NAME';
        email =&gt; 'EMAIL',
    );
    my $form = CGI::FormBuilder-&gt;new( ... validate =&gt; \%validate);
</pre>
<p>Here, &quot;\%validate&quot; is a hash reference, or &quot;hashref&quot;.</p>
<p>Basically, if you don't understand references and are having trouble wrapping your brain around them, you can try this simple rule: Any time you're passing an array or hash into a function, you must precede it with a backslash. Usually that's true for CPAN modules.</p>
<p>Finally, there are two more types of references: anonymous arrayrefs and anonymous hashrefs. These are created with &quot;[]&quot; and &quot;{}&quot;, respectively. So, for our purposes there is no real difference between this code:</p>

<pre>    my @fields = qw(name email);
    my %validate = (name =&gt; 'NAME', email =&gt; 'EMAIL');
    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; \@fields,
                    validate =&gt; \%validate
               );
</pre>
<p>And this code:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields   =&gt; [ qw(name email) ],
                    validate =&gt; { name =&gt; 'NAME', email =&gt; 'EMAIL' }
               );
</pre>
<p>Except that the latter doesn't require that we first create @fields and %validate variables.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>FORMBUILDER_DEBUG</h3>
<p>This toggles the debug flag, so that you can control FormBuilder debugging globally. Helpful in mod_perl.</p> <h2>NOTES</h2>
<p>Parameters beginning with a leading underscore are reserved for future use by this module. Use at your own peril.</p>
<p>The field() method has the alias param() for compatibility with other modules, allowing you to pass a $form around just like a $cgi object.</p>
<p>The output of the HTML generated natively may change slightly from release to release. If you need precise control, use a template.</p>
<p>Every attempt has been made to make this module taint-safe (-T). However, due to the way tainting works, you may run into the message &quot;Insecure dependency&quot; or &quot;Insecure $ENV{PATH}&quot;. If so, make sure you are setting $ENV{PATH} at the top of your script.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module has really taken off, thanks to very useful input, bug reports, and encouraging feedback from a number of people, including:</p>

<pre>    Norton Allen
    Mark Belanger
    Peter Billam
    Brad Bowman
    Jonathan Buhacoff
    Godfrey Carnegie
    Jakob Curdes
    Laurent Dami
    Bob Egert
    Peter Eichman
    Adam Foxson
    Jorge Gonzalez
    Florian Helmberger
    Mark Hedges
    Mark Houliston
    Victor Igumnov
    Robert James Kaes
    Dimitry Kharitonov
    Randy Kobes
    William Large
    Kevin Lubic
    Robert Mathews
    Mehryar
    Klaas Naajikens
    Koos Pol
    Shawn Poulson
    Victor Porton
    Dan Collis Puro
    Wolfgang Radke
    David Siegal
    Stephan Springl
    Ryan Tate
    John Theus
    Remi Turboult
    Andy Wardley
    Raphael Wegmann
    Emanuele Zeppieri
</pre>
<p>Thanks!</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder::Template, CGI::FormBuilder::Messages, CGI::FormBuilder::Multi, CGI::FormBuilder::Source::File, CGI::FormBuilder::Field, CGI::FormBuilder::Util, CGI::FormBuilder::Util, HTML::Template, Text::Template CGI::FastTemplate</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>Nate Wiger is the original author; he kindly passed maintainership over to David Precious (&quot;BIGPRESH&quot;) in 2016.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
