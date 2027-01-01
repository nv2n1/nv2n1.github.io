---

title: "slimlock(1)"
name: "slimlock"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slimlock/"
description: "slimlock – Unholy Screen Locker"
---

<p><b>slimlock</b> - Unholy Screen Locker <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>slimlock [-v]</code></pre><h2>DESCRIPTION</h2>
<p>The Frankenstein's monster of screen lockers. Grafting SLiM and slock together leads to blood, tears, and locked screens.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-v</b></b></dt> 
<dd>display version information</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Slimlock reads the same configuration files you use for SLiM. It looks in <i>CFGDIR/slim.conf</i> and <i>CFGDIR/slimlock.conf</i>, where <i>CFGDIR</i> is defined when built - usually <i>/etc</i>. The options that are read from slim.conf are hidecursor, current_theme, background_color and background_style, screenshot_cmd, and welcome_msg. See the SLiM docs for more information.</p>
<p>slimlock.conf contains the following settings:</p>

<dl> 
<dt><b>dpms_standby_timeout</b></dt> 
<dd>number of seconds of inactivity before the screen blanks. <b>Default: </b><i>60</i></dd> 
<dt><b>dpms_off_timeout</b></dt> 
<dd>number of seconds of inactivity before the screen is turned off. <b>Default: </b><i>600</i></dd> 
<dt><b>wrong_passwd_timeout</b></dt> 
<dd>delay in seconds after an incorrect password is entered. <b>Default: </b><i>2</i></dd> 
<dt><b>passwd_feedback_msg</b></dt> 
<dd>message to display after a failed authentication attempt. <b>Default: </b><i>Authentication failed</i></dd> 
<dt><b>passwd_feedback_capslock</b></dt> 
<dd>message to display after a failed authentication attempt if the CapsLock is on. <b>Default: </b><i>Authentication failed (CapsLock is on)</i></dd> 
<dt><b>show_username</b></dt> 
<dd>1 to show username on themes with single input field; 0 to disable. <b>Default: </b><i>1</i></dd> 
<dt><b>show_welcome_msg</b></dt> 
<dd>1 to show SLiM's welcome message; 0 to disable. <b>Default: </b><i>0</i></dd> 
<dt><b>tty_lock</b></dt> 
<dd>1 to disallow virtual terminals switching; 0 to allow. <b>Default: </b><i>1</i></dd> 
<dt><b>bell</b></dt> 
<dd>1 to enable the bell on authentication failure; 0 to disable. <b>Default: </b><i>1</i></dd>
</dl> <h2>BUGS</h2>
<p>Where the theme defines a welcome message or password prompt, <b>slimlock</b> displays them in the wrong place.</p>
<p>Using the same theme as <b>slim</b> assumes the theme is appropriate. Most of the themes out there (including our defaults) put the word &quot;Login&quot; on the panel, which isn't quite right for a screen lock.</p>
<p>To alleviate both of these, you can specify a different theme in <i>CFGDIR/slimlock.conf</i>, which will override the setting in <i>CFGDIR/slim.conf</i>, but you still need to find (or create) a suitable lock theme.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-slim/">slim</a></b>(1)</p>
