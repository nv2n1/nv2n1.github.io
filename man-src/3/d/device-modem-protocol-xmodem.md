---
title: "Device::Modem::Protocol::Xmodem(3)"
name: "device-modem-protocol-xmodem"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem-protocol-xmodem/"
description: "Device::Modem::Protocol::Xmodem – XModem protocol implementation"
---

<p>Device::Modem::Protocol::Xmodem – XModem protocol implementation</p> <h2>Xmodem::Block</h2>
<p>Class that represents a single Xmodem data block.</p> <h3>Synopsis</h3>
<pre>        my $b = Xmodem::Block-&gt;new( 1, 'My Data...&lt;until-128-chars&gt;...' );
        if( defined $b ) {
                # Ok, block instanced, verify its checksum
                if( $b-&gt;verify( 'checksum', &lt;my_chksum&gt; ) ) {
                        ...
                } else {
                        ...
                }
        } else {
                # No block
        }
        # Calculate checksum, crc16, 32, ...
        $crc16 = $b-&gt;crc16();
        $crc32 = $b-&gt;crc32();
        $chksm = $b-&gt;checksum();
</pre> <h2>Xmodem::Buffer</h2>
<p>Class that implements an Xmodem receive buffer of data blocks. Every block of data is represented by a &quot;Xmodem::Block&quot; object.</p>
<p>Blocks can be <b>push</b>ed and <b>pop</b>ped from the buffer. You can retrieve the <b>last</b> block, or the list of <b>blocks</b> from buffer.</p> <h3>Synopsis</h3>
<pre>        my $buf = Xmodem::Buffer-&gt;new();
        my $b1  = Xmodem::Block-&gt;new(1, 'Data...');
        $buf-&gt;push($b1);
        my $b2  = Xmodem::Block-&gt;new(2, 'More data...');
        $buf-&gt;push($b2);
        my $last_block = $buf-&gt;last();
        print 'now I have ', scalar($buf-&gt;blocks()), ' in the buffer';
        # TODO document replace() function ???
</pre> <h2>Xmodem::Constants</h2>
<p>Package that contains all useful Xmodem protocol constants used in handshaking and data blocks encoding procedures</p> <h3>Synopsis</h3>
<pre>        Xmodem::Constants::soh ........... 'start of header'
        Xmodem::Constants::eot ........... 'end of trasmission'
        Xmodem::Constants::ack ........... 'acknowlegded'
        Xmodem::Constants::nak ........... 'not acknowledged'
        Xmodem::Constants::can ........... 'cancel'
        Xmodem::Constants::C   ........... `C' ASCII char
        Xmodem::Constants::XMODEM ........ basic xmodem protocol
        Xmodem::Constants::XMODEM_1K ..... xmodem protocol with 1k blocks
        Xmodem::Constants::XMODEM_CRC .... xmodem protocol with CRC checks
        Xmodem::Constants::CHECKSUM ...... type of block checksum
        Xmodem::Constants::CRC16 ......... type of block crc16
        Xmodem::Constants::CRC32 ......... type of block crc32
</pre> <h2>Xmodem::Receiver</h2>
<p>Control class to initiate and complete a &quot;X-modem&quot; file transfer in receive mode</p> <h3>Synopsis</h3>
<pre>        my $recv = Xmodem::Receiver-&gt;new(
                modem    =&gt; {Device::Modem object},
                filename =&gt; 'name of file',
                XXX protocol =&gt; 'xmodem' | 'xmodem-crc', | 'xmodem-1k'
        );
        $recv-&gt;run();
</pre> <h3>Object methods</h3>
<dl> 
<dt><b>abort_transfer()</b></dt> 
<dd>Sends a <b>cancel</b> char (&quot;can&quot;), that signals to sender that transfer is aborted. This is issued if we receive a bad block number, which usually means we got a bad line.</dd> 
<dt><b>modem()</b></dt> 
<dd>Returns the underlying Device::Modem object.</dd> 
<dt><b>receive_message()</b></dt> 
<dd>Retrieves message from modem and if a block is detected it breaks it into appropriate parts.</dd> 
<dt><b>run()</b></dt> 
<dd>Starts a new transfer until file receive is complete. The only parameter accepted is the (optional) local filename to be written.</dd> 
<dt><b>send_ack()</b></dt> 
<dd>Sends an acknowledge (&quot;ack&quot;) char, to signal that we received and stored a correct block Resets count of timeouts and returns the &quot;Xmodem::Block&quot; object of the data block received.</dd> 
<dt><b>send_timeout()</b></dt> 
<dd>Sends a <b>timeout</b> (&quot;nak&quot;) char, to signal that we received a bad block header (either a bad start char or a bad block number), or a bad data checksum. Increments count of timeouts and at ten timeouts, aborts transfer.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>- Device::Modem</dt> 

</dl>
