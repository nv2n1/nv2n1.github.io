---
title: "mkpasswd.pl(1)"
name: "mkpasswd-pl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkpasswd-pl/"
description: "mkpasswd.pl – example to generate new password with String::MkPasswd"
---

<p>mkpasswd.pl – example to generate new password with String::MkPasswd</p> <h2>SYNOPSIS</h2>
<pre><code>  mkpasswd.pl [-options]
  #!/bin/sh
  NEW_PASSWD=`mkpasswd.pl`</code></pre><h2>DESCRIPTION</h2>
<p>This program generates a random password, allowing for some tuning of character distribution. The password is sent to standard output.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-l # | --length=#</dt> 
<dd>The total length of the password. The default is 9.</dd> 
<dt>-d # | --digits=#</dt> 
<dd>The minimum number of digits that will appear in the final password. The default is 2.</dd> 
<dt>-c # | --lower=#</dt> 
<dd>The minimum number of lower-case characters that will appear in the final password. The default is 2.</dd> 
<dt>-C # | --upper=#</dt> 
<dd>The minimum number of upper-case characters that will appear in the final password. The default is 2.</dd> 
<dt>-s # | --special=#</dt> 
<dd>The minimum number of non-alphanumeric characters that will appear in the final password. The default is 1.</dd> 
<dt>-2 | --distribute</dt> 
<dd>If specified, password characters will be distributed between the left- and right-hand sides of the keyboard. This makes it more difficult for an onlooker to see the password as it is typed.</dd> 
<dt>--nodigits | --no-digits</dt> 
<dd>Alias for --digits=0.</dd> 
<dt>--nolower | --no-lower</dt> 
<dd>Alias for --lower=0.</dd> 
<dt>--noupper | --no-upper</dt> 
<dd>Alias for --upper=0.</dd> 
<dt>--nospecial | --no-special</dt> 
<dd>Alias for --special=0.</dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>While not really a bug, the .pl extension has been added to avoid conflict with the program of the same name distributed with Expect.</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>For completeness, add user password setting functionality as found in Expect's <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1) example.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://expect.nist.gov/#examples&gt;, <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1), String::MkPasswd</p> <h2>AKNOWLEDGEMENTS</h2>
<p>Don Libes of the National Institute of Standards and Technology, who wrote the Expect example, <b><a href="/docs/linux/man/1-mkpasswd/">mkpasswd</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Chris Grau &lt;cgrau@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2004 by Chris Grau</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
