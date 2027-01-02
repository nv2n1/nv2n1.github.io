---
title: "MR::IProto::Cluster(3)"
name: "mr-iproto-cluster"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-cluster/"
description: "MR::IProto::Cluster – cluster of servers"
---

<p>MR::IProto::Cluster – cluster of servers</p> <h2>DESCRIPTION</h2>
<p>This class is used to implement balancing between several servers.</p> <h2>EXPORTED CONSTANTS</h2>
<dl> 
<dt>RR</dt> 
<dd>Round robin algorithm</dd> 
<dt>HASH</dt> 
<dd>Hashing algorithm using CRC32</dd> 
<dt>KETAMA</dt> 
<dd>Ketama algorithm</dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>balance</dt> 
<dd>Balancing algorithms. Possible values are constants: RR, HASH, KETAMA. Or their string analogs: 'round-robin', 'hash-crc32', 'ketama'.</dd> 
<dt>servers</dt> 
<dd>ArrayRef of MR::IProto::Cluster::Server.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>server( $key? )</dt> 
<dd>Get server from balancing using $key.</dd> 
<dt>timeout( $new? )</dt> 
<dd>Used to set $new timeout value to all servers. If argument is skipped and timeout is equal for all servers then returns it value, if timeout is different then returns undef.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MR::IProto, MR::IProto::Cluster::Server.</p>
