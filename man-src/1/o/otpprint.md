---

title: "otpprint(1)"
name: "otpprint"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otpprint/"
description: "otpprint – print lists of one-time passwords"
---

<p><code>otpprint</code> – print lists of one-time passwords</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>otp</code></td> <td>[<code>-n</code> <var>count</var>] [<code>-e</code>] [<code>-h</code>] [<code>-f</code> <var>algorithm</var>] <var>sequence-number</var> <var>seed</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>otpprint</code> program prints lists of OTPs.</p>
<p>Use this to print out a series of one-time passwords. You will have to supply the <var>sequence number</var> and the <var>seed</var> as arguments and then the program will prompt you for your pass-phrase.</p>
<p>There are several different print formats. The default is to print each password with six short english words.</p>
<p>Options are:</p>
<dl> 
<dt><code>-e</code></dt> 
<dd>Print the passwords in ``extended'' format. In this format a prefix that says ``hex:'' or ``word:'' is included.</dd> 
<dt><code>-f</code></dt> 
<dd>To choose a different <var>algorithm</var> from the default md5. Pick any of: md4, md5, and sha.</dd> 
<dt><code>-h</code></dt> 
<dd>Print the passwords in hex.</dd> 
<dt><code>-n</code></dt> 
<dd>Print <var>count</var> one-time passwords, starting at <var>sequence-number</var> and going backwards. The default is 10.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-otp/">otp</a>(1)</p>
