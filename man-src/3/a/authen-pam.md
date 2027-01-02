---
title: "Authen::PAM(3)"
name: "authen-pam"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-pam/"
description: "Authen::PAM – Perl interface to PAM library"
---

<p>Authen::PAM – Perl interface to PAM library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::PAM;
  $res = pam_start($service_name, $pamh);
  $res = pam_start($service_name, $user, $pamh);
  $res = pam_start($service_name, $user, \&amp;my_conv_func, $pamh);
  $res = pam_end($pamh, $pam_status);
  $res = pam_authenticate($pamh, $flags);
  $res = pam_setcred($pamh, $flags);
  $res = pam_acct_mgmt($pamh, $flags);
  $res = pam_open_session($pamh, $flags);
  $res = pam_close_session($pamh, $flags);
  $res = pam_chauthtok($pamh, $flags);
  $error_str = pam_strerror($pamh, $errnum);
  $res = pam_set_item($pamh, $item_type, $item);
  $res = pam_get_item($pamh, $item_type, $item);
  if (HAVE_PAM_ENV_FUNCTIONS()) {
      $res = pam_putenv($pamh, $name_value);
      $val = pam_getenv($pamh, $name);
      %env = pam_getenvlist($pamh);
  }
  if (HAVE_PAM_FAIL_DELAY()) {
      $res = pam_fail_delay($pamh, $musec_delay);
      $res = pam_set_item($pamh, PAM_FAIL_DELAY(), \&amp;my_fail_delay_func);
  }</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Authen::PAM</i> module provides a Perl interface to the <i>PAM</i> library. The only difference with the standard PAM interface is that instead of passing a pam_conv struct which has an additional context parameter appdata_ptr, you must only give an address to a conversation function written in Perl (see below).</p>
<p>If you want to pass a NULL pointer as a value of the $user in pam_start use undef or the two-argument version. Both in the two and the three-argument versions of pam_start a default conversation function is used (Authen::PAM::pam_default_conv).</p>
<p>The $flags argument is optional for all functions which use it except for pam_setcred. The $pam_status argument is also optional for pam_end function. Both of these arguments will be set to 0 if not given.</p>
<p>The names of some constants from the PAM library have changed over the time. You can use any of the known names for a given constant although it is advisable to use the latest one.</p>
<p>When this module supports some of the additional features of the PAM library (e.g. pam_fail_delay) then the corresponding HAVE_PAM_XXX constant will have a value 1 otherwise it will return 0.</p>
<p>For compatibility with older PAM libraries I have added the constant HAVE_PAM_ENV_FUNCTIONS which is true if your PAM library has the functions for handling environment variables (pam_putenv, pam_getenv, pam_getenvlist).</p> <h3>Object Oriented Style</h3>
<p>If you prefer to use an object oriented style for accessing the PAM library here is the interface:</p>

<pre>  use Authen::PAM qw(:constants);
  $pamh = new Authen::PAM($service_name);
  $pamh = new Authen::PAM($service_name, $user);
  $pamh = new Authen::PAM($service_name, $user, \&amp;my_conv_func);
  ref($pamh) || die &quot;Error code $pamh during PAM init!&quot;;
  $res = $pamh-&gt;pam_authenticate($flags);
  $res = $pamh-&gt;pam_setcred($flags);
  $res = $pamh-&gt;pam_acct_mgmt($flags);
  $res = $pamh-&gt;pam_open_session($flags);
  $res = $pamh-&gt;pam_close_session($flags);
  $res = $pamh-&gt;pam_chauthtok($flags);
  $error_str = $pamh-&gt;pam_strerror($errnum);
  $res = $pamh-&gt;pam_set_item($item_type, $item);
  $res = $pamh-&gt;pam_get_item($item_type, $item);
  $res = $pamh-&gt;pam_putenv($name_value);
  $val = $pamh-&gt;pam_getenv($name);
  %env = $pamh-&gt;pam_getenvlist;
</pre>
<p>The constructor new will call the pam_start function and if successfull will return an object reference. Otherwise the $pamh will contain the error number returned by pam_start. The pam_end function will be called automatically when the object is no longer referenced.</p> <h3>Examples</h3>
<p>Here is an example of using PAM for changing the password of the current user:</p>

<pre>  use Authen::PAM;
  $login_name = getpwuid($&lt;);
  pam_start(&quot;passwd&quot;, $login_name, $pamh);
  pam_chauthtok($pamh);
  pam_end($pamh);
</pre>
<p>or the same thing but using OO style:</p>

<pre>  $pamh = new Authen::PAM(&quot;passwd&quot;, $login_name);
  $pamh-&gt;pam_chauthtok;
  $pamh = 0;  # Force perl to call the destructor for the $pamh
</pre> <h3>Conversation function format</h3>
<p>When starting the PAM the user must supply a conversation function. It is used for interaction between the PAM modules and the user. The argument of the function is a list of pairs ($msg_type, $msg) and it must return a list with the same number of pairs ($resp_retcode, $resp) with replies to the input messages. For now the $resp_retcode is not used and must be always set to 0. In addition the user must append to the end of the resulting list the return code of the conversation function (usually PAM_SUCCESS). If you want to abort the conversation function for some reason then just return an error code, normally PAM_CONV_ERR.</p>
<p>Here is a sample form of the PAM conversation function:</p>

<pre>  sub my_conv_func {
      my @res;
      while ( @_ ) {
          my $msg_type = shift;
          my $msg = shift;
          print $msg;
         # switch ($msg_type) { obtain value for $ans; }
         push @res, (0,$ans);
      }
      push @res, PAM_SUCCESS();
      return @res;
  }
</pre>
<p>More examples can be found in the Authen::PAM:FAQ.</p> <h2>COMPATIBILITY</h2>
<p>The following constant names: PAM_AUTHTOKEN_REQD, PAM_CRED_ESTABLISH, PAM_CRED_DELETE, PAM_CRED_REINITIALIZE, PAM_CRED_REFRESH are used by some older version of the Linux-PAM library and are not exported by default. If you really want them, load the module with</p>

<pre>  use Authen::PAM qw(:DEFAULT :old);
</pre>
<p>This module still does not support some of the new Linux-PAM functions such as pam_system_log.</p> <h2>SEE ALSO</h2>
<p>PAM Application developer's Manual, Authen::PAM::FAQ</p> <h2>AUTHOR</h2>
<p>Nikolay Pelov &lt;NIKIP at cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2005 Nikolay Pelov. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
