---
title: "pbputs(1)"
name: "pbputs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbputs/"
description: "pbput – compress and encode arbitrary files to pastebin.com"
---

<p>pbput – compress and encode arbitrary files to pastebin.com</p>
<p>pbputs - compress, encrypt, encode arbitrary files to pastebin.com</p>
<p>pbget - decode and decompress arbitrary files from pastebin.com</p>
 <h2>SYNOPSIS</h2>
<p>pbput [FILENAME]</p><p>cat foo | pbput</p><p>pbputs [FILENAME] [GPG_USER]</p><p>cat foo | pbputs [GPG_USER]</p><p>pbget URL [DIRECTORY]</p><h2>DESCRIPTION</h2>
<p><b>pbput</b> is a program that can upload text files, binary files or entire directory structures to a pastebin, such as pastebin.com.</p>
<p><b>pbget</b> is a program that be used to retrieve content uploaded to a pastebin by <b>pbput</b>.</p>
<p><b>pbputs</b> operates exactly like <b>pbput</b>, except it encrypts the data. An optional GPG_USER argument is allowed, which will sign and encrypt the data to the target user in one's keyring (which could be oneself!). Otherwise, the user is prompted for a symmetric passphrase for encrypting the content with <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) before uploading. <b>pbget</b> will automatically prompt the receiving user for the pre-shared passphrase.</p>
<p><b>pbput</b> and <b>pbputs</b> can take its input either on STDIN, or as a FILENAME argument. <br/> - If STDIN is used, then the receiving user's <b>pbget</b> will simply paste the input on STDOUT. <br/> - If a FILENAME or DIRECTORY is passed as an argument, then it is first archived using <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) to preserve the file and directory attributes</p>
<p><b>pbget</b> takes a URL as its first, mandatory argument. Optionally, it takes a DIRECTORY as a second parameter. If the incoming data is in fact a file or file structure in a <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archive, then that data will be extracted in the specified DIRECTORY. If no DIRECTORY is specified, then a temporary directory is created using <b><a href="/docs/linux/man/1-mktemp/">mktemp</a></b>(1).</p>
<p>In any case the uploaded/downloaded data is optionally <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archived, always <b><a href="/docs/linux/man/1-lzma/">lzma</a></b>(1) compressed, optionally <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) encrypted, and always <b><a href="/docs/linux/man/1-base64/">base64</a></b>(1) encoded. <i>http://pastebin.com</i> is used by default.</p>
 <h2>EXAMPLES</h2><p> $ pbput /sbin/init <br/> http://pastebin.com/BstNzasK <br/> $ pbget http://pastebin.com/BstNzasK <br/> sbin/init <br/> INFO: Output is in [/tmp/pbget.bG67DwY6Zl]</p>
<p> <br/> $ cat /etc/lsb-release | pbput <br/> http://pastebin.com/p43gJv6Z <br/> $ pbget http://pastebin.com/p43gJv6Z <br/> DISTRIB_ID=Ubuntu <br/> DISTRIB_RELEASE=11.04 <br/> DISTRIB_CODENAME=natty <br/> DISTRIB_DESCRIPTION=&quot;Ubuntu 11.04&quot;</p>
<p> <br/> $ pbputs /etc/shadow <br/> Enter passphrase: <br/> http://pastebin.com/t2ZaCYr3 <br/> $ pbget http://pastebin.com/t2ZaCYr3 <br/> Enter passphrase: <br/> root:09cc6d2d9d63371a425076e217f77698:15096:0:99999:7::: <br/> daemon:*:15089:0:99999:7::: <br/> bin:*:15089:0:99999:7::: <br/> sys:*:15089:0:99999:7::: <br/> ....</p>
 <h2>SEE ALSO</h2>
<p><b>pastebinit</b>(1)<b>, </b><b>lzma</b><b>(1), </b><b>base64</b><b>(1), </b><b>tar</b><b>(1), </b><b>gpg</b><b>(1), </b><b>mktemp</b><b>(1)</b></p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or later published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
