---
title: "AnyEvent::XMPP::Ext::Registration(3)"
name: "anyevent-xmpp-ext-registration"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-registration/"
description: "AnyEvent::XMPP::Ext::Registration – Handles all tasks of in band registration"
---

<p>AnyEvent::XMPP::Ext::Registration – Handles all tasks of in band registration</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::Connection-&gt;new (...);
   $con-&gt;reg_cb (stream_pre_authentication =&gt; sub {
      my ($con) = @_;
      my $reg = AnyEvent::XMPP::Ext::Registration-&gt;new (connection =&gt; $con);
      $reg-&gt;send_registration_request (sub {
         my ($reg, $form, $error) = @_;
         if ($error) {
            # error handling
         } else {
            my $af = $form-&gt;try_fillout_registration ("tester", "secret");
            $reg-&gt;submit_form ($af, sub {
               my ($reg, $ok, $error, $form) = @_;
               if ($ok) { # registered successfully!
                  $con-&gt;authenticate
               } else {   # error
                  if ($form) { # we got an alternative form!
                     # fill it out and submit it with C&lt;submit_form&gt; again
                  }
               }
            });
         }
      });
      0
   });</code></pre><h2>DESCRIPTION</h2>
<p>This module handles all tasks of in band registration that are possible and specified by XEP-0077. It's mainly a helper class that eases some tasks such as submitting and retrieving a form.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This is the constructor for a registration object.</dd>
</dl> <dl> 
<dt>connection</dt> 
<dd>This must be a AnyEvent::XMPP::Connection (or some other subclass of that) object. <p>This argument is required.</p> </dd>
</dl> 
<dl> 
<dt><b>send_registration_request ($cb)</b></dt> 
<dd>This method sends a register form request. $cb will be called when either the form arrived or an error occured. <p>The first argument of $cb is always $self. If the form arrived the second argument of $cb will be a AnyEvent::XMPP::Ext::RegisterForm object. If an error occured the second argument will be undef and the third argument will be a AnyEvent::XMPP::Error::Register object.</p> <p>For hints how AnyEvent::XMPP::Ext::RegisterForm should be filled out look in XEP-0077. Either you have legacy form fields, out of band data or a data form.</p> <p>See also try_fillout_registration in AnyEvent::XMPP::Ext::RegisterForm.</p> </dd> 
<dt><b>send_unregistration_request ($cb)</b></dt> 
<dd>This method sends an unregistration request. <p>For description of the semantics of the callback in $cb plase look in the description of the &quot;submit_form&quot; method below.</p> </dd> 
<dt><b>send_password_change_request ($username, </b><b>$password</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method sends a password change request for the user $username with the new password $password. <p>For description of the semantics of the callback in $cb plase look in the description of the &quot;submit_form&quot; method below.</p> </dd> 
<dt><b>submit_form ($form, </b><b>$cb</b><b>)</b></dt> 
<dd>This method submits the $form which should be of type AnyEvent::XMPP::Ext::RegisterForm and should be an answer form. <p>$con is the connection on which to send this form.</p> <p>$cb is the callback that will be called once the form has been submitted and either an error or success was received. The first argument to the callback will be the AnyEvent::XMPP::Ext::Registration object, the second will be a boolean value that is true when the form was successfully transmitted and everything is fine. If the second argument is false then the third argument is a AnyEvent::XMPP::Error::Register object. If the error contained a data form which is required to successfully make the request then the fourth argument will be a AnyEvent::XMPP::Ext::RegisterForm which you should fill out and send again with &quot;submit_form&quot;.</p> <p>For the semantics of such an error form see also XEP-0077.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
