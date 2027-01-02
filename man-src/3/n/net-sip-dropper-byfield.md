---
title: "Net::SIP::Dropper::ByField(3)"
name: "net-sip-dropper-byfield"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-dropper-byfield/"
description: "Net::SIP::Dropper::ByField – drops SIP messages based on fields in SIP header"
---

<p>Net::SIP::Dropper::ByField – drops SIP messages based on fields in SIP header</p> <h2>SYNOPSIS</h2>
<pre><code>    my $drop_by_field = Net::SIP::Dropper::ByField-&gt;new(
        methods =&gt; [ 'REGISTER', '...', '' ],
        'From' =&gt; qr/sip(?:vicious|sscuser)/,
        'User-Agent' =&gt; qr/^friendly-scanner$/,
    );
    my $dropper = Net::SIP::Dropper-&gt;new( cb =&gt; $drop_by_field );
    my $chain = Net::SIP::ReceiveChain-&gt;new([ $dropper, ... ]);</code></pre><h2>DESCRIPTION</h2>
<p>With &quot;Net::SIP::Dropper::ByField&quot; one can drop packets based on the contents of the fields in the SIP header. This can be used to drop specific user agents.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is a hash with the following keys:</dd>
</dl> <dl> 
<dt>methods</dt> 
<dd>Optional argument to restrict dropping to specific methods. <p>Is array reference of method names, if one of the names is empty also responses will be considered. If not given all packets will be checked.</p> </dd> 
<dt>field-name</dt> 
<dd>Any argument other then &quot;methods&quot; will be considered a field name. The value is a callback given to &quot;invoke_callback&quot;, like for instance a Regexp.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>run ( PACKET, LEG, FROM )</dt> 
<dd>This method is called as a callback from the Net::SIP::Dropper object. It returns true if the packet should be dropped, e.g. if at least one of the in the constructor specified fields matches the specified value.</dd>
</dl>
