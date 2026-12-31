---
title: "pam_pwquality(8)"
name: "pam_pwquality"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_pwquality/"
description: "pam_pwquality – PAM module to perform password quality checking"
---

<p>pam_pwquality – PAM module to perform password quality checking</p> <h2>SYNOPSIS</h2>
<pre><code>pam_pwquality.so [...]</code></pre><h2>DESCRIPTION</h2>
<p>This module can be plugged into the <b>password</b> stack of a given service to provide some plug-in strength-checking for passwords. The code was originally based on pam_cracklib module and the module is backwards compatible with its options.</p>
<p>The action of this module is to prompt the user for a password and check its strength against a system dictionary and a set of rules for identifying poor choices.</p>
<p>The first action is to prompt for a single password, check its strength and then, if it is considered strong, prompt for the password a second time (to verify that it was typed correctly on the first occasion). All being well, the password is passed on to subsequent modules to be installed as the new authentication token.</p>
<p>The checks for strength are:</p>
<dl> 
<dt>Palindrome</dt> 
<dd>Is the new password a palindrome?</dd> 
<dt>Case Change Only</dt> 
<dd>Is the new password the same as the old one with only a change of case?</dd> 
<dt>Similar</dt> 
<dd>Is the new password too much like the old one? This is primarily controlled by one argument, <b>difok</b> which is a number of character changes (inserts, removals, or replacements) between the old and new password that are enough to accept the new password.</dd> 
<dt>Simple</dt> 
<dd>Is the new password too small? This is controlled by 6 arguments <b>minlen</b>, <b>maxclassrepeat</b>, <b>dcredit</b>, <b>ucredit</b>, <b>lcredit</b>, and <b>ocredit</b>. See the section on the arguments for the details of how these work and there defaults.</dd> 
<dt>Rotated</dt> 
<dd>Is the new password a rotated version of the old password?</dd> 
<dt>Same consecutive characters</dt> 
<dd>Optional check for same consecutive characters.</dd> 
<dt>Too long monotonic character sequence</dt> 
<dd>Optional check for too long monotonic character sequence.</dd> 
<dt>Contains user name</dt> 
<dd>Check whether the password contains the user's name in some form.</dd> 
<dt>Dictionary check</dt> 
<dd>The <i>Cracklib</i> routine is called to check if the password is part of a dictionary.</dd>
</dl>
<p>These checks are configurable either by use of the module arguments or by modifying the <i>/etc/security/pwquality.conf</i> configuration file. The module arguments override the settings in the configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>debug</b></dt> 
<dd>This option makes the module write information to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) indicating the behavior of the module (this option does not write password information to the log file).</dd> 
<dt><b>authtok_type=</b><i>XXX</i></dt> 
<dd>The default action is for the module to use the following prompts when requesting passwords: &quot;New UNIX password: &quot; and &quot;Retype UNIX password: &quot;. The example word <i>UNIX</i> can be replaced with this option, by default it is empty.</dd> 
<dt><b>retry=</b><i>N</i></dt> 
<dd>Prompt user at most <i>N</i> times before returning with error. The default is <i>1</i>.</dd> 
<dt><b>difok=</b><i>N</i></dt> 
<dd>This argument will change the default of <i>1</i> for the number of changes in the new password from the old password. <p>The special value of <i>0</i> disables all checks of similarity of the new password with the old password except the new password being exactly the same as the old one.</p> </dd> 
<dt><b>minlen=</b><i>N</i></dt> 
<dd>The minimum acceptable size for the new password (plus one if credits are not disabled which is the default). In addition to the number of characters in the new password, credit (of +1 in length) is given for each different kind of character (<i>other</i>, <i>upper</i>, <i>lower</i> and <i>digit</i>). The default for this parameter is <i>8</i>. Note that there is a pair of length limits also in <i>Cracklib</i>, which is used for dictionary checking, a &quot;way too short&quot; limit of <i>4</i> which is hard coded in and a build time defined limit (<i>6</i>) that will be checked without reference to <b>minlen</b>.</dd> 
<dt><b>dcredit=</b><i>N</i></dt> 
<dd>(N &gt;= 0) This is the maximum credit for having digits in the new password. If you have less than or <i>N</i> digits, each digit will count +1 towards meeting the current <b>minlen</b> value. The default for <b>dcredit</b> is <i>0</i> which means there is no bonus for digits in password. <p>(N &lt; 0) This is the minimum number of digits that must be met for a new password.</p> </dd> 
<dt><b>ucredit=</b><i>N</i></dt> 
<dd>(N &gt;= 0) This is the maximum credit for having upper case letters in the new password. If you have less than or <i>N</i> upper case letters, each upper case letter will count +1 towards meeting the current <b>minlen</b> value. The default for <b>ucredit</b> is <i>0</i> which means there is no bonus for upper case letters in password. <p>(N &lt; 0) This is the minimum number of upper case letters that must be met for a new password.</p> </dd> 
<dt><b>lcredit=</b><i>N</i></dt> 
<dd>(N &gt;= 0) This is the maximum credit for having lower case letters in the new password. If you have less than or <i>N</i> lower case letters, each lower case letter will count +1 towards meeting the current <b>minlen</b> value. The default for <b>lcredit</b> is <i>0</i> which means there is no bonus for lower case letters in password. <p>(N &lt; 0) This is the minimum number of lower case letters that must be met for a new password.</p> </dd> 
<dt><b>ocredit=</b><i>N</i></dt> 
<dd>(N &gt;= 0) This is the maximum credit for having other characters in the new password. If you have less than or <i>N</i> other characters, each other character will count +1 towards meeting the current <b>minlen</b> value. The default for <b>ocredit</b> is <i>0</i> which means there is no bonus for other characters in password. <p>(N &lt; 0) This is the minimum number of other characters that must be met for a new password.</p> </dd> 
<dt><b>minclass=</b><i>N</i></dt> 
<dd>The minimum number of required classes of characters for the new password. The four classes are digits, upper and lower letters and other characters. The difference to the <b>credit</b> check is that a specific class if of characters is not required. Instead <i>N</i> out of four of the classes are required. By default the check is disabled.</dd> 
<dt><b>maxrepeat=</b><i>N</i></dt> 
<dd>Reject passwords which contain more than <i>N</i> same consecutive characters. The default is 0 which means that this check is disabled.</dd> 
<dt><b>maxsequence=</b><i>N</i></dt> 
<dd>Reject passwords which contain monotonic character sequences longer than <i>N</i>. The default is 0 which means that this check is disabled. Examples of such sequence are '12345' or 'fedcb'. Note that most such passwords will not pass the simplicity check unless the sequence is only a minor part of the password.</dd> 
<dt><b>maxclassrepeat=</b><i>N</i></dt> 
<dd>Reject passwords which contain more than <i>N</i> consecutive characters of the same class. The default is 0 which means that this check is disabled.</dd> 
<dt><b>gecoscheck=</b><i>N</i></dt> 
<dd>If nonzero, check whether the individual words longer than 3 characters from the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) GECOS field of the user are contained in the new password. The default is 0 which means that this check is disabled.</dd> 
<dt><b>dictcheck=</b><i>N</i></dt> 
<dd>If nonzero, check whether the password (with possible modifications) matches a word in a dictionary. Currently the dictionary check is performed using the <i>cracklib</i> library. The default is 1 which means that this check is enabled.</dd> 
<dt><b>usercheck=</b><i>N</i></dt> 
<dd>If nonzero, check whether the password (with possible modifications) contains the user name in some form. The default is 1 which means that this check is enabled. It is not performed for user names shorter than 3 characters.</dd> 
<dt><b>usersubstr=</b><i>N</i></dt> 
<dd>If greater than 3 (due to the minimum length in usercheck), check whether the password contains a substring of the user name of at least <i>N</i> length in some form. The default is 0, which means this check is disabled.</dd> 
<dt><b>enforcing=</b><i>N</i></dt> 
<dd>If nonzero, reject the password if it fails the checks, otherwise only print the warning. The default is 1 which means that the weak password is rejected (for non-root users).</dd> 
<dt><b>badwords=</b><i>&lt;list of words&gt;</i></dt> 
<dd>The words more than 3 characters long from this space separated list are individually searched for and forbidden in the new password. By default the list is empty which means that this check is disabled.</dd> 
<dt><b>dictpath=</b><i>/path/to/dict</i></dt> 
<dd>This options allows for specification of non-default path to the cracklib dictionaries.</dd> 
<dt><b>enforce_for_root</b></dt> 
<dd>The module will return error on failed check even if the user changing the password is root. This option is off by default which means that just the message about the failed check is printed but root can change the password anyway. Note that root is not asked for an old password so the checks that compare the old and new password are not performed.</dd> 
<dt><b>local_users_only</b></dt> 
<dd>The module will not test the password quality for users that are not present in the <i>/etc/passwd</i> file. The module still asks for the password so the following modules in the stack can use the <b>use_authtok</b> option. This option is off by default.</dd> 
<dt><b>use_authtok</b></dt> 
<dd>This argument is used to <i>force</i> the module to not prompt the user for a new password but use the one provided by the previously stacked <b>password</b> module.</dd>
</dl> <h2>MODULE TYPES PROVIDED</h2>
<p>Only the <b>password</b> module type is provided.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>PAM_SUCCESS</dt> 
<dd>The new password passes all checks.</dd> 
<dt>PAM_AUTHTOK_ERR</dt> 
<dd>No new password was entered, the username could not be determined or the new password fails the strength checks.</dd> 
<dt>PAM_AUTHTOK_RECOVERY_ERR</dt> 
<dd>The old password was not supplied by a previous stacked module or got not requested from the user. The first error can happen if <b>use_authtok</b> is specified.</dd> 
<dt>PAM_SERVICE_ERR</dt> 
<dd>A internal error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For an example of the use of this module, we show how it may be stacked with the password component of <b><a href="/docs/linux/man/8-pam_unix/">pam_unix</a></b>(8).</p>

<pre> #
 # These lines stack two password type modules. In this example the
 # user is given 3 opportunities to enter a strong password. The
 # &quot;use_authtok&quot; argument ensures that the pam_unix module does not
 # prompt for a password, but instead uses the one provided by
 # pam_pwquality.
 #
 password required pam_pwquality.so retry=3
 password required pam_unix.so use_authtok
</pre>
<p>Another example is for the case that you want to use sha256 password encryption:</p>

<pre> #
 # These lines allow modern systems to support passwords of at least 14
 # bytes with extra credit of 2 for digits and 2 for others the new
 # password must have at least three bytes that are not present in the
 # old password
 #
 password required pam_pwquality.so \
               difok=3 minlen=15 dcredit=2 ocredit=2
 password required pam_unix.so use_authtok nullok sha256
</pre>
<p>And here is another example in case you don't want to use credits:</p>

<pre> #
 # These lines require the user to select a password with a minimum
 # length of 8 and with at least 1 digit number, 1 upper case letter,
 # and 1 other character
 #
 password required pam_pwquality.so \
               dcredit=-1 ucredit=-1 ocredit=-1 lcredit=0 minlen=8
 password required pam_unix.so use_authtok nullok sha256
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pwscore/">pwscore</a></b>(1), <b><a href="/docs/linux/man/5-pwquality-conf/">pwquality.conf</a></b>(5), <b><a href="/docs/linux/man/8-pam_pwquality/">pam_pwquality</a></b>(8), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Tomas Mraz &lt;tmraz@redhat.com&gt;</p>
<p>Original author of <b>pam_cracklib</b> module Cristian Gafton &lt;gafton@redhat.com&gt;</p>
