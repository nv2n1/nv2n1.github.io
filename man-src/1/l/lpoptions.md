---

title: "lpoptions(1)"
name: "lpoptions"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpoptions/"
description: "lpoptions – display or set printer options and defaults"
---

<p>lpoptions – display or set printer options and defaults</p> <h2>SYNOPSIS</h2>
<pre><code>lpoptions [ -h server[:port] ]
    [ -E ] -d destination[/instance] [
    -l ]
  
  lpoptions [ -h server[:port] ] [ -E
    ] [ -p destination[/instance] ] -o
    option[=value] ...
  
  lpoptions [ -h server[:port] ] [ -E
    ] [ -p destination[/instance] ] -r
    option
  
  lpoptions [ -h server[:port] ] [ -E
    ] -x destination[/instance]</code></pre><h2>DESCRIPTION</h2>
<p><b>lpoptions</b> displays or sets printer options and defaults. If no printer is specified using the <i>-p</i> option, the default printer is used as described in <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1).</p>
<p>If no <i>-l</i>, <i>-o</i>, or <i>-r</i> options are specified, the current options are reported on the standard output.</p>
<p>Options set with the <b>lpoptions</b> command are used by the <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1) and <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1) commands when submitting jobs.</p>
<p>When run by the root user, <b>lpoptions</b> gets and sets default options and instances for all users in the <i>/etc/cups/lpoptions</i> file. Otherwise, the per-user defaults are managed in the <i>~/.cups/lpoptions</i> file.</p> <h2>OPTIONS</h2>
<p><b>lpoptions</b> supports the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Enables encryption when communicating with the CUPS server.</dd> 
<dt><b>-d </b><i>destination</i>[<b>/</b><i>instance</i>]</dt> 
<dd>Sets the user default printer to <i>destination</i>. If <i>instance</i> is supplied then that particular instance is used. This option overrides the system default printer for the current user.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Uses an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the printer specific options and their current settings.</dd> 
<dt><b>-o </b><i>option</i>[<b>=</b><i>value</i>]</dt> 
<dd>Specifies a new option for the named destination.</dd> 
<dt><b>-p </b><i>destination</i>[<b>/</b><i>instance</i>]</dt> 
<dd>Sets the destination and instance, if specified, for any options that follow. If the named instance does not exist then it is created. Destinations can only be created using the <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8) program.</dd> 
<dt><b>-r </b><i>option</i></dt> 
<dd>Removes the specified option from the named destination.</dd> 
<dt><b>-x </b><i>destination</i>[<b>/</b><i>instance</i>]</dt> 
<dd>Removes the options for the named destination and instance, if specified. If the named instance does not exist then this does nothing. Destinations can only be removed using the <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8) command.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.cups/lpoptions</i> - user defaults and instances created by non-root users. <br/> <i>/etc/cups/lpoptions</i> - system-wide defaults and instances created by the root user.</p> <h2>CONFORMING TO</h2>
<p>The <b>lpoptions</b> command is unique to CUPS.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cancel/">cancel</a></b>(1), <b><a href="/docs/linux/man/1-lp/">lp</a></b>(1), <b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1), <b><a href="/docs/linux/man/1-lprm/">lprm</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
