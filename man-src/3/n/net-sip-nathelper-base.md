---
title: "Net::SIP::NATHelper::Base(3)"
name: "net-sip-nathelper-base"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-nathelper-base/"
description: "Net::SIP::NATHelper::Base – rewrite SDP and transport RTP for NAT"
---

<p>Net::SIP::NATHelper::Base – rewrite SDP and transport RTP for NAT</p> <h2>DESCRIPTION</h2>
<p>This module helps with doing NAT. It is implicitly used in <b>do_nat</b> from Net::SIP::StatelessProxy.</p>
<p>It cares about the rewriting the SDP bodies, forwarding RTP data for active sessions and expiring sessions.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>Creates a new object. %ARGS can be of:</dd>
</dl> <dl> 
<dt>max_sockets N</dt> 
<dd>Restricts the maximum number of sockets allocated inside the object to N.</dd> 
<dt>max_sockets_in_group N</dt> 
<dd>Restricts the maximum number of sockets allocated for a single socket group (e.g. a single call to <b>get_rtp_sockets</b>) to N.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>allocate_sockets ( NAT_BASIC,SIDE,ADDR,MEDIA )</dt> 
<dd>This is called to allocate new local sockets for MEDIA. MEDIA is a \@list of specifications like you get from <b>get_media</b> in Net::SIP::SDP. ADDR is the local address, where the sockets should be allocated. <p>NAT_BASIC consists of &quot;&lt;[ CALLID, CSEQ, IDFROM, IDTO, URI_FROM, URI_TO ]&quot;&gt;.</p> <p>IDFROM and IDTO represent the sides of the session, while SIDE helps to pick the right side for allocation, e.g. if SIDE is 0 the sockets will be allocated on the IDFROM side, if it is 1 it will be on the IDTO side. Thus for Requests SIDE will be 0, while for responses it will be 1.</p> <p>CALLID and CSEQ are used to identify the SIP transaction, for which the NAT will be done, while IDSIDE is either IDFROM or IDTO (see below) depending on the side, where the packet came in.</p> <p>URI_FROM and URI_TO are primarily for information.</p> <p>The methode will return the \@list of new media in the format needed by <b>replace_media_listen</b> in Net::SIP::SDP, e.g tuples of &quot;[ip,base_port]&quot;.</p> <p>If the allocation of sockets failed (because of resource constraints) it will return undef. This will usually cause the caller do simply not forward the packet and wait for the reetransmit (at least for UDP).</p> </dd> 
<dt>activate_session ( NAT_BASIC ,[\%PARAM] )</dt> 
<dd>NAT_BASIC is as described in &quot;allocate_sockets&quot; Activates a session in the transaction defined by CALLID,CSEQ. This will cause all sessions for older transactions in the same call (identified by CALLID) to shut down. <p>IDFROM and IDTO represent the sides of the session, e.g. for the activation to succeed there had to be an <b>allocate_sockets</b> call for each of these sides.</p> <p>PARAM is an optional hash reference. If given it will be added as user information to the new session and given back in the information hash returned by close_session etc. URI_FROM and URI_TO will be added to PARAM as &quot;uri_from&quot; and &quot;uri_to&quot;.</p> <p>The method returns two items: The first is information about the session like returned in close_session, the second is a flag, which is true, if the activation was for an already astablished session.</p> <p>The method is usually called whenever a SDP body is given and on ACK requests.</p> </dd> 
<dt>close_session ( NAT_BASIC )</dt> 
<dd>NAT_BASIC is as described before. <p>This will cause the close of the session described by the arguments (which have the same meaning like in <b>activate_session</b>). Usually called for BYE or CANCEL requests. For CANCEL it will be called with CSEQ (because it should cancel a specific transaction) while for BYE it will called with CSEQ undef, because it should end all sessions in this call.</p> <p>It will return a list with infos about all closed sessions. Each of these infos is a reference to a hash with the following items:</p> </dd>
</dl> <dl> 
<dt>callid</dt> 
 
<dt>cseq</dt> 
 
<dt>idfrom</dt> 
 
<dt>idto</dt> 
 
<dt>bytes_from - number of bytes received on the 'from' side</dt> 
 
<dt>bytes_to - number of bytes received on the 'to' side</dt> 
 
<dt>from - space delimited list of &quot;ip:port/range&quot; for the media on the 'from' side</dt> 
 
<dt>to - same for the 'to' side</dt> 
 
<dt>created - &quot;time_t&quot; when the session was created</dt> 

</dl> <p>Stateless proxies should forward the packet even if the session did not exist, because the packet might be a retransmit referring to an already closed session.</p> <dl> 
<dt>expire ( [ %ARGS ] )</dt> 
<dd>This causes the sessions and sockets to expire. It will return a list with a hash for each expired session. See close_session for details on the returned information. <p>With %ARGS the behavior can be customized:</p> </dd>
</dl> <dl> 
<dt>time</dt> 
<dd>Current time, can be given to save system call for getting current time.</dd> 
<dt>unused</dt> 
<dd>Expire time for unused sockets. Default ist 180, e.g. 3 minutes.</dd> 
<dt>active</dt> 
<dd>Expire time for active sessions. Default to 30 seconds. If no data gets transferred through the session for &quot;active&quot; seconds the session will be closed.</dd> 
<dt>closed</dt> 
<dd>Expire time for closed sessions, i.e. the time after which the sockets from a closed (replaced) session will be closed too. They are usually kept open a short time in case packets are still in transit. Default to 1 second.</dd>
</dl> 
<dl> 
<dt>callbacks</dt> 
<dd>This will return a list (not a reference) of &quot;[cbid,fd,callback]&quot; pairs, where fd is the file descriptor of the socket and callback is a callback for <b>invoke_callback</b> in Net::SIP::Util. cbid is a uniq id for each callback so that one get compare the result from different calls to callbacks and see, what changed. <p>Each of these callbacks should be invoked once the file descriptor gets readable and the callback will then forward the received packet to the other side of the session.</p> </dd> 
<dt>sessions ( [ CALLBACK ] )</dt> 
<dd>This will call CALLBACK on all sessions and return an array containing the results of the callbacks together. If no CALLBACK is given it will return all session objects. <p>To use this function you might need to know the interna of the session objects (see source code), but in most cases it is enough to know, that session objects have a method info_as_hash which will return infos about the session as hash like described in close_session.</p> </dd> 
<dt>get_rtp_sockets ( NEW_ADDR, @MEDIA )</dt> 
<dd>Allocates sockets for on address NEW_ADDR for @MEDIA. @MEDIA is in the format given by <b>get_media</b> in Net::SIP::SDP. <p>Returns reference to array of allocated media, each item in the array is &quot;[ ADDR,BASE_PORT,\@SOCKS,\@TARGETS ]&quot;, where ADDR is NEW_ADDR, BASE_PORT the base port for the allocated sockets, @SOCKS the allocated sockets and @TARGETS the &quot;sockaddr&quot; of the original targets, e.g. where it needs to forward the data received on the sockets.</p> <p>If not all necssary sockets could be allocated it will allocate none and return &quot;()&quot;.</p> <p>This method might be redefined to better control resource allocation or to cache temporally unused resources together with unget_rtp_sockets.</p> </dd> 
<dt>unget_rtp_sockets ( NEW_MEDIA )</dt> 
<dd>Will take resources back. NEW_MEDIA is the result from <b>get_rtp_sockets</b>. Returns nothing. <p>Together with get_rtp_sockets it could be redefined to not destroy resources but to cache them for future use.</p> </dd> 
<dt>dump</dt> 
<dd>This method is used for debugging only. It will return a string with information about all calls within this nathelper and all sessions and allocated sockets within the calls.</dd> 
<dt>number_of_calls</dt> 
<dd>Returns the number of calls within the nathelper. This vaalue has not much association with the result of <b>callbacks</b> because there might be inactive sockets (not yet or no longer in active session) which don't affect the result of <b>callbacks</b>. <p>This value can be used to determine if <b>expire</b> needs to be called at all.</p> </dd>
</dl>
