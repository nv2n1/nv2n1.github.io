---
title: "pcap-savefile(5)"
name: "pcap-savefile"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pcap-savefile/"
description: "pcap-savefile – libpcap savefile format"
---

<p>pcap-savefile – libpcap savefile format</p> <h2>DESCRIPTION</h2>
<p>NOTE: applications and libraries should, if possible, use libpcap to read savefiles, rather than having their own code to read savefiles. If, in the future, a new file format is supported by libpcap, applications and libraries using libpcap to read savefiles will be able to read the new format of savefiles, but applications and libraries using their own code to read savefiles will have to be changed to support the new file format.</p>
<p>``Savefiles'' read and written by libpcap and applications using libpcap start with a per-file header. The format of the per-file header is:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Magic number</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Major version</td> <td style="text-align: center;">Minor version</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Reserved1</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Reserved2</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center;">Snapshot length</td> </tr> <tr> <td colspan="2" style="text-align: center;">Link-layer header type and additional information</td> </tr>
</table> <p>The per-file header length is 24 octets.</p>
<p>All fields in the per-file header are in the byte order of the host writing the file. Normally, the first field in the per-file header is a 4-byte magic number, with the value <b>0xa1b2c3d4</b>. The magic number, when read by a host with the same byte order as the host that wrote the file, will have the value <b>0xa1b2c3d4</b>, and, when read by a host with the opposite byte order as the host that wrote the file, will have the value <b>0xd4c3b2a1</b>. That allows software reading the file to determine whether the byte order of the host that wrote the file is the same as the byte order of the host on which the file is being read, and thus whether the values in the per-file and per-packet headers need to be byte-swapped.</p>
<p>If the magic number has the value <b>0xa1b23c4d</b> (with the two nibbles of the two lower-order bytes of the magic number swapped), which would be read as <b>0xa1b23c4d</b> by a host with the same byte order as the host that wrote the file and as <b>0x4d3cb2a1</b> by a host with the opposite byte order as the host that wrote the file, the file format is the same as for regular files, except that the time stamps for packets are given in seconds and nanoseconds rather than seconds and microseconds.</p>
<p>Following this are:</p>
<dl> 
 
<dd>A 2-byte file format major version number; the current version number is 2 (big-endian 0x00 0x02 or little-endian 0x02 0x00).</dd> 
 
<dd>A 2-byte file format minor version number; the current version number is 4 (big-endian 0x00 0x04 or little-endian 0x04 0x00).</dd> 
 
<dd>A 4-byte not used - SHOULD be filled with 0 by pcap file writers, and MUST be ignored by pcap file readers. This value was documented by some older implementations as &quot;gmt to local correction&quot; or &quot;time zone offset&quot;. Some older pcap file writers stored non-zero values in this field.</dd> 
 
<dd>A 4-byte not used - SHOULD be filled with 0 by pcap file writers, and MUST be ignored by pcap file readers. This value was documented by some older implementations as &quot;accuracy of timestamps&quot;. Some older pcap file writers stored non-zero values in this field.</dd> 
 
<dd>A 4-byte number giving the &quot;snapshot length&quot; of the capture; packets longer than the snapshot length are truncated to the snapshot length, so that, if the snapshot length is <i>N</i>, only the first <i>N</i> bytes of a packet longer than <i>N</i> bytes will be saved in the capture.</dd> 
 
<dd>A 4-byte number giving the link-layer header type for packets in the capture and optional additional information.</dd> 
 
<dd>This format of this field is:</dd>
</dl>

<pre>                     1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|FCS len|R|P|     Reserved3     |        Link-layer type        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</pre>
<dl> 
 
<dd>The field is shown as if it were in the byte order of the host reading or writing the file, with bit 0 being the most-significant bit of the field and bit 31 being the least-significant bit of the field.</dd> 
 
<dd>Link-layer type (16 bits): A 16-bit value giving the link-layer header type for packets in the file; see <b><a href="/docs/linux/man/7-pcap-linktype/">pcap-linktype</a></b>(7) for the <b>LINKTYPE_</b> values that can appear in this field.</dd> 
 
<dd>Reserved3 (10 bits): not used - MUST be set to zero by pcap writers, and MUST NOT be interpreted by pcap readers; a reader SHOULD treat a non-zero value as an error.</dd> 
 
<dd>P (1 bit): A bit that, if set, indicates that the Frame Check Sequence (FCS) length value is present and, if not set, indicates that the FCS value is not present.</dd> 
 
<dd>R (1 bit): not used - MUST be set to zero by pcap writers, and MUST NOT be interpreted by pcap readers; a reader SHOULD treat a non-zero value as an error.</dd> 
 
<dd>FCS len (4 bits): A 4-bit unsigned value giving the number of 16-bit (2-octet) words of FCS that are appended to each packet, if the P bit is set; if the P bit is not set, and the FCS length is not indicated by the link-layer type value, the FCS length is unknown. The valid values of the FCS len field are between 0 and 15; Ethernet, for example, would have an FCS length value of 2, corresponding to a 4-octet FCS.</dd>
</dl>
<p>Following the per-file header are zero or more packets; each packet begins with a per-packet header, which is immediately followed by the raw packet data. The format of the per-packet header is:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Time stamp, seconds value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Time stamp, microseconds or nanoseconds value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Length of captured packet data</td> </tr> <tr> <td style="text-align: center;">Un-truncated length of the packet data</td> </tr>
</table> <p>The per-packet header length is 16 octets.</p>
<p>All fields in the per-packet header are in the byte order of the host writing the file. The per-packet header begins with a time stamp giving the approximate time the packet was captured; the time stamp consists of a 4-byte value, giving the time in seconds since January 1, 1970, 00:00:00 UTC, followed by a 4-byte value, giving the time in microseconds or nanoseconds since that second, depending on the magic number in the file header. Following that are a 4-byte value giving the number of bytes of captured data that follow the per-packet header and a 4-byte value giving the number of bytes that would have been present had the packet not been truncated by the snapshot length. The two lengths will be equal if the number of bytes of packet data are less than or equal to the snapshot length.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP)</p>
