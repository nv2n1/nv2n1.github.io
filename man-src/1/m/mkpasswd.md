---

title: "mkpasswd(1)"
name: "mkpasswd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkpasswd/"
description: "mkpasswd – Overfeatured front end to crypt(3)"
---

<p>mkpasswd – Overfeatured front end to <a href="/docs/linux/man/3-crypt/">crypt</a>(3)</p> <h2>SYNOPSIS</h2>
<pre><code>mkpasswd PASSWORD [SALT]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkpasswd</b> encrypts the given password with the <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) libc function, using the given salt.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b> STRING, <b>--salt=</b><i>STRING</i></dt> 
<dd>Use the <i>STRING</i> as salt. If it begins with <i>$</i> then it will be passed straight to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) without any checks.</dd> 
<dt><b>-R</b> NUMBER, <b>--rounds=</b><i>NUMBER</i></dt> 
<dd>Use <i>NUMBER</i> rounds. This argument is ignored if the method chosen does not support variable rounds. For the OpenBSD Blowfish method this is the logarithm of the number of rounds. The behavior is undefined if this option is used without <i>--method</i>.</dd> 
<dt><b>-m</b> TYPE, <b>--method=</b><i>TYPE</i></dt> 
<dd>Compute the password using the <i>TYPE</i> method. If <i>TYPE</i> is <i>help</i> then the list of available methods is printed. If <i>TYPE</i> begins and end with <i>$</i> characters then the string is passed to <b><a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a></b>(3) as-is.</dd> 
<dt><b>-5</b></dt> 
<dd>Like <i>--method=md5crypt</i>.</dd> 
<dt><b>-P</b><i> NUM, </i><b>--password-fd=</b><i>NUM</i></dt> 
<dd>Read the password from file descriptor <i>NUM</i> instead of using <b><a href="/docs/linux/man/3-getpass/">getpass</a></b>(3). If the file descriptor is not connected to a tty then no other text than the hashed password is printed on stdout.</dd> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Like <i>--password-fd=0</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>MKPASSWD_OPTIONS</dt> 
<dd>A list of options which will be evaluated before the ones specified on the command line.</dd>
</dl> <h2>BUGS</h2>
<p>If the <i>--stdin</i> option is used then passwords containing some control characters may not be read correctly.</p>
<p>This program suffers of a bad case of featuritis.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b><a href="/docs/linux/man/5-crypt/">crypt</a></b>(5), <b><a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a></b>(3), <b><a href="/docs/linux/man/3-getpass/">getpass</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>mkpasswd</b> and this man page were written by Marco d'Itri &lt;<i>md@linux.it</i>&gt; and are licensed under the terms of the GNU General Public License, version 2 or later.</p>
