---
title: "Asterisk::Outgoing(3)"
name: "asterisk-outgoing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asterisk-outgoing/"
description: "Asterisk::Outgoing – Create outgoing call queue file"
---

<p>Asterisk::Outgoing – Create outgoing call queue file</p> <h2>SYNOPSIS</h2>
<pre><code>use Asterisk::Outgoing;
my $out = new Asterisk::Outgoing;
$out-&gt;setvariable('Channel', 'Zap/1/');
$out-&gt;setvariable('MaxRetries', 0);
$out-&gt;setvariable('RetryTime', 60);
$out-&gt;setvariable('WaitTime', 60);
$out-&gt;setvariable('Application', 'Playback');
$out-&gt;setvariable('Data', 'beep');
$out-&gt;create_outgoing;</code></pre>
