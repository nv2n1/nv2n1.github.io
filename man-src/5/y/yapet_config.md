---
title: "yapet_config(5)"
name: "yapet_config"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yapet_config/"
description: "yapet_config – format of a YAPET configuration file"
---

<p>yapet_config – format of a YAPET configuration file</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1) reads the configuration file <i>$HOME/.yapet</i> if it exists unless a different file is specified by using the <b>-r</b> option, see <b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1). Options given on the command line override options given in a configuration file.</p>
<p>The configuration file has the following syntax:</p>
 <pre>option=value</pre> <p>where <i>option</i> can be any of the following:</p>
<p><b>colors</b></p>
<p>(String) Set custom colors. See <b><a href="/docs/linux/man/5-yapet_colors/">yapet_colors</a></b>(5) for more information.</p>
<p><b>load</b></p>
<p>(String) The file to load upon start of <b>yapet</b>. Equivalent to providing a <i>filename</i> when invoking <b>yapet</b>. A <i>~</i> (tilde) sign as the first character of the pathname will be replaced by the home directory of the user running <b>yapet</b>.</p><p>Default: not set</p> <p><b>locktimeout</b></p>
<p>(Integer) A positive integer specifying the time of inactivity in seconds until the screen is locked. Equivalent to providing the <b>-t</b> option when invoking <b>yapet</b>.</p><p>Default: 600</p> <p><b>pwinputtimeout</b></p>
<p>(Integer) A positive integer specifying the time of inactivity in seconds until the password prompt for unlocking the screen will disappear.</p><p>Default: 60</p> <p><b>allowlockquit</b></p>
<p>(Boolean) A value of <i>true</i> allows the user to quit <b>yapet</b> from the locked screen (if no changes are pending).
<br/>
A value of <i>false</i> prevents the user from quitting <b>yapet</b> when the screen is locked.</p><p>Default: <i>true</i></p> <p><b>checkfsecurity</b></p>
<p>(Boolean) A value of <i>true</i> enables the verification of the file owner and permissions when loading a file.
<br/>
A value of <i>false</i> disables the verification of the file owner and permissions when loading a file. Equivalent to providing the <b>-S</b> (same as <i>true</i>) or <b>-s</b> (same as <i>false</i>) options when invoking <b>yapet</b>.</p><p>Default: <i>true</i></p> <p><b>pwgen_pwlen</b></p>
<p>(Integer) A positive integer greater than zero specifying the default password length used by the Password Generator Dialog.</p><p>Default: 15</p> <p><b>pwgen_letters</b></p>
<p>(Boolean) A value of <i>true</i> will preselect the <b>Letters</b> check box of the Password Generator Dialog.</p><p>Default: <i>true</i></p> <p><b>pwgen_digits</b></p>
<p>(Boolean) A value of <i>true</i> will preselect the <b>Digits</b> check box of the Password Generator Dialog.</p><p>Default: <i>true</i></p> <p><b>pwgen_punct</b></p>
<p>(Boolean) A value of <i>true</i> will preselect the <b>Punctuation</b> check box of the Password Generator Dialog.</p><p>Default: <i>true</i></p> <p><b>pwgen_special</b></p>
<p>(Boolean) A value of <i>true</i> will preselect the <b>Special</b> check box of the Password Generator Dialog.</p><p>Default: <i>true</i></p> <p><b>pwgen_other</b></p>
<p>(Boolean) A value of <i>true</i> will preselect <b>Other</b> check box of the Password Generator Dialog.</p><p>Default: <i>false</i></p> <p><b>argon2_memory</b></p>
<p>(Integer) Memory used by the Argon2 hash algorithm in KB.</p><p>Default: 262144</p> <p><b>argon2_parallelism</b></p>
<p>(Integer) Number of threads used by the Argon2 hash algorithm.</p><p>Default: 16</p> <p><b>argon2_iterations</b></p>
<p>(Integer) Number of iterations performed by the Argon2 hash algorithm.</p><p>Default: 5</p> <p>For Boolean values, <i>1</i>, <i>yes</i>, <i>true</i>, <i>enable</i>, and <i>enabled</i> denote true. <i>0</i>, <i>false</i>, <i>no</i>, <i>disable</i>, <i>disabled</i> denote false. Please note, Boolean values are case-sensitive.</p>
<p>The <b>argon2_</b>* options only take effect when creating a new file or changing the master password of an existing file.</p> <h2>EXAMPLES</h2> <h3>Example of an yapet configuration file</h3> <pre>load=/home/joe/passwords
locktimeout=300
checkfsecurity=0
pwgen_pwlen=8</pre> <p>In this example, the file <i>/home/joe/passwords</i> will be loaded upon invocation of <b>yapet</b>. The timeout until the screen is locked is set to 300 seconds. File permissions will not be verified.</p>
<p>The Password Generator Dialog will have preset the <b>Password Length</b> to 8 characters.</p> <h3>Example of an <b>yapet</b> configuration file</h3> <pre>locktimeout=150
checkfsecurity=yes
pwgen_other=enable</pre> <p>In this example, no file will be automatically loaded upon invocation of <b>yapet</b>. The timeout until the screen is locked is set to 150 seconds. File permissions and owner will be verified.</p>
<p>The Password Generator Dialog will have preset the <b>Other</b> check box checked.</p> <h3>Example 1 revisited</h3> <pre>load=~/passwords.pet
locktimeout=300
checkfsecurity=false
pwgen_pwlen=8</pre> <p>This example has the same effect as Example of an yapet configuration file. But instead of specifying the full path to the home directory, the <i>~</i> (tilde) sign is used, which is expanded to the home directory automatically. The <i>.pet</i> suffix can be specified, but if omitted it will be appended automatically.</p> <h2>FILES</h2>
<p><b></b><i>$HOME/.yapet</i><b></b><i></i></p>
<p>The per-user configuration file. If existing, options are read from this file but can be overridden by the command line options.
<br/>
Processing of this file can be disabled by invoking <b>yapet</b> with the <b>-i</b> option.</p> <h2>AUTHORS</h2>
<p>Rafael Ostertag <i></i> &lt;rafi@guengel.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1), <b><a href="/docs/linux/man/5-yapet_colors/">yapet_colors</a></b>(5)</p>
