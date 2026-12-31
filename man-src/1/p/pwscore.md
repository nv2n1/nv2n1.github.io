---

title: "pwscore(1)"
name: "pwscore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwscore/"
description: "pwscore – simple configurable tool for checking quality of a password"
---

<p>pwscore – simple configurable tool for checking quality of a password</p> <h2>SYNOPSIS</h2>
<pre><code>pwscore [user]</code></pre><h2>DESCRIPTION</h2>
<p><b>pwscore</b> is a simple tool for checking quality of a password. The password is read from stdin.</p>
<p>The tool uses the <b>libpwquality</b> library to perform configurable checks for minimum length, dictionary checking against cracklib dictionaries, and other checks.</p>
<p>It either reports an error if the password fails any of the checks, or it prints out the password quality score as an integer value between <i>0</i> and <i>100</i>.</p>
<p>The password quality score is relative to the <b>minlen</b> setting in the configuration file. But in general values below 50 can be treated as moderate quality and above it fairly strong quality. Any password that passes the quality checks (especially the mandatory cracklib check) should withstand dictionary attacks and scores above 50 with the default minlen setting even fast brute force attacks.</p> <h2>OPTIONS</h2>
<p>The first and only optional argument is the user name that is used to check the similarity of the password to the username.</p> <h2>FILES</h2>
<p><i>/etc/security/pwquality.conf</i> - The configuration file for the libpwquality library.</p> <h2>RETURN CODES</h2>
<p><b>pwscore</b> returns 0 on success, non zero on error.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-pwscore/">pwscore</a></i>(1), <i><a href="/docs/linux/man/5-pwquality-conf/">pwquality.conf</a></i>(5), <i><a href="/docs/linux/man/8-pam_pwquality/">pam_pwquality</a></i>(8)</p> <h2>AUTHORS</h2>
<p>Tomas Mraz &lt;tmraz@redhat.com&gt;</p>
