---
title: "mimegpg(1)"
name: "mimegpg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mimegpg/"
description: "mimegpg – MIME-GPG utility"
---

<p>mimegpg – MIME-GPG utility</p> <h2>SYNOPSIS</h2>
<pre><code>mimegpg [-s] [-E] [-e] [-c] [-d] [-p n] {--} {gpg options...}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mimegpg</b> tool signs, encrypts, or decrypts MIME-formatted E-mail messages using GnuPG. <b>mimegpg</b> does not contain any encryption code. It uses the GnuPG utility for all encryption and decryption functions.</p>
<p>The <b>-s</b> option signs an E-mail message. The <b>-E</b> or the <b>-e</b> option encrypts the E-mail message. Specifying both <b>-E/-e</b> and <b>-s</b> encrypts and signs the E-mail message in a single step. The <b>-d</b> option decrypts the message. The <b>-c</b> option checks signatures.</p>
<p><b>mimegpg</b> works as a filter. It reads an E-mail message from standard input, which must be a MIME-formatted message. <b>mimegpg</b> signs, encrypts, and/or decrypts the message; then writes the encrypted, signed, or decrypted MIME message on standard output.</p>
<p>The standard input to <b>mimegpg</b> must be a MIME E-mail message, with a &quot;Mime Version: 1.0&quot; header - even if the message does not contain any attachments. If the message contains any attachments, they are also signed and/or encrypted, individually.</p>
<p><b>mimegpg</b> automatically runs GnuPG, with the required options. <b>mimegpg</b>'s options may also be followed by a single -- option; any remaining command line options are passed as additional options to GnuPG. The <b>-E/-e</b> option usually requires at least one <b>-r</b> GnuPG option, which may be specified in this fashion.</p>
<p>The <b>-p</b> option specifies a file descriptor that contains any required passphrase. Any other valid GnuPG options may follow a double-dash, &quot;--&quot;, as long as it makes sense for this operation (note that <b>mimegpg</b> automatically adds any GnuPG options that are needed to perform the given operation). The &quot;--no-tty&quot; option can be useful when <b>mimegpg</b> is used in a non-interactive mode. As always, secret keys that are password-protected secret keys cannot be used in the <b>--no-tty</b> mode, unless the <b>-p</b> option is used.</p> <h3>SIGNING AND ENCRYPTING MESSAGES</h3>
<p>Use the <b>-s</b> option to sign MIME message content. Use the <b>-E</b> option to encrypt it. Use both options to both sign and encrypt. Follow with --, then any other GnuPG options. The <b>-E</b> option will require at least one <b>-r</b> GnuPG option.</p>
<p>The <b>-E</b> option encapsulates the message content and all the attachments into a single encrypted MIME object. Some mail software cannot handle encapsulated content. The <b>-e</b> option encrypts each attachment separately, without encapsulation.</p>
<p>If a secret key used for signing is password protected, the prompt to enter the password will be issued directly by GnuPG. Note that the <b>-s</b> and the <b>-e</b> (but not <b>-E</b>) options may issue multiple password prompts in interactive mode. <b>mimegpg</b> runs GnuPG multiple times if the MIME message contains attachments. GnuPG will be invoked separately for each attachment in the MIME message, and each invocation will prompt for any required key password. Note that the initial message headers are not signed and/or encrypted, except for the MIME headers themselves. However, any message/rfc822 MIME content - attached messages - are encrypted/signed in their entirety, headers and content.</p> <h3>DECRYPTING AND CHECKING SIGNATURES</h3>
<p>The <b>-d</b> option attempts to decrypt any encrypted content in a MIME message. The <b>-c</b> option attempts to verify signatures of any signed content. Both <b>-c</b> and <b>-d</b> can be specified at the same time. <b>-d</b> looks for any multipart/encrypted MIME content, then attempts to decrypt it. <b>-c</b> looks for any multipart/signed MIME content, then attempts to verify the signature.</p>
<p>The <b>-c</b> and <b>-d</b> options replace the multipart/signed and multipart/encrypted MIME content with a multipart/x-mimepgp section, that contains an additional attribute called &quot;xpgpstatus&quot;. The value of the attribute is set to the exit code of GnuPG. Succesfully decrypting the message and/or verifying the signature sets the exit code to 0. A non-zero exit code indicates that the signature could not be verified, or the message could not be decrypted.</p>
<p>The first section in this multipart/x-mimepgp is a text/plain section that contains any messages from GnuPG. The second section is any decrypted or signed content. <b>mimegpg</b> will include the signed content even if the signature could not be verified (check xpgpstatus). Encrypted content that could not be decrypted will not be included (obviously).</p>
<p>Note - any existing x-mimegpg MIME section will have its content-type quietly reset to multipart/mixed, in order to avoid confusion (except when this is what got decrypted).</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-reformime/">reformime</a></b>(1)[1].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/1-reformime/">reformime</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/reformime.html</p>
