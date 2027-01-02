---
title: "Qpsmtpd::Transaction(3)"
name: "qpsmtpd-transaction"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-transaction/"
description: "Qpsmtpd::Transaction – single SMTP session transaction data"
---

<p>Qpsmtpd::Transaction – single SMTP session transaction data</p> <h2>SYNOPSIS</h2>
<pre><code>  foreach my $recip ($transaction-&gt;recipients) {
    print "T", $recip-&gt;address, "\0";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Qpsmtpd::Transaction maintains a single SMTP session's data, including the envelope details and the mail header and body.</p>
<p>The docs below cover using the $transaction object from within plugins rather than constructing a &quot;Qpsmtpd::Transaction&quot; object, because the latter is done for you by qpsmtpd.</p> <h2>API</h2> <h3>add_recipient($recipient)</h3>
<p>This adds a new recipient (as in RCPT TO) to the envelope of the mail.</p>
<p>The $recipient is a &quot;Qpsmtpd::Address&quot; object. See Qpsmtpd::Address for more details.</p> <h3>remove_recipient($recipient)</h3>
<p>This removes a recipient (as in RCPT TO) from the envelope of the mail.</p>
<p>The $recipient is a &quot;Qpsmtpd::Address&quot; object. See Qpsmtpd::Address for more details.</p> <h3>recipients( )</h3>
<p>This returns a list of the current recipients in the envelope.</p>
<p>Each recipient returned is a &quot;Qpsmtpd::Address&quot; object.</p>
<p>This method is also a setter. Pass in a list of recipients to change the recipient list to an entirely new list. Note that the recipients you pass in <b>MUST</b> be &quot;Qpsmtpd::Address&quot; objects.</p> <h3>sender( [ ADDRESS ] )</h3>
<p>Get or set the sender (MAIL FROM) address in the envelope.</p>
<p>The sender is a &quot;Qpsmtpd::Address&quot; object.</p> <h3>header( [ HEADER ] )</h3>
<p>Get or set the header of the email.</p>
<p>The header is a &lt;Mail::Header&gt; object, which gives you access to all the individual headers using a simple API. e.g.:</p>

<pre>  my $headers = $transaction-&gt;header();
  my $msgid = $headers-&gt;get('Message-Id');
  my $subject = $headers-&gt;get('Subject');
</pre> <h3>notes( $key [, $value ] )</h3>
<p>Get or set a note on the transaction. This is a piece of data that you wish to attach to the transaction and read somewhere else. For example you can use this to pass data between plugins.</p>
<p>Note though that these notes will be lost when a transaction ends, for example on a &quot;RSET&quot; or after &quot;DATA&quot; completes, so you might want to use the notes field in the &quot;Qpsmtpd::Connection&quot; object instead.</p> <h3>body_filename ( )</h3>
<p>Returns the temporary filename used to store the message contents; useful for virus scanners so that an additional copy doesn't need to be made.</p>
<p>Calling body_filename() also forces spooling to disk. A message is not spooled to disk if it's size is smaller than <i>$self</i><i>-&gt;config(&quot;size_threshold&quot;)</i>, default threshold is 0, the sample config file sets this to 10000.</p> <h3>body_write( $data )</h3>
<p>Write data to the end of the email.</p>
<p>$data can be either a plain scalar, or a reference to a scalar.</p> <h3>body_size( )</h3>
<p><b>Deprecated</b>, Use <b><i>data_size()</i></b><i></i> instead.</p> <h3>data_size( )</h3>
<p>Get the current size of the email. Note that this is not the size of the message that will be queued, it is the size of what the client sent after the &quot;DATA&quot; command. If you need the size that will be queued, use</p>

<pre> my $msg_len = length($transaction-&gt;header-&gt;as_string) 
   + $transaction-&gt;body_length;
</pre>
<p>The line above is of course only valid in <i>hook_queue( )</i>, as other plugins may add headers and qpsmtpd will add it's <i>Received:</i> header.</p> <h3>body_length( )</h3>
<p>Get the current length of the body of the email. This length includes the empty line between the headers and the body. Until the client has sent some data of the body of the message (i.e. headers are finished and client sent the empty line) this will return 0.</p> <h3>body_resetpos( )</h3>
<p>Resets the body filehandle to the start of the file (via seek()).</p>
<p>Use this function before every time you wish to process the entire body of the email to ensure that some other plugin has not moved the file pointer.</p> <h3>body_getline( )</h3>
<p>Returns a single line of data from the body of the email.</p> <h3>body_fh( )</h3>
<p>Returns the file handle to the temporary file of the email. This will return undef if the file is not opened (yet). In <i>hook_data( )</i> or later you can force spooling to disk by calling <i>$transaction</i><i>-&gt;body_filename</i>.</p> <h3>dup_body_fh( )</h3>
<p>Returns a <b>dup()</b>'d file handle to the temporary file of the email. This can be useful if an external module may call <b>close()</b> on the filehandle that is passed to it. This should only be used for reads, as writing to a dup'd filehandle may have unintended consequences.</p> <h2>SEE ALSO</h2>
<p>Mail::Header, Qpsmtpd::Address, Qpsmtpd::Connection</p>
