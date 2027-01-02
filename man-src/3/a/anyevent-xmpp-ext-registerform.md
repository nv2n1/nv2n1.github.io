---
title: "AnyEvent::XMPP::Ext::RegisterForm(3)"
name: "anyevent-xmpp-ext-registerform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-registerform/"
description: "AnyEvent::XMPP::Ext::RegisterForm – Handle for in band registration"
---

<p>AnyEvent::XMPP::Ext::RegisterForm – Handle for in band registration</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::Connection-&gt;new (...);
   ...
   $con-&gt;do_in_band_register (sub {
      my ($form, $error) = @_;
      if ($error) { print "ERROR: ".$error-&gt;string."\n" }
      else {
         if ($form-&gt;type eq 'simple') {
            if ($form-&gt;has_field ('username') &amp;&amp; $form-&gt;has_field ('password')) {
               $form-&gt;set_field (
                  username =&gt; 'test',
                  password =&gt; 'qwerty',
               );
               $form-&gt;submit (sub {
                  my ($form, $error) = @_;
                  if ($error) { print "SUBMIT ERROR: ".$error-&gt;string."\n" }
                  else {
                     print "Successfully registered as ".$form-&gt;field ('username')."\n"
                  }
               });
            } else {
               print "Couldn't fill out the form: " . $form-&gt;field ('instructions') ."\n";
            }
         } elsif ($form-&gt;type eq 'data_form' {
            my $dform = $form-&gt;data_form;
            ... fill out the form $dform (of type AnyEvent::XMPP::DataForm) ...
            $form-&gt;submit_data_form ($dform, sub {
               my ($form, $error) = @_;
               if ($error) { print "DATA FORM SUBMIT ERROR: ".$error-&gt;string."\n" }
               else {
                  print "Successfully registered as ".$form-&gt;field ('username')."\n"
               }
            })
         }
      }
   });</code></pre><h2>DESCRIPTION</h2>
<p>This module represents an in band registration form which can be filled out and submitted.</p>
<p>You can get an instance of this class only by requesting it from a AnyEvent::XMPP::Connection by calling the &quot;request_inband_register_form&quot; method.</p>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Usually the constructor takes no arguments except when you want to construct an answer form, then you call the constructor like this: <p>If you have legacy form fields as a hash ref in $filled_legacy_form:</p>  <pre>   AnyEvent::XMPP::Ext::RegisterForm (
      legacy_form =&gt; $filled_legacy_form,
      answered =&gt; 1
   );
    </pre> <p>If you have a data form in $answer_data_form:</p>  <pre>   AnyEvent::XMPP::Ext::RegisterForm (
      legacy_form =&gt; $answer_data_form,
      answered =&gt; 1
   );
    </pre> </dd> 
<dt><b>try_fillout_registration ($username, </b><b>$password</b><b>)</b></dt> 
<dd>This method tries to fill out a form which was received from the other end. It enters the username and password and returns a new AnyEvent::XMPP::Ext::RegisterForm object which is the answer form. <p><b>NOTE:</b> This function is just a heuristic to fill out a form for automatic registration, but it might fail if the forms are more complex and have required fields that we don't know.</p> <p>Registration without user interaction is theoretically not possible because forms can be different from server to server and require different information. Please also have a look at XEP-0077.</p> <p>Note that if the form is more complicated this method will not work and it's not guranteed that the registration will be successful.</p> <p>Calling this method on a answer form (where &quot;is_answer_form&quot; returns true) will have an undefined result.</p> </dd> 
<dt><b>is_answer_form</b></dt> 
<dd>This method will return a true value if this form was returned by eg. &quot;try_fillout_registration&quot; or generally represents an answer form.</dd> 
<dt><b>is_already_registered</b></dt> 
<dd>This method returns true if the received form were just the current registration data. Basically this method returns true when you are already registered to the server.</dd> 
<dt><b>get_legacy_form_fields</b></dt> 
<dd>This method returns a hash with the keys being the fields of the legacy form as described in the XML scheme of XEP-0077. <p>If the form contained just nodes the keys will have undef as value.</p> <p>If the form contained also register information, in case &quot;is_already_registered&quot; returns a true value, the values will contain the strings for the fields.</p> </dd> 
<dt><b>get_data_form</b></dt> 
<dd>This method returns the AnyEvent::XMPP::Ext::DataForm that came with the registration response. If no data form was provided by the server this method returns undef.</dd> 
<dt><b>get_oob</b></dt> 
<dd>This method returns a hash like the one returned from the function &quot;url_from_node&quot; in AnyEvent::XMPP::Ext::OOB. It contains the out of band data for this registration form.</dd> 
<dt><b>answer_form_to_simxml</b></dt> 
<dd>This method returns a list of &quot;simxml&quot; nodes.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
