---
title: "bin2pass(1)"
name: "bin2pass"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bin2pass/"
description: "bin2pass – converts binary input to passwords"
---

<p>bin2pass – converts binary input to passwords</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>bin2pass [d|u|l] [&lt;max size&gt;] [&lt;symbols&gt;] &lt;binary
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>bin2pass converts binary input from standard input into human-readable passwords. It accepts three optional parameters using the same syntax as sphinx(1):</p>
<ul> <li><b>Character set</b>: A combination of letters “uld” enabling upper-case letters, lower-case letters, and digits respectively. Defaults to “uld” if not specified.</li> <li><b>Maximum length</b>: Sets the maximum password length. If you specify a length larger than possible from the input, the output will be padded with leading “A” characters. Defaults to the longest possible output from the input.</li> <li><b>Symbol set</b>: A string listing all symbols allowed in the password. The default symbol set includes:</li>
</ul>
<dl> 
 
<dd> <pre>| !&quot;#$%&amp;'()*+,-./:;&lt;=&gt;?@[\]^_`{}~
    </pre> </dd>
</dl>
<p>Note that spaces are allowed in the symbol set. Be careful to properly quote special characters that your shell might interpret, such as &quot;, !, and \.</p> <h2>EXAMPLES</h2>
<p>Generate the longest possible random password from /dev/random, with the resulting password having characters from digits, lowercase and uppercase letters, and the space and * symbols.</p>
<dl> 
 
<dd> <pre>dd if=/dev/random bs=1 count=32 | ./pwdsphinx/bin2pass.py &quot; *&quot;
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1)</p>
