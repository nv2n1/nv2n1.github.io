---
title: "plip(4)"
name: "plip"
section: "4"
letter: "p"
url: "/docs/linux/man/4-plip/"
description: "lp – printer port Internet Protocol driver"
---

<p><code>lp</code> – printer port Internet Protocol driver</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ifconfig</code></td> <td><var>plip0</var> <var>myaddress hisaddress</var> [<code>-link0</code>] <p> <br/> <code>device ppbus</code> <br/> <code>device plip</code> <br/> <code>device ppc</code></p> </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>lp</code> driver allows a PC parallel printer port to be used as a point-to-point network interface between two similarly configured systems. Data is transferred 4 bits at a time, using the printer status lines for input: hence there is no requirement for special bidirectional hardware and any standard AT-compatible printer port with working interrupts may be used.</p>
<p>During the boot process, for each <code>plip</code> device which is probed and has an interrupt assigned, a corresponding <code>network</code> device is created.</p>
<p>Configuring an <code>lp</code> device with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) causes the corresponding <code>parallel port bus</code> to be reserved for PLIP until the network interface is configured 'down'.</p>
<p>The communication protocol is selected by the <code>link0</code> flag:</p>
<dl> 
<dt><code>-link0</code></dt> 
<dd>(default) Use FreeBSD mode (LPIP). This is the simpler of the two modes and therefore slightly more efficient.</dd> 
<dt><code>link0</code></dt> 
<dd>Use Crynwr/Linux compatible mode (CLPIP). This mode has a simulated Ethernet packet header, and is easier to interface to other types of equipment.</dd>
</dl>
<p>The interface MTU defaults to 1500, but may be set to any value. Both ends of the link must be configured with the same MTU.</p> <h3>Cable Connections</h3>
<p>The cable connecting the two parallel ports should be wired as follows:</p> <pre>	Pin	Pin	Description
	2	15	Data0 -&gt; ERROR*
	3	13	Data1 -&gt; SLCT
	4	12	Data2 -&gt; PE
	5	10	Data3 -&gt; ACK*
	6	11	Data4 -&gt; BUSY
	15	2	ERROR* -&gt; Data0
	13	3	SLCT   -&gt; Data1
	12	4	PE     -&gt; Data2
	10	5	ACK*   -&gt; Data3
	11	6	BUSY   -&gt; Data4
	18-25	18-25	Ground</pre> <p>Cables with this wiring are widely available as 'Laplink' cables, and are often coloured yellow.</p>
<p>The connections are symmetric, and provide 5 lines in each direction (four data plus one handshake). The two modes use the same wiring, but make a different choice of which line to use as handshake.</p> <h3>FreeBSD LPIP mode</h3>
<p>The signal lines are used as follows:</p>
<dl> 
<dt><i>Data0 (Pin 2)</i></dt> 
<dd>Data out, bit 0.</dd> 
<dt><i>Data1 (Pin 3)</i></dt> 
<dd>Data out, bit 1.</dd> 
<dt><i>Data2 (Pin 4)</i></dt> 
<dd>Data out, bit 2.</dd> 
<dt><i>Data3 (Pin 5)</i></dt> 
<dd>Handshake out.</dd> 
<dt><i>Data4 (Pin 6)</i></dt> 
<dd>Data out, bit 3.</dd> 
<dt><i>ERROR* (pin 15)</i></dt> 
<dd>Data in, bit 0.</dd> 
<dt><i>SLCT (pin 13)</i></dt> 
<dd>Data in, bit 1.</dd> 
<dt><i>PE (pin 12)</i></dt> 
<dd>Data in, bit 2.</dd> 
<dt><i>BUSY (pin 11)</i></dt> 
<dd>Data in, bit 3.</dd> 
<dt><i>ACK* (pin 10)</i></dt> 
<dd>Handshake in.</dd>
</dl>
<p>When idle, all data lines are at zero. Each byte is signalled in four steps: sender writes the 4 most significant bits and raises the handshake line; receiver reads the 4 bits and raises its handshake to acknowledge; sender places the 4 least significant bits on the data lines and lowers the handshake; receiver reads the data and lowers its handshake.</p>
<p>The packet format has a two-byte header, comprising the fixed values 0x08, 0x00, immediately followed by the IP header and data.</p>
<p>The start of a packet is indicated by simply signalling the first byte of the header. The end of the packet is indicated by inverting the data lines (i.e., writing the ones-complement of the previous nibble to be transmitted) without changing the state of the handshake.</p>
<p>Note that the end-of-packet marker assumes that the handshake signal and the data-out bits can be written in a single instruction - otherwise certain byte values in the packet data would falsely be interpreted as end-of-packet. This is not a problem for the PC printer port, but requires care when implementing this protocol on other equipment.</p> <h3>Crynwr/Linux CLPIP mode</h3>
<p>The signal lines are used as follows:</p>
<dl> 
<dt><i>Data0 (Pin 2)</i></dt> 
<dd>Data out, bit 0.</dd> 
<dt><i>Data1 (Pin 3)</i></dt> 
<dd>Data out, bit 1.</dd> 
<dt><i>Data2 (Pin 4)</i></dt> 
<dd>Data out, bit 2.</dd> 
<dt><i>Data3 (Pin 5)</i></dt> 
<dd>Data out, bit 3.</dd> 
<dt><i>Data4 (Pin 6)</i></dt> 
<dd>Handshake out.</dd> 
<dt><i>ERROR* (pin 15)</i></dt> 
<dd>Data in, bit 0.</dd> 
<dt><i>SLCT (pin 13)</i></dt> 
<dd>Data in, bit 1.</dd> 
<dt><i>PE (pin 12)</i></dt> 
<dd>Data in, bit 2.</dd> 
<dt><i>ACK* (pin 10)</i></dt> 
<dd>Data in, bit 3.</dd> 
<dt><i>BUSY (pin 11)</i></dt> 
<dd>Handshake in.</dd>
</dl>
<p>When idle, all data lines are at zero. Each byte is signalled in four steps: sender writes the 4 least significant bits and raises the handshake line; receiver reads the 4 bits and raises its handshake to acknowledge; sender places the 4 most significant bits on the data lines and lowers the handshake; receiver reads the data and lowers its handshake. [Note that this is the opposite nibble order to LPIP mode].</p>
<p>Packet format is:</p> <pre>Length (least significant byte)
Length (most significant byte)
12 bytes of supposed MAC addresses (ignored by FreeBSD).
Fixed byte 0x08
Fixed byte 0x00
&lt;IP datagram&gt;
Checksum byte.</pre> <p>The length includes the 14 header bytes, but not the length bytes themselves nor the checksum byte.</p>
<p>The checksum is a simple arithmetic sum of all the bytes (again, including the header but not checksum or length bytes). FreeBSD calculates outgoing checksums, but does not validate incoming ones.</p>
<p>The start of packet has to be signalled specially, since the line chosen for handshake-in cannot be used to generate an interrupt. The sender writes the value 0x08 to the data lines, and waits for the receiver to respond by writing 0x01 to its data lines. The sender then starts signalling the first byte of the packet (the length byte).</p>
<p>End of packet is deduced from the packet length and is not signalled specially (although the data lines are restored to the zero, idle state to avoid spuriously indicating the start of the next packet).</p> <h2>SEE ALSO</h2>
<p>ppbus(4), ppc(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>BUGS</h2>
<p>Busy-waiting loops are used while handshaking bytes, (and worse still when waiting for the receiving system to respond to an interrupt for the start of a packet). Hence a fast system talking to a slow one will consume excessive amounts of CPU. This is unavoidable in the case of CLPIP mode due to the choice of handshake lines; it could theoretically be improved in the case of LPIP mode.</p>
<p>Polling timeouts are controlled by counting loop iterations rather than timers, and so are dependent on CPU speed. This is somewhat stabilised by the need to perform (slow) ISA bus cycles to actually read the port.</p>
