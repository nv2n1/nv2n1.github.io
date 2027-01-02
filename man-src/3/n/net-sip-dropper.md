---
title: "Net::SIP::Dropper(3)"
name: "net-sip-dropper"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-dropper/"
description: "Net::SIP::Dropper – drops SIP messages based on callback"
---

<p>Net::SIP::Dropper – drops SIP messages based on callback</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SIP::Dropper::ByIPPort;
    my $drop_by_ipport = Net::SIP::Dropper::ByIPPort-&gt;new(
        database =&gt; '/path/to/database.drop',
        methods =&gt; [ 'REGISTER', '...', '' ],
        attempts =&gt; 10,
        interval =&gt; 60,
    );
    use Net::SIP::Dropper::ByField;
    my $drop_by_field = Net::SIP::Dropper::ByField-&gt;new(
        methods =&gt; [ 'REGISTER', '...', '' ],
        'From' =&gt; qr/sip(?:vicious|sscuser)/,
        'User-Agent' =&gt; qr/^friendly-scanner$/,
    );
    my $drop_subscribe = sub {
        my ($packet,$leg,$from) = @_;
        # drop all subscribe requests and responses
        return $packet-&gt;method eq 'SUBSCRIBE' ? 1:0;
    };
    my $dropper = Net::SIP::Dropper-&gt;new(
        cbs =&gt; [ $drop_by_ipport, $drop_by_field, $drop_subscribe ]);
    my $chain = Net::SIP::ReceiveChain-&gt;new(
        [ $dropper, ... ]
    );</code></pre><h2>DESCRIPTION</h2>
<p>Drops messages. This means, does no further processing in the Net::SIP chain and does not send something back if the incoming message match the settings.</p>
<p>Some useful droppers are defined in Net::SIP::Dropper::ByIpPort and Net::SIP::Dropper::ByField.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is a hash with key &quot;cb&quot; <i>or</i> &quot;cbs&quot;. &quot;cb&quot; is a single callback to be processed, &quot;cbs&quot; is an arrayref with callbacks. If one of the callbacks returns true the message will be dropped. If all callbacks return false the message will be forwarded in the chain. <p>Returns a new dropper object to be used in the chain.</p> </dd>
</dl>
