---
title: "nvmf_discovery_log(2)"
name: "nvmf_discovery_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_discovery_log/"
description: "struct nvmf_discovery_log – Discovery Log Page (Log Identifier 70h)"
---

<p>struct nvmf_discovery_log – Discovery Log Page (Log Identifier 70h)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_discovery_log {
__le64 genctr;
__le64 numrec;
__le16 recfmt;
__u8 rsvd14[1006];
struct nvmf_disc_log_entry entries[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>genctr</dt> 
<dd>Generation Counter (GENCTR): Indicates the version of the discovery information, starting at a value of 0h. For each change in the Discovery Log Page, this counter is incremented by one. If the value of this field is FFFFFFFF_FFFFFFFFh, then the field shall be cleared to 0h when incremented (i.e., rolls over to 0h).</dd> 
<dt>numrec</dt> 
<dd>Number of Records (NUMREC): Indicates the number of records contained in the log.</dd> 
<dt>recfmt</dt> 
<dd>Record Format (RECFMT): Specifies the format of the Discovery Log Page. If a new format is defined, this value is incremented by one. The format of the record specified in this definition shall be 0h.</dd> 
<dt>rsvd14</dt> 
<dd>Reserved</dd> 
<dt>entries</dt> 
<dd>Discovery Log Page Entries - see <i>struct nvmf_disc_log_entry</i>.</dd>
</dl>
