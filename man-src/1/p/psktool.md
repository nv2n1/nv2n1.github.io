---
title: "psktool(1)"
name: "psktool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psktool/"
description: "psktool – GnuTLS PSK tool"
---

<p><b>psktool</b> - GnuTLS PSK tool</p> <h2>SYNOPSIS</h2>
<p>psktool [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><h2>DESCRIPTION</h2>
<p>Program that generates random keys for use with TLS-PSK. The keys are stored in hexadecimal format in a key file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>-s</b> <i>num</i>, <b>--keysize</b>=<i>num</i></dt> 
<dd>Specify the key size in bytes (default is 32-bytes or 256-bits). This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 512</pre>  </dd> 
<dt><b>-u</b> <i>str</i>, <b>--username</b>=<i>str</i></dt> 
<dd>Specify the username to use.  </dd> 
<dt><b>-p</b> <i>str</i>, <b>--pskfile</b>=<i>str</i></dt> 
<dd>Specify a pre-shared key file. <p>This option will specify the pre-shared key file to store the generated keys.</p> </dd> 
<dt><b>--passwd</b></dt> 
<dd>This is an alias for the <i>--pskfile</i> option. <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To add a user 'psk_identity' in <i>keys.psk</i> for use with GnuTLS run: <br/> <br/>
</p>
<pre>$ ./psktool -u psk_identity -p keys.psk
Generating a random key for user 'psk_identity'
Key stored to keys.psk
$ cat keys.psk
psk_identity:88f3824b3e5659f52d00e959bacab954b6540344
$
</pre>
<p>This command will create <i>keys.psk</i> if it does not exist and will add user 'psk_identity'.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnutls-cli-debug (1), gnutls-serv (1), srptool (1), certtool (1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
