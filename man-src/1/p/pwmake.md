---

title: "pwmake(1)"
name: "pwmake"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwmake/"
description: "pwmake – simple tool for generating random relatively easily pronounceable passwords"
---

<p>pwmake – simple tool for generating random relatively easily pronounceable passwords</p> <h2>SYNOPSIS</h2>
<pre><code>pwmake &lt;entropy-bits&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pwmake</b> is a simple configurable tool for generating random and relatively easily pronounceable passwords. The tool allows you to specify the number of entropy bits that are used to generate the password.</p>
<p>The entropy is pulled from <i>/dev/urandom</i>.</p>
<p>The minimum number of bits is <i>56</i> which is usable for passwords on systems/services where brute force attacks are of very limited rate of tries. The <i>64</i> bits should be adequate for applications where the attacker does not have direct access to the password hash file. For situations where the attacker might obtain the direct access to the password hash or the password is used as an encryption key <i>80</i> to <i>128</i> bits should be used depending on your level of paranoia.</p>
<p>Any <i>entropy-bits</i> value outside of the <i>56</i> to <i>256</i> bits range will be adjusted to fit within the allowed range.</p> <h2>OPTIONS</h2>
<p>The first and only argument is the number of bits of entropy used to generate the password.</p> <h2>FILES</h2>
<p><i>/etc/security/pwquality.conf</i> - The configuration file for the libpwquality library.</p> <h2>RETURN CODES</h2>
<p><b>pwmake</b> returns 0 on success, non zero on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pwscore/">pwscore</a></b>(1), <b><a href="/docs/linux/man/8-pam_pwquality/">pam_pwquality</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Tomas Mraz &lt;tmraz@redhat.com&gt;</p>
