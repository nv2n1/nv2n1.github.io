---
title: "Net::SSH2::Channel(3)"
name: "net-ssh2-channel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2-channel/"
description: "Net::SSH2::Channel – SSH2 channel object"
---

<p>Net::SSH2::Channel – SSH2 channel object</p> <h2>SYNOPSIS</h2>
<pre><code>  my $chan = $ssh2-&gt;channel()
    or $ssh2-&gt;die_with_error;
  $chan-&gt;exec("ls -ld /usr/local/libssh2*")
    or $ssh2-&gt;die_with_error;
  $chan-&gt;send_eof;
  while (&lt;$chan&gt;) {
    print "line read: $_";
  }
  print "exit status: " . $chan-&gt;exit_status . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>A channel object is created by the Net::SSH2 &quot;channel&quot; method. As well as being an object, it is also a tied filehandle.</p> <h3>setenv ( key, value ... )</h3>
<p>Sets remote environment variables. Note that most servers do not allow environment variables to be freely set.</p>
<p>Pass in a list of keys and values with the values to set.</p>
<p>It returns a true value if all the given environment variables were correctly set.</p> <h3>blocking ( flag )</h3>
<p>Enable or disable blocking.</p>
<p>Note that this is currently implemented in libssh2 by setting a per-session flag. It's equivalent to Net::SSH2::blocking.</p> <h3>eof</h3>
<p>Returns true if the remote server sent an EOF.</p> <h3>send_eof</h3>
<p>Sends an EOF to the remote side.</p>
<p>After an EOF has been sent, no more data may be sent to the remote process &quot;STDIN&quot; channel.</p>
<p>Note that if a PTY was requested for the channel, the EOF may be ignored by the remote server. See &quot;pty&quot;.</p> <h3>close</h3>
<p>Close the channel (happens automatically on object destruction).</p> <h3>wait_closed</h3>
<p>Wait for a remote close event.</p>
<p>In order to avoid a bug in libssh2 this method discards any unread data queued in the channel.</p> <h3>exit_status</h3>
<p>Returns the channel's program exit status.</p>
<p>This method blocks until the remote side closes the channel.</p> <h3>pty ( terminal [, modes [, width [, height ]]] )</h3>
<p>Request a terminal on a channel.</p>
<p>&quot;terminal&quot; is the type of emulation (e.g. vt102, ansi, etc...).</p>
<p>&quot;modes&quot; are the terminal mode modifiers, for instance:</p>

<pre>    $c-&gt;pty('vt100', { echo =&gt; 0, vintr =&gt; ord('k') });
</pre>
<p>The list of acceptable mode modifiers is available from the SSH Connection Protocol RFC (RFC4254 &lt;https://tools.ietf.org/html/rfc4254#section-8&gt;).</p>
<p>If provided, &quot;width&quot; and &quot;height&quot; are the width and height in characters (defaults to 80x24); if negative their absolute values specify width and height in pixels.</p> <h3>pty_size ( width, height )</h3>
<p>Request a terminal size change on a channel. &quot;width&quot; and &quot;height&quot; are the width and height in characters; if negative their absolute values specify width and height in pixels.</p> <h3>ext_data ( mode )</h3>
<p>Set extended data handling mode:</p>
<dl> 
<dt>normal (default)</dt> 
<dd>Keep data in separate channels; &quot;STDERR&quot; is read separately.</dd> 
<dt>ignore</dt> 
<dd>Ignore all extended data.</dd> 
<dt>merge</dt> 
<dd>Merge into the regular channel.</dd>
</dl> <h3>process ( request, message )</h3>
<p>Start a process on the channel. See also shell, exec, subsystem.</p>
<p>Note that only one invocation of &quot;process&quot; or any of the shortcuts &quot;shell&quot;, &quot;exec&quot; or &quot;subsystem&quot; is allowed per channel. In order to run several commands, shells or/and subsystems, a new &quot;Channel&quot; instance must be used for every one.</p>
<p>Alternatively, it is also possible to launch a remote shell (using shell) and simulate the user interaction printing commands to its &quot;stdin&quot; stream and reading data back from its &quot;stdout&quot; and &quot;stderr&quot;. But this approach should be avoided if possible; talking to a shell is difficult and, in general, unreliable.</p> <h3>shell</h3>
<p>Start a shell on the remote host (calls process(&quot;shell&quot;)).</p> <h3>exec ( command )</h3>
<p>Execute the command on the remote host (calls &quot;process(&quot;exec&quot;, command)&quot;).</p>
<p>Note that the given command is parsed by the remote shell; it should be properly quoted, specially when passing data from untrusted sources.</p> <h3>subsystem ( name )</h3>
<p>Run subsystem on the remote host (calls &quot;process(&quot;subsystem&quot;, name)&quot;).</p> <h3>read ( buffer, max_size [, ext ] )</h3>
<p>Attempts to read up to &quot;max_size&quot; bytes from the channel into &quot;buffer&quot;. If &quot;ext&quot; is true, reads from the extended data channel (&quot;STDERR&quot;).</p>
<p>The method returns as soon as some data is available, even if the given size has not been reached.</p>
<p>Returns number of bytes read or &quot;undef&quot; on failure. Note that 0 is a valid return code.</p> <h3>read2 ( [max_size] )</h3>
<p>Attempts to read from both the ordinary (stdout) and the extended (stderr) channel streams.</p>
<p>Returns two scalars with the data read both from stdout and stderr. It returns as soon as some data is available and any of the returned values may be an empty string.</p>
<p>When some error happens it returns the empty list.</p>
<p>Example:</p>

<pre>  my ($out, $err) = ('', '');
  while (!$channel-&gt;eof) {
      if (my ($o, $e) = $channel-&gt;read2) {
          $out .= $o;
          $err .= $e;
      }
      else {
          $ssh2-&gt;die_with_error;
      }
  }
  print &quot;STDOUT:\n$out\nSTDERR:\n$err\n&quot;;
</pre> <h3>readline ( [ext [, eol ] ] )</h3>
<p>Reads the next line from the selected stream (&quot;ext&quot; defaults to 0: stdout).</p>
<p>$/ is used as the end of line marker when &quot;eol&quot; is &quot;undef&quot;.</p>
<p>In list context reads and returns all the remaining lines until some read error happens or the remote side sends an eof.</p>
<p>Note that this method is only safe when the complementary stream (e.g. &quot;!ext&quot;) is guaranteed to not generate data or when &quot;ext_data&quot; has been used to discard or merge it; otherwise it may hang. This is a limitation of libssh2 that hopefully would be removed in a future release, in the meantime you are advised to use read2 instead.</p> <h3>getc( [ext] )</h3>
<p>Reads and returns the next character from the selected stream.</p>
<p>Returns &quot;undef&quot; on error.</p>
<p>Note that due to some libssh2 quirks, the return value can be the empty string which may indicate an EOF condition (but not always!). See &quot;eof&quot;.</p> <h3>write ( buffer )</h3>
<p>Send the data in &quot;buffer&quot; through the channel. Returns number of bytes written, undef on failure.</p>
<p>In versions of this module prior to 0.57, when working in non-blocking mode, the would-block condition was signaled by returning &quot;LIBSSH2_ERROR_EAGAIN&quot; (a negative number) while leaving the session error status unset. From version 0.59, &quot;undef&quot; is returned and the session error status is set to &quot;LIBSSH2_ERROR_EAGAIN&quot; as for any other error.</p>
<p>In non-blocking mode, if &quot;write&quot; fails with a &quot;LIBSSH2_ERROR_EAGAIN&quot; error, no other operation must be invoked over any object in the same SSH session besides &quot;sock&quot; and blocking_directions.</p>
<p>Once the socket becomes ready again, the exact same former &quot;write&quot; call, with exactly the same arguments must be invoked.</p>
<p>Failing to do that would result in a corrupted SSH session. This is a limitation in libssh2.</p> <h3>flush ( [ ext ] )</h3>
<p>Discards the received but still unread data on the channel; if &quot;ext&quot; is present and set, discards data on the extended channel. Returns number of bytes discarded, &quot;undef&quot; on error.</p> <h3>exit_signal</h3>
<p>Returns the name of exit signal from the remote command.</p>
<p>In list context returns also the error message and a language tag, though as of libssh2 1.7.0, those values are always undef.</p>
<p>This method blocks until the remote side closes the channel.</p> <h3>exit_signal_number</h3>
<p>Converts the signal name to a signal number using the local mapping (which may be different to the remote one if the operating systems differ).</p> <h3>window_read</h3>
<p>Returns the number of bytes which the remote end may send without overflowing the window limit.</p>
<p>In list context it also returns the number of bytes that are immediately available for read and the size of the initial window.</p> <h3>window_write</h3>
<p>Returns the number of bytes which may be safely written to the channel without blocking at the SSH level. In list context it also returns the size of the initial window.</p>
<p>Note that this method doesn't take into account the TCP connection being used under the hood. Getting a positive integer back from this method does not guarantee that such number of bytes could be written to the channel without blocking the TCP connection.</p> <h3>receive_window_adjust (adjustment [, force])</h3>
<p>Adjust the channel receive window by the given &quot;adjustment&quot; bytes.</p>
<p>If the amount to be adjusted is less than &quot;LIBSSH2_CHANNEL_MINADJUST&quot; and force is false the adjustment amount will be queued for a later packet.</p>
<p>On success returns the new size of the receive window. On failure it returns &quot;undef&quot;.</p> <h2>SEE ALSO</h2>
<p>Net::SSH2.</p>
