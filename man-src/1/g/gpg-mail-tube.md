---
title: "gpg-mail-tube(1)"
name: "gpg-mail-tube"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-mail-tube/"
description: "gpg-mail-tube – Encrypt rfc822 formatted mail in a pipeline"
---

<p><b>gpg-mail-tube</b> - Encrypt rfc822 formatted mail in a pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-mail-tube [options] recipients</code></pre><h2>DESCRIPTION</h2>
<p><b>gpg-mail-tube</b> takes RFC-822 formatted mail on stdin and turns it into a PGP/MIME encrypted mail which is then written to stdout.</p>
<p>The recipients must be plain mail addresses (e.g. <b>foo@example.org</b>) and should in general list the To and Cc addresses contained in the mail.</p>
 <h2>OPTIONS</h2>
<p><b>gpg-mail-tube</b> understands these options:</p>

<dl> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--quiet</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--log-file <i>file</i></b></dt> 
<dd>Write log output to <i>file</i>. Use ‘<i>socket://</i>’ to log to a socket.  </dd> 
<dt><b>--no-stderr</b></dt> 
<dd>Suppresses all output to stderr. This is useful for callers which don't distinguish stdout and stderr. To get diagnostics the option <b>--log-file</b> can be used.  </dd> 
<dt><b>--header <i>name</i>=<i>value</i></b></dt> 
<dd>Add the mail header &quot;<i>name</i>: <i>value</i>&quot; to the output.  </dd> 
<dt><b>--setenv <i>name</i>=<i>value</i></b></dt> 
<dd>Put the given environment string into the environment of this process and of the called gpg. This option is required if there is no other way to set the environemt.  </dd> 
<dt><b>--as-attach</b></dt> 
 
<dt><b>-a</b></dt> 
<dd>Do not write a PGP/MIME mail but emit a simple body along with an attachment containing the encrypted body of the input mail. If the input was a plain text message a simple encrypted file will be attached. If the input was a multipart MIME message the encrypted file is of type message/rfc822.  </dd> 
<dt><b>--gpg <i>gpgcmd</i></b></dt> 
<dd>Use the specified command <i>gpgcmd</i> instead of <b>gpg</b>.  </dd> 
<dt><b>--vsd</b></dt> 
<dd>Use the gpg from a <i>GnuPG VS-Desktop®</i> AppImage. The AppImage is started if it is not running. A symlink named ‘<i>~/.gnupg-vsd/gnupg-vs-desktop.AppImage</i>’ needs to link to the actually to be used AppImage.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help page and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following options can be used in a local transport rule of the Exim MTA which assumes that that <b>check_local_user</b> has been used in the router.</p>
 <pre>transport_filter = /usr/local/bin/gpg-mail-tube --setenv HOME=${home} \
                   --no-stderr -- $pipe_addresses</pre> 
<p>For a remote transport the use of <b>size_addition</b> and an explicit setting of the user and its home directory might be required.</p>

 <h2>DIAGNOSTICS</h2>
<p>The program returns 0 on a successful encryption or a non-zero value on error. Note that on error some output might have already been written to stdout.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1),</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
