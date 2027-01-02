---
title: "Net::VNC(3)"
name: "net-vnc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-vnc/"
description: "Net::VNC – A simple VNC client"
---

<p>Net::VNC – A simple VNC client</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::VNC;
  my $vnc = Net::VNC-&gt;new({hostname =&gt; $hostname, password =&gt; $password});
  $vnc-&gt;depth(24);
  $vnc-&gt;login;
  print $vnc-&gt;name . ": " . $vnc-&gt;width . ' x ' . $vnc-&gt;height . "\n";
  my $image = $vnc-&gt;capture;
  $image-&gt;save("out.png");</code></pre><h2>DESCRIPTION</h2>
<p>Virtual Network Computing (VNC) is a desktop sharing system which uses the RFB (Remote FrameBuffer) protocol to remotely control another computer. This module acts as a VNC client and communicates to a VNC server using the RFB protocol, allowing you to capture the screen of the remote computer.</p>
<p>This module dies upon connection errors (with a timeout of 15 seconds) and protocol errors.</p>
<p>This implementation is based largely on the RFB Protocol Specification, &lt;http://www.realvnc.com/docs/rfbproto.pdf&gt;. That document has an error in the DES encryption description, which is clarified via &lt;http://www.vidarholen.net/contents/junk/vnc.html&gt;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor. Given a hostname and a password returns a Net::VNC object:</p>

<pre>  my $vnc = Net::VNC-&gt;new({hostname =&gt; $hostname, password =&gt; $password});
</pre>
<p>Optionally, you can also specify a port, which defaults to 5900. For ARD (Apple Remote Desktop) authentication you must also specify a username. You must also install Crypt::GCrypt::MPI and Crypt::Random.</p> <h3>login</h3>
<p>Logs into the remote computer:</p>

<pre>  $vnc-&gt;login;
</pre> <h3>name</h3>
<p>Returns the name of the remote computer:</p>

<pre>  print $vnc-&gt;name . &quot;: &quot; . $vnc-&gt;width . ' x ' . $vnc-&gt;height . &quot;\n&quot;;
</pre> <h3>width</h3>
<p>Returns the width of the remote screen:</p>

<pre>  print $vnc-&gt;name . &quot;: &quot; . $vnc-&gt;width . ' x ' . $vnc-&gt;height . &quot;\n&quot;;
</pre> <h3>height</h3>
<p>Returns the height of the remote screen:</p>

<pre>  print $vnc-&gt;name . &quot;: &quot; . $vnc-&gt;width . ' x ' . $vnc-&gt;height . &quot;\n&quot;;
</pre> <h3>capture</h3>
<p>Captures the screen of the remote computer, returning an Image::Imlib2 object:</p>

<pre>  my $image = $vnc-&gt;capture;
  $image-&gt;save(&quot;out.png&quot;);
</pre>
<p>You may call <b>capture()</b> multiple times. Each time, the $image buffer is overwritten with the updated screen. So, to create a series of ten screen shots:</p>

<pre>  for my $n (1..10) {
    my $filename = sprintf 'snapshot%02d.png', $n++;
    $vnc-&gt;capture()-&gt;save($filename);
    print &quot;Wrote $filename\n&quot;;
  }
</pre> <h3>depth</h3>
<p>Specify the bit depth for the screen. The supported choices are 24, 16 or 8. If unspecified, the server's default value is used. This property should be set before the call to <b>login()</b>.</p> <h3>save_bandwidth</h3>
<p>Accepts a boolean, defaults to false. Specifies whether to use more CPU-intensive algorithms to compress the VNC datastream. LAN or localhost connections may prefer to leave this false. This property should be set before the call to <b>login()</b>.</p> <h3>list_encodings</h3>
<p>Returns a list of encoding number/encoding name pairs. This can be used as a class method like so:</p>

<pre>   my %encodings = Net::VNC-&gt;list_encodings();
</pre> <h3>send_key_event_down</h3>
<p>Send a key down event. The keys are the same as the corresponding ASCII value. Other common keys:</p>

<pre>  BackSpace 0xff08
  Tab 0xff09
  Return or Enter 0xff0d
  Escape 0xff1b
  Insert 0xff63
  Delete 0xffff
  Home 0xff50
  End 0xff57
  Page Up 0xff55
  Page Down 0xff56
  Left 0xff51
  Up 0xff52
  Right 0xff53
  Down 0xff54
  F1 0xffbe
  F2 0xffbf
  F3 0xffc0
  F4 0xffc1
  ... ...
  F12 0xffc9
  Shift (left) 0xffe1
  Shift (right) 0xffe2
  Control (left) 0xffe3
  Control (right) 0xffe4
  Meta (left) 0xffe7
  Meta (right) 0xffe8
  Alt (left) 0xffe9
  Alt (right) 0xffea
  $vnc-&gt;send_key_event_down('A');
</pre> <h3>send_key_event_up</h3>
<p>Send a key up event:</p>

<pre>  $vnc-&gt;send_key_event_up('A');
</pre> <h3>send_key_event</h3>
<p>Send a key down event followed by a key up event:</p>

<pre>  $vnc-&gt;send_key_event('A');
</pre> <h3>send_key_event_string</h3>
<p>Send key events for every character in a string:</p>

<pre>  $vnc-&gt;send_key_event_string('Hello');
</pre> <h3>send_pointer_event( $button_mask, $x, $y )</h3>
<p>Send pointer event (usually a mouse). This is used to move the pointer or make clicks or drags.</p>
<p>It is easier to call the &quot;mouse_move&quot; or &lt;mouse_click&gt; methods instead.</p> <h3>mouse_move_to($x, $y)</h3>
<p>Send the pointer to the given position. The cursor instantly jumps there instead of smoothly moving to there.</p> <h3>mouse_click</h3>
<p>Click on current pointer position.</p> <h3>mouse_right_click</h3>
<p>Right-click on current pointer position.</p> <h2>BUGS AND LIMITATIONS</h2> <h3>Bit depth</h3>
<p>We do not yet support 8-bit true-colour mode, which is commonly supported by servers but is rarely employed by clients.</p> <h3>Byte order</h3>
<p>We have currently tested this package against servers with the same byte order as the client. This might break with a little-endian server/big-endian client or vice versa. We're working on tests for those latter cases. Testing and patching help would be appreciated.</p> <h3>Efficiency</h3>
<p>We've implemented a subset of the data compression algorithms supported by most VNC servers. We hope to add more of the high-compression transfer encodings in the future.</p> <h2>AUTHORS</h2>
<p>Leon Brocard acme@astray.com</p>
<p>Chris Dolan clotho@cpan.org</p>
<p>Apple Remote Desktop authentication based on LibVNCServer</p>
<p>Maurice Castro maurice@ipexchange.com.au</p>
<p>Many thanks for Foxtons Ltd for giving Leon the opportunity to write the original version of this module.</p>
<p>Copyright (C) 2006, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
