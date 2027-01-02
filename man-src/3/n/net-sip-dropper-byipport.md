---
title: "Net::SIP::Dropper::ByIPPort(3)"
name: "net-sip-dropper-byipport"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-dropper-byipport/"
description: "Net::SIP::Dropper::ByIPPort – drops SIP messages based on senders IP and port"
---

<p>Net::SIP::Dropper::ByIPPort – drops SIP messages based on senders IP and port</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SIP::Dropper::ByIPPort;
    my $drop_by_ipport = Net::SIP::Dropper::ByIPPort-&gt;new(
        database =&gt; '/path/to/database.drop',
        methods =&gt; [ 'REGISTER', '...', '' ],
        attempts =&gt; 10,
        interval =&gt; 60,
    );
    my $dropper = Net::SIP::Dropper-&gt;new( cb =&gt; $drop_by_ipport );
    my $chain = Net::SIP::ReceiveChain-&gt;new([ $dropper, ... ]);</code></pre><h2>DESCRIPTION</h2>
<p>With &quot;Net::SIP::Dropper::ByIPPort&quot; one can drop packets, if too much packets are received from the same IP and port within a specific interval. This is to stop bad behaving clients.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is a hash with the following keys:</dd>
</dl> <dl> 
<dt>database</dt> 
<dd>Optional file name of database or callback for storing/retrieving the data. <p>If it is a callback it will be called with $callback-&gt;(\%data) to retrieve the data (%data will be updated) and &quot;$callback-&gt;(\%data,true)&quot; to save the data. No return value will be expected from the callback.</p> <p>%data contains the number of attempts from a specific IP, port at a specific time in the following format: &quot;$data{ip}{port}{time} = count&quot;</p> </dd> 
<dt>attempts</dt> 
<dd>After how many attempts within the specific interval the packet will be dropped. Argument is required.</dd> 
<dt>interval</dt> 
<dd>The interval for attempts. Argument is required.</dd> 
<dt>methods</dt> 
<dd>Optional argument to restrict dropping to specific methods. <p>Is array reference of method names, if one of the names is empty also responses will be considered. If not given all packets will be checked.</p> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>run ( PACKET, LEG, FROM )</dt> 
<dd>This method is called as a callback from the Net::SIP::Dropper object. It returns true if the packet should be dropped, e.g. if there are too much packets from the same ip,port within the given interval.</dd> 
<dt>expire</dt> 
<dd>This method is called from within &quot;run&quot; but can also be called by hand. It will expire all entries which are outside of the interval.</dd> 
<dt>savedb</dt> 
<dd>This method is called from &quot;expire&quot; and &quot;run&quot; for saving to the database after changes, but can be called by hand to, useful if you made manual changes using the &quot;data&quot; method.</dd> 
<dt>data</dt> 
<dd>This method gives access to the internal hash which stores the attempts. An attempt from a specific IP and port and a specific time (as int, like <b>time()</b> gives) will be added to <br/> &quot;$self-&gt;data-&gt;{ip}{port}{time}&quot;. <p>By manually manipulating the hash one can restrict a specific IP,port forever (just set time to a large value and add a high number of attempts) or even restrict access for the whole IP (all ports) until time by using a port number of 0.</p> <p>After changes to the data it is advised to call &quot;savedb&quot;.</p> </dd>
</dl>
