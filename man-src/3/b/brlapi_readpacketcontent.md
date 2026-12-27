---
title: "brlapi_readpacketcontent(3)"
name: "brlapi_readpacketcontent"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_readpacketcontent/"
description: "brlapi_protocol – BrlAPI's protocol"
---

<p>brlapi_protocol – BrlAPI's protocol</p>
<p> <br/> - Instructions and constants for <i>BrlAPI</i> 's protocol.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_header_t struct brlapi_versionPacket_t struct brlapi_authClientPacket_t struct brlapi_authServerPacket_t struct brlapi_errorPacket_t struct brlapi_getDriverSpecificModePacket_t struct brlapi_writeArgumentsPacket_t struct brlapi_paramValuePacket_t struct brlapi_paramRequestPacket_t union brlapi_packet_t</p><h3>Macros</h3><pre><code>#define BRLAPI_PROTOCOL_VERSION ((uint32_t) 8) /** Communication protocol version */
#define BRLAPI_MAXPACKETSIZE 4096
#define BRLAPI_PACKET_VERSION 'v'
#define BRLAPI_PACKET_AUTH 'a'
#define BRLAPI_PACKET_GETDRIVERNAME 'n'
#define BRLAPI_PACKET_GETMODELID 'd'
#define BRLAPI_PACKET_GETDISPLAYSIZE 's'
#define BRLAPI_PACKET_ENTERTTYMODE 't'
#define BRLAPI_PACKET_SETFOCUS 'F'
#define BRLAPI_PACKET_LEAVETTYMODE 'L'
#define BRLAPI_PACKET_KEY 'k'
#define BRLAPI_PACKET_IGNOREKEYRANGES 'm'
#define BRLAPI_PACKET_ACCEPTKEYRANGES 'u'
#define BRLAPI_PACKET_WRITE 'w'
#define BRLAPI_PACKET_ENTERRAWMODE '*'
#define BRLAPI_PACKET_LEAVERAWMODE '#'
#define BRLAPI_PACKET_PACKET 'p'
#define BRLAPI_PACKET_ACK 'A'
#define BRLAPI_PACKET_ERROR 'e'
#define BRLAPI_PACKET_EXCEPTION 'E'
#define BRLAPI_PACKET_SUSPENDDRIVER 'S'
#define BRLAPI_PACKET_RESUMEDRIVER 'R'
#define BRLAPI_PACKET_SYNCHRONIZE 'Z'
#define BRLAPI_PACKET_PARAM_VALUE (('P'&lt;&lt;8) + 'V')
#define BRLAPI_PACKET_PARAM_REQUEST (('P'&lt;&lt;8) + 'R')
#define BRLAPI_PACKET_PARAM_UPDATE (('P'&lt;&lt;8) + 'U')
#define BRLAPI_DEVICE_MAGIC (0xdeadbeefL)
#define BRLAPI_HEADERSIZE sizeof(brlapi_header_t)
#define BRLAPI_AUTH_NONE 'N'
#define BRLAPI_AUTH_KEY 'K'
#define BRLAPI_AUTH_CRED 'C'
#define BRLAPI_WF_DISPLAYNUMBER 0X01
#define BRLAPI_WF_REGION 0X02
#define BRLAPI_WF_TEXT 0X04
#define BRLAPI_WF_ATTR_AND 0X08
#define BRLAPI_WF_ATTR_OR 0X10
#define BRLAPI_WF_CURSOR 0X20
#define BRLAPI_WF_CHARSET 0X40
#define BRLAPI_PVF_GLOBAL 0X01 /** Value is the global value */
#define BRLAPI_MAXPARAMSIZE (BRLAPI_MAXPACKETSIZE - (sizeof(uint32_t) + sizeof(brlapi_param_t) + 2*sizeof(uint32_t)))
#define BRLAPI_PARAMF_GET 0X100 /** Get current parameter value */
#define BRLAPI_PARAMF_SUBSCRIBE 0X200 /** Subscribe to parameter updates */
#define BRLAPI_PARAMF_UNSUBSCRIBE 0X400 /** Unsubscribe from parameter updates */</code></pre><h3>Functions</h3><pre><code>ssize_t brlapi_writePacket (brlapi_fileDescriptor fd, brlapi_packetType_t type, const void *buf, size_t size)
ssize_t brlapi_readPacketHeader (brlapi_fileDescriptor fd, brlapi_packetType_t *packetType)
ssize_t brlapi_readPacketContent (brlapi_fileDescriptor fd, size_t packetSize, void *buf, size_t bufSize)
ssize_t brlapi_readPacket (brlapi_fileDescriptor fd, brlapi_packetType_t *type, void *buf, size_t size)</code></pre><h3>Variables</h3><p>pthread_mutex_t brlapi_fd_mutex</p><h2>Detailed Description</h2>
<p>These are defines for the protocol between <i>BrlAPI</i> 's server and clients. Understanding is not needed to use the <i>BrlAPI</i> library, so reading this is not needed unless really wanting to connect to <i>BrlAPI</i> without <i>BrlAPI</i> 's library.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_AUTH_CRED 'C'</h3>
<p>Explicit socket credentials authorization</p> <h3>#define BRLAPI_AUTH_KEY 'K'</h3>
<p>Key authorization</p> <h3>#define BRLAPI_AUTH_NONE 'N'</h3>
<p>No or implicit authorization</p> <h3>#define BRLAPI_DEVICE_MAGIC (0xdeadbeefL)</h3>
<p>Magic number to give when sending a BRLPACKET_ENTERRAWMODE or BRLPACKET_SUSPEND packet</p> <h3>#define BRLAPI_HEADERSIZE sizeof(<b>brlapi_header_t</b>)</h3>
<p>Size of packet headers</p> <h3>#define BRLAPI_MAXPACKETSIZE 4096</h3>
<p>Maximum packet size for packets exchanged on sockets and with braille terminal</p> <h3>#define BRLAPI_MAXPARAMSIZE (<b>BRLAPI_MAXPACKETSIZE</b> - (sizeof(uint32_t) + sizeof(<b>brlapi_param_t</b>) + 2*sizeof(uint32_t)))</h3> <h3>#define BRLAPI_PACKET_ACCEPTKEYRANGES 'u'</h3>
<p>Unmask key ranges</p> <h3>#define BRLAPI_PACKET_ACK 'A'</h3>
<p>Acknowledgement</p> <h3>#define BRLAPI_PACKET_AUTH 'a'</h3>
<p>Authorization</p> <h3>#define BRLAPI_PACKET_ENTERRAWMODE '*'</h3>
<p>Enter in raw mode</p> <h3>#define BRLAPI_PACKET_ENTERTTYMODE 't'</h3>
<p>Asks for a specified tty</p> <h3>#define BRLAPI_PACKET_ERROR 'e'</h3>
<p>non-fatal error</p> <h3>#define BRLAPI_PACKET_EXCEPTION 'E'</h3>
<p>Exception</p> <h3>#define BRLAPI_PACKET_GETDISPLAYSIZE 's'</h3>
<p>Dimensions of brl display</p> <h3>#define BRLAPI_PACKET_GETDRIVERNAME 'n'</h3>
<p>Ask which driver is used</p> <h3>#define BRLAPI_PACKET_GETMODELID 'd'</h3>
<p>Ask which model is used</p> <h3>#define BRLAPI_PACKET_IGNOREKEYRANGES 'm'</h3>
<p>Mask key ranges</p> <h3>#define BRLAPI_PACKET_KEY 'k'</h3>
<p>Braille key</p> <h3>#define BRLAPI_PACKET_LEAVERAWMODE '#'</h3>
<p>Leave raw mode</p> <h3>#define BRLAPI_PACKET_LEAVETTYMODE 'L'</h3>
<p>Release the tty</p> <h3>#define BRLAPI_PACKET_PACKET 'p'</h3>
<p>Raw packets</p> <h3>#define BRLAPI_PACKET_PARAM_REQUEST (('P'&lt;&lt;8) + 'R')</h3>
<p>Parameter request</p> <h3>#define BRLAPI_PACKET_PARAM_UPDATE (('P'&lt;&lt;8) + 'U')</h3>
<p>Parameter update</p> <h3>#define BRLAPI_PACKET_PARAM_VALUE (('P'&lt;&lt;8) + 'V')</h3>
<p>Parameter value</p> <h3>#define BRLAPI_PACKET_RESUMEDRIVER 'R'</h3>
<p>Resume driver</p> <h3>#define BRLAPI_PACKET_SETFOCUS 'F'</h3>
<p>Set current tty focus</p> <h3>#define BRLAPI_PACKET_SUSPENDDRIVER 'S'</h3>
<p>Suspend driver</p> <h3>#define BRLAPI_PACKET_SYNCHRONIZE 'Z'</h3>
<p>Synchronize exceptions</p> <h3>#define BRLAPI_PACKET_VERSION 'v'</h3>
<p>Version</p> <h3>#define BRLAPI_PACKET_WRITE 'w'</h3>
<p>Write</p> <h3>#define BRLAPI_PARAMF_GET 0X100 /** Get current parameter value */</h3>
<p>Flags for parameter requests</p> <h3>#define BRLAPI_PARAMF_SUBSCRIBE 0X200 /** Subscribe to parameter updates */</h3> <h3>#define BRLAPI_PARAMF_UNSUBSCRIBE 0X400 /** Unsubscribe from parameter updates */</h3> <h3>#define BRLAPI_PROTOCOL_VERSION ((uint32_t) 8) /** Communication protocol version */</h3> <h3>#define BRLAPI_PVF_GLOBAL 0X01 /** Value is the global value */</h3>
<p>Flags for parameter values</p> <h3>#define BRLAPI_WF_ATTR_AND 0X08</h3>
<p>And attributes</p> <h3>#define BRLAPI_WF_ATTR_OR 0X10</h3>
<p>Or attributes</p> <h3>#define BRLAPI_WF_CHARSET 0X40</h3>
<p>Charset</p> <h3>#define BRLAPI_WF_CURSOR 0X20</h3>
<p>Cursor position</p> <h3>#define BRLAPI_WF_DISPLAYNUMBER 0X01</h3>
<p>Flags for writing Display number</p> <h3>#define BRLAPI_WF_REGION 0X02</h3>
<p>Region parameter</p> <h3>#define BRLAPI_WF_TEXT 0X04</h3>
<p>Contains some text</p> <h2>Function Documentation</h2> <h3>ssize_t brlapi_readPacket (<b>brlapi_fileDescriptor</b> fd, <b>brlapi_packetType_t</b> * type, void * buf, size_t size)</h3>
<p>Read a packet from <i>BrlAPI</i> server</p>

<p>This function is for internal use, but one might use it if one really knows what one is doing...</p>

<p><i>type</i> is where the function will store the packet type; it should always be one of the above defined BRLPACKET_* (or else something very nasty must have happened :/).</p>

<p>The syntax is the same as read()'s.</p>

<p><b>Returns</b></p>
<p>packet's size, -2 if EOF occurred, -1 on error or signal interruption.</p>
<p>If the packet is larger than the supplied buffer, the buffer will be filled with the beginning of the packet, the rest of the packet being discarded. This follows the semantics of the recv system call when the MSG_TRUNC option is given.</p>

<p><b>See also</b></p>
<p><b>brlapi_writePacket()</b></p>
<p>References <b>brlapi_fd_mutex</b>.</p> <h3>ssize_t brlapi_readPacketContent (<b>brlapi_fileDescriptor</b> fd, size_t packetSize, void * buf, size_t bufSize)</h3>
<p>Read the content of a packet from <i>BrlAPI</i> server</p>

<p>This function is for internal use, but one might use it if one really knows what one is doing...</p>

<p><i>packetSize</i> is the size announced by <i></i><b>brlapi_readPacketHeader()</b><i></i><b></b></p>

<p><i>bufSize</i> is the size of <i>buf</i></p>

<p><b>Returns</b></p>
<p>packetSize, -2 if EOF occurred, -1 on error.</p>
<p>If the packet is larger than the supplied buffer, the buffer will be filled with the beginning of the packet, the rest of the packet being discarded. This follows the semantics of the recv system call when the MSG_TRUNC option is given.</p>

<p><b>See also</b></p>
<p><b>brlapi_writePacket()</b> <b>brlapi_readPacketHeader()</b> <b>brlapi_readPacket()</b></p> <h3>ssize_t brlapi_readPacketHeader (<b>brlapi_fileDescriptor</b> fd, <b>brlapi_packetType_t</b> * packetType)</h3>
<p>Read the header (type+size) of a packet from <i>BrlAPI</i> server</p>

<p>This function is for internal use, but one might use it if one really knows what one is doing...</p>

<p><i>type</i> is where the function will store the packet type; it should always be one of the above defined BRLPACKET_* (or else something very nasty must have happened :/).</p>

<p><b>Returns</b></p>
<p>packet's size, -2 if EOF occurred, -1 on error or signal interruption.</p>
<p><b>See also</b></p>
<p><b>brlapi_writePacket()</b> <b>brlapi_readPacketContent</b> <b>brlapi_readPacket</b></p> <h3>ssize_t brlapi_writePacket (<b>brlapi_fileDescriptor</b> fd, <b>brlapi_packetType_t</b> type, const void * buf, size_t size)</h3>
<p>Send a packet to <i>BrlAPI</i> server</p>

<p>This function is for internal use, but one might use it if one really knows what one is doing...</p>

<p><i>type</i> should only be one of the above defined BRLPACKET_*.</p>

<p>The syntax is the same as write()'s.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure.</p>
<p><b>See also</b></p>
<p><b>brlapi_readPacketHeader()</b> <b>brlapi_readPacketContent()</b> <b>brlapi_readPacket()</b></p> <h2>Variable Documentation</h2> <h3>pthread_mutex_t brlapi_fd_mutex [extern]</h3>
<p>Mutex for protecting concurrent fd access</p>

<p>In order to regulate concurrent access to the library's file descriptor and requests to / answers from <i>BrlAPI</i> server, every function of the library locks this mutex, namely</p>

<ul> <li><b>brlapi_openConnection()</b></li> <li><b>brlapi_closeConnection()</b></li> <li><b>brlapi_enterRawMode()</b></li> <li><b>brlapi_leaveRawMode()</b></li> <li><b>brlapi_sendRaw()</b></li> <li><b>brlapi_recvRaw()</b></li> <li><b>brlapi_getDriverName()</b></li> <li><b>brlapi_getDisplaySize()</b></li> <li><b>brlapi_enterTtyMode()</b></li> <li><b>brlapi_enterTtyModeWithPath()</b></li> <li><b>brlapi_leaveTtyMode()</b></li> <li>brlapi_*write*()</li> <li>brlapi_(un)?ignorekey(Range|Set)()</li> <li><b>brlapi_readKey()</b></li>
</ul>
<p>If both these functions and <b>brlapi_writePacket()</b> or <b>brlapi_readPacket()</b> are used in a multithreaded application, this mutex must be locked before calling <b>brlapi_writePacket()</b> or <b>brlapi_readPacket()</b>, and unlocked afterwards.</p>
<p>Referenced by <b>brlapi_readPacket()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
