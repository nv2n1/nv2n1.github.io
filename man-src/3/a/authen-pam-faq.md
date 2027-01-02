---
title: "Authen::PAM::FAQ(3)"
name: "authen-pam-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-pam-faq/"
description: "Authen::PAM::FAQ – Frequently-Asked Questions about Authen::PAM."
---

<p>Authen::PAM::FAQ – Frequently-Asked Questions about Authen::PAM.</p> <h2>SYNOPSIS</h2>
<pre><code>perldoc Authen::PAM::FAQ</code></pre><h2>VERSION</h2>
<p>This document is currently at version <i>0.05</i>, as of <i>May 4, 2005</i></p> <h2>DESCRIPTION</h2> <h3>1. Can I authenticate a user non interactively?</h3>
<p>Yes, you can although not in a very clean way. The PAM library has a mechanism, in a form of a conversation function, to send and receive text data from the user. For details of the format of the conversation function consult the Authen::PAM manual. This function receives a list of code/string pairs. There are two codes (PAM_TEXT_INFO and PAM_ERROR_MSG) for displaying the associated string to the user and two codes (PAM_ECHO_ON and PAM_ECHO_OFF) for getting input from the user. As you can see the codes are rather general and you can not be completely sure when you are asked for a user name and when for a password. However, the common practice is that PAM_ECHO_ON is used for a user name and PAM_ECHO_OFF is used for a password. So, what you can do is to write your own conversation function which ignores the PAM_TEXT_INFO and PAM_ERROR_MSG codes and returns the user name for the code PAM_ECHO_ON and the password for the code PAM_ECHO_OFF. If you pass the user name in the initialization function then usually you will not be asked for it. Here is a simple example how to do this:</p>

<pre>  use Authen::PAM;
  use POSIX qw(ttyname);
  $service = &quot;login&quot;;
  $username = &quot;foo&quot;;
  $password = &quot;bar&quot;;
  $tty_name = ttyname(fileno(STDIN));
  sub my_conv_func {
    my @res;
    while ( @_ ) {
        my $code = shift;
        my $msg = shift;
        my $ans = &quot;&quot;;
        $ans = $username if ($code == PAM_PROMPT_ECHO_ON() );
        $ans = $password if ($code == PAM_PROMPT_ECHO_OFF() );
        push @res, (PAM_SUCCESS(),$ans);
    }
    push @res, PAM_SUCCESS();
    return @res;
  }
  ref($pamh = new Authen::PAM($service, $username, \&amp;my_conv_func)) ||
         die &quot;Error code $pamh during PAM init!&quot;;
  $res = $pamh-&gt;pam_set_item(PAM_TTY(), $tty_name);
  $res = $pamh-&gt;pam_authenticate;
  print $pamh-&gt;pam_strerror($res),&quot;\n&quot; unless $res == PAM_SUCCESS();
</pre>
<p>The Authen::PAM module comes with a default conversation function which you can find in the file <i>PAM.pm</i>.</p> <h3>2. Can I change a password non interactively?</h3>
<p>All the discussion of the previous question also applies here. There is however one serious complication. When changing a password it is quite possible that the PAM library will send you at lest two PAM_ECHO_OFF prompts - one for the old password and one or two for the new one. Therefore, the first thing you should do is to see what sequence of prompts is produced by your service. Then the conversation function should include some state variable to distinguish the different prompts. Here is an example:</p>

<pre>  use Authen::PAM;
  $service = &quot;passwd&quot;;
  $username = &quot;foo&quot;;
  $oldpassword = &quot;old_pass&quot;;
  $newpassword = &quot;new_pass&quot;;
  sub my_conv_func {
    my @res;
    while ( @_ ) {
        my $code = shift;
        my $msg = shift;
        my $ans = &quot;&quot;;
        $ans = $username if ($code == PAM_PROMPT_ECHO_ON() );
        if ($code == PAM_PROMPT_ECHO_OFF() ) {
          $ans = $oldpassword if ($state == 0);
          $ans = $newpassword if ($state == 1);
          $ans = $newpassword if ($state == 2);
          $state++;
        }
        push @res, (PAM_SUCCESS(),$ans);
    }
    push @res, PAM_SUCCESS();
    return @res;
  }
  ref($pamh = new Authen::PAM($service, $username, \&amp;my_conv_func)) ||
         die &quot;Error code $pamh during PAM init!&quot;;
  $state = 0;
  $res = $pamh-&gt;pam_chauthtok;
  print $pamh-&gt;pam_strerror($res),&quot;\n&quot; unless $res == PAM_SUCCESS();
</pre>
<p>If you are running the script as root then most likely you will not be prompted for an old password. In this case you can simply return the new password at the ECHO_OFF prompt.</p>
<p>The $msg variable contains the text of the input prompt which you can use for additional test or for debugging purposes, e.g.</p>

<pre>  if ($code == PAM_PROMPT_ECHO_OFF() ) {
    if ($state&gt;=1 || $msg=~/new/i) { # are we asked for a new password
       $ans = $newpassword;
    } else {
       $ans = $oldpassword;
    }
    $state++;
  }
</pre> <h3>3. Why are the constants PAM_AUTHTOK and PAM_OLDAUTHTOK not available?</h3>
<p>The PAM_AUTHTOK and PAM_OLDAUTHTOK items can be used to pass authentication tokens (passwords) from one module to another. However, they are available only to PAM modules and not to PAM applicatinos. If you have a special setup in which you really need to preset the password from the application (e.g. using a radius server) then you can use the pam_set_authtok module available from &lt;http://www.uni-hohenheim.de/~schaefer/linux/pam/pam_set_authtok.html&gt;.</p> <h2>SEE ALSO</h2>
<p>Authen::PAM</p> <h2>AUTHOR</h2>
<p>Nikolay Pelov &lt;NIKIP at cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2005 Nikolay Pelov. All rights reserved. This file is part of the Authen::PAM library. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
