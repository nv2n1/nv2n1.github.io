---
title: "File::KDBX::Key::YubiKey(3)"
name: "file-kdbx-key-yubikey"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-key-yubikey/"
description: "File::KDBX::Key::YubiKey – A Yubico challenge-response key"
---

<p>File::KDBX::Key::YubiKey – A Yubico challenge-response key</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Key::YubiKey;
    use File::KDBX;
    my $yubikey = File::KDBX::Key::YubiKey-&gt;new(%attributes);
    my $kdbx = File::KDBX-&gt;load_file('database.kdbx', $yubikey);
    # OR
    my $kdbx = File::KDBX-&gt;load_file('database.kdbx', ['password', $yubikey]);
    # Scan for USB YubiKeys:
    my ($first_key, @other_keys) = File::KDBX::Key::YubiKey-&gt;scan;
    my $response = $first_key-&gt;challenge('hello');</code></pre><h2>DESCRIPTION</h2>
<p>A File::KDBX::Key::YubiKey is a type of challenge-response key. This module follows the KeePassXC-style challenge-response implementation, so this might not work at all with incompatible challenge-response implementations (e.g. KeeChallenge).</p>
<p>Inherets methods and attributes from File::KDBX::Key::ChallengeResponse.</p>
<p>To use this type of key to secure a File::KDBX database, you also need to install the YubiKey Personalization Tool (CLI) &lt;https://developers.yubico.com/yubikey-personalization/&gt; and configure at least one of the slots on your YubiKey for HMAC-SHA1 challenge response mode. You can use the YubiKey Personalization Tool GUI to do this.</p>
<p>See &lt;https://keepassxc.org/docs/#faq-yubikey-howto&gt; for more information.</p> <h2>ATTRIBUTES</h2> <h3>device</h3>
<pre>    $device = $key-&gt;device($device);
</pre>
<p>Get or set the device number, which is the index number starting and incrementing from zero assigned to the YubiKey device. If there is only one detected YubiKey device, its number is 0.</p>
<p>Defaults to 0.</p> <h3>slot</h3>
<pre>    $slot = $key-&gt;slot($slot);
</pre>
<p>Get or set the slot number, which is a number starting and incrementing from one. A YubiKey can have multiple slots (often just two) which can be independently configured.</p>
<p>Defaults to 1.</p> <h3>timeout</h3>
<pre>    $timeout = $key-&gt;timeout($timeout);
</pre>
<p>Get or set the timeout, in seconds. If the challenge takes longer than this, the challenge will be cancelled and an error is thrown.</p>
<p>If the timeout is zero, the challenge is non-blocking; an error is thrown if the challenge would block. If the timeout is negative, timeout is disabled and the challenge will block forever or until a response is received.</p>
<p>Defaults to 0.</p> <h3>pre_challenge</h3>
<pre>    $callback = $key-&gt;pre_challenge($callback);
</pre>
<p>Get or set a callback function that will be called immediately before any challenge is issued. This might be used to prompt the user so they are aware that they are expected to interact with their YubiKey.</p>

<pre>    $key-&gt;pre_challenge(sub {
        my ($key, $challenge) = @_;
        if ($key-&gt;requires_interaction) {
            say 'Please touch your key device to proceed with decrypting your KDBX file.';
        }
        say 'Key: ', $key-&gt;name;
        if (0 &lt; $key-&gt;timeout) {
            say 'Key access request expires: ' . localtime(time + $key-&gt;timeout);
        }
    });
</pre>
<p>You can throw from this subroutine to abort the challenge. If the challenge is part of loading or dumping a KDBX database, the entire load/dump will be aborted.</p> <h3>post_challenge</h3>
<pre>    $callback = $key-&gt;post_challenge($callback);
</pre>
<p>Get or set a callback function that will be called immediately after a challenge response has been received.</p>
<p>You can throw from this subroutine to abort the challenge. If the challenge is part of loading or dumping a KDBX database, the entire load/dump will be aborted.</p> <h3>ykchalresp</h3>
<pre>    $program = $key-&gt;ykchalresp;
</pre>
<p>Get or set the <b><a href="/docs/linux/man/1-ykchalresp/">ykchalresp</a></b>(1) program name or filepath. Defaults to $ENV{YKCHALRESP} or &quot;ykchalresp&quot;.</p> <h3>ykinfo</h3>
<pre>    $program = $key-&gt;ykinfo;
</pre>
<p>Get or set the <b><a href="/docs/linux/man/1-ykinfo/">ykinfo</a></b>(1) program name or filepath. Defaults to $ENV{YKINFO} or &quot;ykinfo&quot;.</p> <h2>METHODS</h2> <h3>scan</h3>
<pre>    @keys = File::KDBX::Key::YubiKey-&gt;scan(%options);
</pre>
<p>Find connected, configured YubiKeys that are capable of responding to a challenge. This can take several seconds.</p>
<p>Options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;limit&quot; - Scan for only up to this many YubiKeys (default: 4)</dd>
</dl>
<p>Other options are passed as-is as attributes to the key constructors of found keys (if any).</p> <h3>serial</h3>
<p>Get the device serial number, as a number, or &quot;undef&quot; if there is no such device.</p> <h3>version</h3>
<p>Get the device firmware version (or &quot;undef&quot;).</p> <h3>touch_level</h3>
<p>Get the &quot;touch level&quot; value for the device associated with this key (or &quot;undef&quot;).</p> <h3>vendor_id</h3> <h3>product_id</h3>
<p>Get the vendor ID or product ID for the device associated with this key (or &quot;undef&quot;).</p> <h3>name</h3>
<pre>    $name = $key-&gt;name;
</pre>
<p>Get a human-readable string identifying the YubiKey (or &quot;undef&quot;).</p> <h3>requires_interaction</h3>
<p>Get whether or not the key requires interaction (e.g. a touch) to provide a challenge response (or &quot;undef&quot;).</p> <h2>ENVIRONMENT</h2>
<ul> <li>&quot;YKCHALRESP&quot; - Path to the <b><a href="/docs/linux/man/1-ykchalresp/">ykchalresp</a></b>(1) program</li> <li>&quot;YKINFO&quot; - Path to the <b><a href="/docs/linux/man/1-ykinfo/">ykinfo</a></b>(1) program</li> <li>&quot;YKCHALRESP_FLAGS&quot; - Extra arguments to the <b><a href="/docs/linux/man/1-ykchalresp/">ykchalresp</a>(1)</b> program</li> <li>&quot;YKINFO_FLAGS&quot; - Extra arguments to the <b><a href="/docs/linux/man/1-ykinfo/">ykinfo</a>(1)</b> program</li>
</ul>
<p><b>YubiKey</b> searches for these programs in the same way perl typically searches for executables (using the &quot;PATH&quot; environment variable on many platforms). If the programs aren't installed normally, or if you want to override the default programs, these environment variables can be used.</p> <h2>CAVEATS</h2>
<p>This doesn't work yet on Windows, probably. The hangup is pretty silly: IPC. Theoretically it would work if &quot;run_forked&quot; from IPC::Cmd worked in Windows, but it probably doesn't. I spent a couple hours applying various quirks to IPC::Open3 and IPC::Cmd implementations but never quite got it to worked reliably without deadlocks. Maybe I'll revisit this later. Hit me up so I know if there's interest.</p>
<p>It would also be possible to implement this as an XS module that incorporated ykcore, using libusb-1 which would probably make it more portable with Windows. Perhaps if I get around to it.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
