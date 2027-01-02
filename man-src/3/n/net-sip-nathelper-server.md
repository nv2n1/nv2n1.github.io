---
title: "Net::SIP::NATHelper::Server(3)"
name: "net-sip-nathelper-server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-nathelper-server/"
description: "Net::SIP::NATHelper::Server – server for Net::SIP::NATHelper::Client"
---

<p>Net::SIP::NATHelper::Server – server for Net::SIP::NATHelper::Client</p> <h2>DESCRIPTION</h2>
<p>This module is a wrapper around Net::SIP::NATHelper::Base and will receive it's instructions from Net::SIP::NATHelper::Client using RPC via sockets.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ HELPER ], @FDS )</dt> 
<dd>Will create an object which listens on all file descriptors given in FDS for RPC from clients. <p>If HELPER is given and a Net::SIP::NATHelper::Base object or derived it will be used, otherwise the helper will be created.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>do_command ( FD )</dt> 
<dd>Called when FD is available for reading. Calls <b>accept</b> on FD and reads the RPC packet from the resulting file descriptor, executes it and returns result back. <p>Currently implemented commands are &quot;allocate&quot;,&quot;activate&quot; and &quot;close&quot; which will map to the local methods <b>allocate_sockets</b>, <b>activate_session</b> and <b>close_session</b>.</p> <p>One might redefine or add commands by changing &quot;$self-&gt;{commands}&quot;. The key of this hash reference is the command name and the value is the callback.</p> <p>Unknown commands will be ignored, e.g nothing returned.</p> </dd> 
<dt>loop</dt> 
<dd>This will loop over all file descriptors it gets from <b>callbacks</b> in Net::SIP::NATHelper::Base and the file descriptors for the RPC sockets. <p>When file descriptors gets available for reading it will execute the callbacks, e.g. forward the RTP data or call <b>do_command</b>. In regular intervals it will call <b>expire</b> from Net::SIP::NATHelper::Base to expire the RTP sockets and sessions.</p> </dd> 
<dt>allocate_sockets ( ... )</dt> 
<dd>Calls <b>allocate_sockets</b> of the local Net::SIP::NATHelper::Base object. Takes and returns the same arguments.</dd> 
<dt>activate_session ( ... )</dt> 
<dd>Calls <b>activate_session</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns 1 if the session was newly activated, -1 if it was activated before and false if activation failed. Updates callbacks into the event loop.</dd> 
<dt>close_session ( ... )</dt> 
<dd>Calls <b>activate_session</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns the number of closed sessions. Updates callbacks into the event loop.</dd> 
<dt>expire ( ... )</dt> 
<dd>Calls <b>expire</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns the number of expired sessions. Updates callbacks into the event loop if necessary.</dd>
</dl> <h2>BUGS</h2>
<p>The local event loop should be pluggable, so that other implementations could be used. Right now it's a hard coded loop using select.</p>
