---
title: "WWW::Mechanize::FormFiller(3)"
name: "www-mechanize-formfiller"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller/"
description: "WWW::Mechanize::FormFiller – framework to automate HTML forms"
---

<p>WWW::Mechanize::FormFiller – framework to automate HTML forms</p> <h2>SYNOPSIS</h2>
<p>Form fields can be specified by name or by a regular expression. A field specified by name takes precedence over a matching regular expression.</p><p>You are not limited to fixed form values - callbacks and interactive editing are also already provided :</p><pre><code>  # Create a form filler that asks us for the password
  # Normally, the HTML would come from a LWP::UserAgent request
  my $html = "&lt;html&gt;&lt;body&gt;&lt;form name='f' action='/login.asp'&gt;
    &lt;input type='text' name='login'&gt;
    &lt;input type='password' name='password' &gt;
    &lt;input type='submit' name=Login value='Log in'&gt;
    &lt;input type='hidden' name='session' value='0xDEADBEEF' /&gt;
  &lt;/form&gt;&lt;/body&gt;&lt;/html&gt;";
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  my $form = HTML::Form-&gt;parse($html,"http://www.fbi.gov/super/secret/");
  $f-&gt;add_filler( password =&gt; Interactive =&gt; []);
  $f-&gt;fill_form($form);
  my $request = $form-&gt;click("Login");
  # Now we have a complete HTTP request, which we can hand off to
  # LWP::UserAgent or (preferrably) WWW::Mechanize
  print $request-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>The module is intended as a simple way to fill out HTML forms from a set of predetermined values. You set up the form filler with value elements, retrieve the HTML form, and let the form filler loose on that form.</p>
<p>There are value classes provided for many tasks - fixed values, values to be queried interactively from the user, values taken randomly from a list of values and values specified through a callback to some Perl code.</p>
<dl> 
<dt>new %ARGS</dt> 
<dd>Creates a new instance. The %ARGS hash has two possible keys : &quot;default&quot;, whose value should be an array reference consisting of the name of a &quot;WWW::Mechanize::FormFiller::Value&quot; subclass and the optional constructor values. &quot;values&quot; must be an array reference, which contains array and &quot;Files&quot;, which takes an array reference to the filenames to watch. <p>Example :</p> </dd> 
<dt>add_filler NAME, CLASS, @ARGS</dt> 
<dd>Adds a new value to the list of filled fields. &quot;NAME&quot; is the name of the form field, &quot;CLASS&quot; is the name of the class in the &quot;WWW::Mechanize::FormFiller::Value&quot; namespace - it must live below there ! @ARGS is an optional array reference to the parameters that the subclass constructor takes.</dd> 
<dt>add_value NAME, VALUE</dt> 
<dd>Adds a new WWW::Mechanize::FormFiller::Value subclass to the list of filled fields. &quot;NAME&quot; is the name of the form field, &quot;VALUE&quot; is an object that responds to the interface of &quot;WWW::Mechanize::FormFiller::Value&quot;.</dd> 
<dt>fill_form FORM</dt> 
<dd>Sets the field values in FORM to the values returned by the &quot;WWW::Mechanize::FormFiller::Value&quot; elements. FORM should be of type HTML::Forms or respond to the same interface.</dd> 
<dt>fillout @ARGS</dt> 
<dd>This is a very dwimmy routine that allows you to intuitively set up values and fill out a form, if needed. It works as both a constructor and a method. The parameters are decoded according to the following examples :  <pre>  $filler = WWW::Mechanize::FormFiller-&gt;new();
  $filler-&gt;fillout(
    # For the the simple case, assumed 'Fixed' class,
    name =&gt; 'Mark',
    # With an array reference, create and fill with the right kind of object.
    widget_id =&gt; [ 'Random', (1..5) ],
  );
    </pre>  <pre>  $filler = WWW::Mechanize::FormFiller-&gt;new();
  $filler-&gt;fillout(
    # If the first parameter isa HTML::Form, it is
    # filled out directly
    $form,
    name =&gt; 'Mark',
    motto =&gt; [ 'Random::Word', size =&gt; 5 ],
  );
    </pre>  <pre>  # This works as a direct constructor as well
  WWW::Mechanize::FormFiller-&gt;fillout(
    $form2,
    name =&gt; 'Mark',
    motto =&gt; [ 'Random::Word', size =&gt; 5 ],
  );
    </pre> </dd>
</dl> <h3>Value subclasses</h3>
<p>The following WWW::Mechanize::FormFiller::Value subclasses are currently distributed :</p>
<dl> 
<dt>WWW::Mechanize::FormFiller::Value::Callback</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Default</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Fixed</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Interactive</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Keep</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Random</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Random::Word</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Random::Chars</dt> 
 
<dt>WWW::Mechanize::FormFiller::Value::Random::Date</dt> 

</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h3>COPYRIGHT AND LICENSE</h3>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2002,2003 Max Maischein</p> <h2>AUTHOR</h2>
<p>Max Maischein, &lt;corion@cpan.org&gt;</p>
<p>Please contact me if you find bugs or otherwise improve the module. More tests are also very welcome !</p>
<p>Bug reports are best done via RT at https://rt.cpan.org</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize,WWW::Mechanize::Shell,WWW::Mechanize::FormFiller::Value</p>
