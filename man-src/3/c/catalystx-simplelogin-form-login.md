---
title: "CatalystX::SimpleLogin::Form::Login(3)"
name: "catalystx-simplelogin-form-login"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-simplelogin-form-login/"
description: "CatalystX::SimpleLogin::Form::Login – validation for the login form"
---

<p>CatalystX::SimpleLogin::Form::Login – validation for the login form</p> <h2>DESCRIPTION</h2>
<p>A HTML::FormHandler form for the login form.</p> <h2>FIELDS</h2>
<dl> 
<dt>username</dt> 
 
<dt>password</dt> 
 
<dt>remember</dt> 
 
<dt>submit</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>validate</dt> 
 
<dt>add_auth_errors</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>CatalystX::SimpleLogin::Controller::Login</dt> 

</dl> <h2>CUSTOMIZATION</h2>
<p>By default, the params passed to <b>authenticate()</b> are 'username' and 'password'. If you need to use different names, then you'll need to set the correct value(s) via login_form_args in the configuration. The keys are 'authenticate_username_field_name' and/or 'authenticate_password_field_name'.</p>

<pre>    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            login_form_args =&gt; {
               authenticate_username_field_name =&gt; 'name',
               authenticate_password_field_name =&gt; 'password2',
            },
        },
    );
</pre>
<p>You can also change the way that the form is displayed by setting attributes. In MyApp.pm:</p>

<pre>    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            login_form_args =&gt; {
               login_error_message =&gt; 'Login failed',
               field_list =&gt; [
                   '+submit' =&gt; { value =&gt; 'Login' },
               ]
            }
        },
    );
</pre>
<p>Additional fields can be added:</p>

<pre>   field_list =&gt; [
       'foo' =&gt; ( type =&gt; 'MyField' ),
       'bar' =&gt; { type =&gt; 'Text' },
   ]
</pre>
<p>Additional arguments to the authenticate call can be added: If your user table has a column &quot;status&quot; and you want only those with &quot;status = 'active'&quot;to be able to log .in</p>

<pre>    __PACKAGE__-&gt;config(
        'Controller::Login' =&gt; {
            login_form_args =&gt; { 
                authenticate_args =&gt; { status =&gt; 1 },
            },
        },
    };
</pre> <h2>AUTHORS</h2>
<p>See CatalystX::SimpleLogin for authors.</p> <h2>LICENSE</h2>
<p>See CatalystX::SimpleLogin for license.</p>
