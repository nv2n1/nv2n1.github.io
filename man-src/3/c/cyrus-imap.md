---
title: "Cyrus::IMAP(3)"
name: "cyrus-imap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cyrus-imap/"
description: "Cyrus::IMAP – Interface to Cyrus imclient library"
---

<p>Cyrus::IMAP – Interface to Cyrus imclient library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cyrus::IMAP;
  my $client = Cyrus::IMAP-&gt;new('mailhost'[, $flags]);
  $flags = Cyrus::IMAP::CONN_NONSYNCLITERAL;
  ($server, $mailbox) = Cyrus::IMAP-&gt;fromURL($url);
  $url = Cyrus::IMAP-&gt;toURL($server, $mailbox);
  $client-&gt;setflags($flags);
  $client-&gt;clearflags(Cyrus::IMAP::CONN_INITIALRESPONSE);
  $flags = $client-&gt;flags;
  $server = $client-&gt;servername;
  $client-&gt;authenticate;
  $flags = Cyrus::IMAP::CALLBACK_NUMBERED || Cyrus::IMAP::CALLBACK_NOLITERAL;
  $client-&gt;addcallback({-trigger =&gt; $str, -flags =&gt; $flags,
                        -callback =&gt; \&amp;cb, -rock =&gt; \$var}, ...);
  $client-&gt;send(\&amp;callback, \&amp;cbdata, $format, ...);
  $client-&gt;processoneevent;
  ($result, $text) = $client-&gt;send(undef, undef, $format, ...);
  ($fd, $writepending) = $client-&gt;getselectinfo;</code></pre><h2>DESCRIPTION</h2>
<p>The Cyrus::IMAP module provides an interface to the Cyrus <b>imclient</b> library. These are primarily useful for implementing <b>cyradm</b> operations within a Perl script; there are easier ways to implement general client operations, although they may be more limited in terms of authentication options when talking to a Cyrus imapd.</p>
<p>In the normal case, one will attach to a Cyrus server and authenticate using the best available method:</p>

<pre>        my $client = Cyrus::IMAP::new('imap');
        $client-&gt;authenticate;
        if (!$client-&gt;send('', '', 'CREATE %s', 'user.' . $username)) {
          warn &quot;createmailbox user.$username: $@&quot;;
        }
</pre>
<p>In simple mode as used above, send() is invoked with &quot;undef&quot;, 0, or '' for the callback and rock (callback data) arguments; it returns a list of &quot;($result, $text)&quot; from the command. If invoked in scalar context, it returns $result and places $text in $@. In this mode, there is no need to use processoneevent(). If more control is desired, use the callback and rock arguments and invoke processoneevent() regularly to receive results from the IMAP server. If still more control is needed, the getselectinfo() method returns a list containing a file descriptor (<i>not</i> Perl filehandle) which can be passed to <b>select()</b>; if the second element of the list is true, you should include it in the write mask as well as the read mask because the <b>imclient</b> library needs to perform queued output.</p>
<p>For more information, consult the Cyrus documentation.</p> <h2>NOTES</h2>
<p>send() behaves as if the &quot;Cyrus::IMAP::CONN_NONSYNCLITERAL&quot; flag is always set. This is because it is a wrapper for the C version, which cannot be made directly available from Perl, and synchronous literals require interaction with the IMAP server while parsing the format string. This is planned to be fixed in the future.</p>
<p>The 'LOGIN' mechanism can be used to authenticate with a plaintext username and password. This is intended as a workaround for a bug in early SASL implementations; use of Cyrus::IMAP with non-Cyrus servers is not recommended, primarily because there are easier ways to implement IMAP client functionality in Perl. (However, if you need SASL support, &quot;Cyrus::IMAP&quot; is currently the only way to get it.)</p>
<p>The file descriptor returned by getselectinfo() should not be used for anything other than select(). In particular, I/O on the file descriptor will almost certainly cause more problems than whatever problem you think you are trying to solve.</p>
<p>The <b>toURL</b> and <b>fromURL</b> routines are to ease conversion between URLs and IMAP mailbox and server combinations, and are a simple frontend for the libcyrus functions of the same name.</p>
<p>The <b>imparse</b> library routines are not implemented, because they are little more than a (failed) attempt to make parsing as simple in C as it is in Perl.</p>
<p>This module exists primarily so we can integrate Cyrus administration into our Perl-based account management system, and secondarily so that we can rewrite <b>cyradm</b> in a sensible language instead of Tcl. Usability for other purposes is not guaranteed.</p> <h2>AUTHORs</h2>
<p>Brandon S. Allbery &lt;allbery@ece.cmu.edu&gt;, Rob Siemborski &lt;rjs3+@andrew.cmu.edu&gt;</p> <h2>SEE ALSO</h2>
<p>Cyrus::IMAP::Admin <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-cyradm/">cyradm</a></b>(1), <b><a href="/docs/linux/man/3-imclient/">imclient</a></b>(3), <b>imapd</b>(8).</p>
