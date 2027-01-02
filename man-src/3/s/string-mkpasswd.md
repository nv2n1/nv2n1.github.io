---
title: "String::MkPasswd(3)"
name: "string-mkpasswd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-mkpasswd/"
description: "String::MkPasswd – random password generator"
---

<p>String::MkPasswd – random password generator</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::MkPasswd qw(mkpasswd);
  print mkpasswd();
  # for the masochisticly paranoid...
  print mkpasswd(
      -length     =&gt; 27,
      -minnum     =&gt; 5,
      -minlower   =&gt; 1,   # minlower is increased if necessary
      -minupper   =&gt; 5,
      -minspecial =&gt; 5,
      -distribute =&gt; 1,
  );</code></pre><h2>ABSTRACT</h2>
<p>This Perl library defines a single function, &quot;mkpasswd()&quot;, to generate random passwords. The function is meant to be a simple way for developers and system administrators to easily generate a relatively secure password.</p> <h2>DESCRIPTION</h2>
<p>The exportable &quot;mkpasswd()&quot; function returns a single scalar: a random password. By default, this password is nine characters long with a random distribution of four lower-case characters, two upper-case characters, two digits, and one non-alphanumeric character. These parameters can be tuned by the user, as described in the &quot;ARGUMENTS&quot; section.</p> <h3>ARGUMENTS</h3>
<p>The &quot;mkpasswd()&quot; function takes an optional hash of arguments.</p>
<dl> 
<dt>-length</dt> 
<dd>The total length of the password. The default is 9.</dd> 
<dt>-minnum</dt> 
<dd>The minimum number of digits that will appear in the final password. The default is 2.</dd> 
<dt>-minlower</dt> 
<dd>The minimum number of lower-case characters that will appear in the final password. The default is 2.</dd> 
<dt>-minupper</dt> 
<dd>The minimum number of upper-case characters that will appear in the final password. The default is 2.</dd> 
<dt>-minspecial</dt> 
<dd>The minimum number of non-alphanumeric characters that will appear in the final password. The default is 1.</dd> 
<dt>-distribute</dt> 
<dd>If set to a true value, password characters will be distributed between the left- and right-hand sides of the keyboard. This makes it more difficult for an onlooker to see the password as it is typed. The default is false.</dd> 
<dt>-noambiguous</dt> 
<dd>If set to a true value, password characters will not include any that might be mistaken for others. This is particularly helpful if you're distributing a printed list of passwords to a group of people. The default is false.</dd> 
<dt>-fatal</dt> 
<dd>If set to a true value, &quot;mkpasswd()&quot; will <b>Carp::croak()</b> rather than return &quot;undef&quot; on error. The default is false.</dd>
</dl>
<p>If <b>-minnum</b>, <b>-minlower</b>, <b>-minupper</b>, and <b>-minspecial</b> do not add up to <b>-length</b>, <b>-minlower</b> will be increased to compensate. However, if <b>-minnum</b>, <b>-minlower</b>, <b>-minupper</b>, and <b>-minspecial</b> add up to more than <b>-length</b>, then &quot;mkpasswd()&quot; will return &quot;undef&quot;. See the section entitled &quot;EXCEPTION HANDLING&quot; for how to change this behavior.</p> <h3>EXCEPTION HANDLING</h3>
<p>By default, &quot;mkpasswd()&quot; will return &quot;undef&quot; if it cannot generate a password. Some people are inclined to exception handling, so <b>String::MkPasswd</b> does its best to accommodate them. If the variable $String::MkPasswd::FATAL is set to a true value, &quot;mkpasswd()&quot; will <b>Carp::croak()</b> with an error instead of returning &quot;undef&quot;.</p> <h3>EXPORT</h3>
<p>None by default. The &quot;mkpasswd()&quot; method is exportable.</p> <h2>SEE ALSO</h2>
<p>&lt;http://expect.nist.gov/#examples&gt;, <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1)</p> <h2>AKNOWLEDGEMENTS</h2>
<p>Don Libes of the National Institute of Standards and Technology, who wrote the Expect example, <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Chris Grau &lt;cgrau@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2012 by Chris Grau</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
