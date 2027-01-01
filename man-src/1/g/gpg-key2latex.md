---
title: "gpg-key2latex(1)"
name: "gpg-key2latex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-key2latex/"
description: "gpg-key2latex – Generate a LaTeX file for fingerprint slips."
---

<p>gpg-key2latex – Generate a LaTeX file for fingerprint slips.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>gpg-key2latex</b> [<b>-p</b> <i>papersize</i>] [<b>-s</b>] [<b>--show-photo</b>] [<b>--show-qrcode</b>] <i>keyid</i> [<i>keyid</i>...]</dt> 

</dl><h2>DESCRIPTION</h2>
<p>gpg-key2latex generates a LaTeX file with an OpenPGP key fingerprint and User IDs, repeated as often as it fits on a single page. The LaTeX data is written to STDOUT. Note: In most cases the generated file can be compiled to PDF using <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), but <b><a href="/docs/linux/man/1-xelatex/">xelatex</a></b>(1) is required if some UID contains CJK characters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>paper-size</i>, <b>--paper-size=</b><i>paper-size</i></dt> 
<dd>Select the output paper size. The default is the output of <b><a href="/docs/linux/man/1-paperconf/">paperconf</a></b>(1), or <i>a4</i> if libpaper-utils isn't installed.</dd> 
<dt><b>-s</b>, <b>--show-subkeys</b></dt> 
<dd>Show subkey information.</dd> 
<dt><b>--show-photo</b></dt> 
<dd>Show the first valid user attribute, if any. Note: This writes JPG files to the current directory.</dd> 
<dt><b>--show-qrcode</b></dt> 
<dd>Show a QR code of the string specified by <b>--qrcode-data</b>. Note: This writes PDF files to the current directory. Requires <b><a href="/docs/linux/man/1-qrencode/">qrencode</a></b>(1) and <b><a href="/docs/linux/man/1-epstopdf/">epstopdf</a></b>(1).</dd> 
<dt><b>--qrcode-data=</b><i>string</i></dt> 
<dd>The data to encode in a QR code (implies <b>--show-qrcode</b>). The string &quot;%f&quot; is expanded to the OpenPGP key fingerprint (40 hexadecimal digits, without spaces); &quot;%k&quot; is expanded to the long (16 hexadecimal digits) key ID; &quot;%%&quot; is replaced by a single &quot;%&quot;. <p>The default data to encode, if <b>--qrcode-data</b> is not specified, is the string &quot;OPENPGP4FPR:%f&quot;.</p> </dd> 
<dt><b>--attr-height</b></dt> 
<dd>The height, in number of lines, of the photo and QR code. The default is the number of User ID, with a maximum of 5.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a brief help and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>The default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>The gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>The default working directory for gpg. Default: &quot;$HOME/.gnupg&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>gpg-key2ps</b>(1)</p> <h2>BUGS AND FEEDBACK</h2>
<p>Bugs or feature requests for <b>gpg-key2latex</b> should be filed with the Debian project's bug tracker at &lt;https://www.debian.org/Bugs/&gt;.</p> <h2>AUTHOR</h2>
<p>Guilhem Moulin &lt;guilhem@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Guilhem Moulin. <b>gpg-key2latex</b> is free software, distributed under the GNU Public License, version 3 or later.</p>
