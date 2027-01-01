---
title: "Chipcard::PCSC::Card(3)"
name: "chipcard-pcsc-card"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chipcard-pcsc-card/"
description: "Chipcard::PCSC::Card – Smart card communication library"
---

<p>Chipcard::PCSC::Card – Smart card communication library</p> <h2>SYNOPSIS</h2>
<pre><code> $hCard = new Chipcard::PCSC::Card ($hContext, "GemPC430 0 0",
        $Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE);
 $RecvData = $hCard-&gt;Transmit([0xBC,0xB0,0x09,0xC8, 2]);
 $hCard-&gt;Disconnect($Chipcard::PCSC::SCARD_LEAVE_CARD);
 $hCard-&gt;Status();
 $hCard-&gt;BeginTransaction();
 $hCard-&gt;EndTransaction();
 $hCard-&gt;TransmitWithCheck($apdu, $sw_expected [, $debug]);
 $hCard-&gt;Control($control_code, \@data);
 ISO7816Error($sw);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Chipcard::PCSC::Card&quot; module implements the &quot;Chipcard::PCSC::Card&quot; class. Objects from this class are used to communicate with a given reader. They are constructed out of a reference to a PCSC object that drives the reader.</p>
<p>For more information about PC/SC please read the <b><i>pcscd</i></b><i>(1)</i> man page.</p>
<p>A &quot;Chipcard::PCSC::Card&quot; object uses the following property:</p>
<ul> <li><b>$pcsccard_object</b><b>-&gt;{hContext}</b> <p>the reference to the underlying PCSC object</p> </li> <li><b>$pcsccard_object</b><b>-&gt;{hCard}</b> <p>the current PCSC connection handle</p> </li> <li><b>$pcsccard_object</b><b>-&gt;{dwProtocol}</b> <p>the protocol being used</p> </li>
</ul> <h2>CONSTRUCTORS</h2>
<p>The following methods construct a &quot;Chipcard::PCSC::Card&quot; object:</p>
<ul> <li><b>$hCard</b><b> = new Chipcard::PCSC::Card ($hContext);</b> <p>Constructs a new &quot;Chipcard::PCSC::Card&quot; object without connecting to any reader.</p> <p>$hContext is mandatory and contains the reference to a valid PCSC object.</p> </li> <li><b>$hCard</b><b> = new Chipcard::PCSC::Card ($hContext, </b><b>$reader_name</b><b>, </b><b>$share_mode</b><b>, </b><b>$preferred_protocol</b><b>);</b> <p>Constructs a new Chipcard::PCSC::Card object and connect to the specified reader.</p> </li>
</ul> <ul> <li>$hContext <p>is mandatory and contains the reference to a valid PCSC object.</p> </li> <li>$reader_name <p>is the name of the reader you want to connect to. It is of the form &quot;GemPC410 0 0&quot;.</p> <p>Please note that the list of available readers can be obtained with a call to &quot;$hContext-&gt;ListReaders()&quot;. (See the section named <i>PCSC</i> <i>METHODS</i> in the <i>Chipcard::PCSC</i> man page for more information on &quot;ListReaders&quot;).</p> </li> <li>$share_mode <p>is the desired mode of connection to the reader. It can be any of the following:</p> </li>
</ul> <ul> <li>$Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE <p>the application do not share the reader</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_SHARED <p>the application will allow others to share the reader.</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_DIRECT <p>(not used by PC/SC-lite)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>$preferred_protocol <p>is the protocol which should be used if possible. If the protocol is not available, another protocol will be used and &quot;$hCard-&gt;{dwProtocol}&quot; will be set accordingly. Both &quot;$hCard-&gt;{dwProtocol}&quot; and $preferred_protocol accept the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0 <p>the T=0 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1 <p>the T=1 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW <p>raw protocol</p> </li>
</ul>  
<ul> <li><b>$hCard</b><b> = new Chipcard::PCSC::Card ($hContext, </b><b>$reader_name</b><b>, </b><b>$share_mode</b><b>);</b> <p>This method is equivalent to:</p>  <pre> $hCard = new Chipcard::PCSC::Card ($hContext, $reader_name,
    $share_mode,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1);
    </pre> </li> <li><b>$hCard</b><b> = new Chipcard::PCSC::Card ($hContext, </b><b>$reader_name</b><b>);</b> <p>This method is equivalent to:</p>  <pre> $hCard = new Chipcard::PCSC::Card ($hContext, $reader_name,
    $Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1);
    </pre> </li>
</ul> <h2>CONSTRUCTION FAILURE</h2>
<p>&quot;Chipcard::PCSC::Card&quot; constructors return an &quot;undef&quot; value when the object can not be created. $Chipcard::PCSC::errno can be used to get more information about the error. See section <i>ERROR HANDLING</i> in <i>Chipcard::PCSC</i> man page for more information.</p> <h2>Chipcard::PCSC::Card METHODS</h2>
<p>Here is a list of all the methods that can be used with a &quot;Chipcard::PCSC::Card&quot; object.</p> <h3>$hCard-&gt;Connect($reader_name, $share_mode, $preferred_protocol);</h3>
<p>Connect() can be used to connect to the reader and its smart card if the connection has not been established yet. The default constructor can establish the connection if given enough parameters.</p>
<p>The return value upon successful completion is the protocol used to communicate with the smart card. It can be any of the following:</p>
<ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0 <p>the T=0 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1 <p>the T=1 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW <p>raw protocol</p> </li> <li>$reader_name <p>is mandatory. It contains the name of the reader you want to connect to. It is of the form &quot;GemPC410 0 0&quot;.</p> <p>Please note that the list of available readers can be obtained with a call to &quot;$hContext-&gt;ListReaders()&quot;. (See the section named <i>PCSC</i> <i>METHODS</i> in the <i>Chipcard::PCSC</i> man page for more information on &quot;ListReaders&quot;).</p> </li> <li>$share_mode <p>is the desired mode of connection to the reader. It can be any of the following:</p> </li>
</ul> <ul> <li>$Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE <p>the application do not share the reader</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_SHARED <p>the application will allow others to share the reader.</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_DIRECT <p>(not used by PCSClite)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>$preferred_protocol <p>is the protocol which should be used if possible. If the protocol is not available, another protocol will be used and &quot;$hCard-&gt;{dwProtocol}&quot; will be set accordingly. $preferred_protocol accept the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0 <p>the T=0 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1 <p>the T=1 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW <p>raw protocol</p> </li>
</ul>  <h3>$hCard-&gt;Connect($reader_name, $share_mode);</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Connect($reader_name, $share_mode,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1);
</pre> <h3>$hCard-&gt;Connect($reader_name);</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Connect($reader_name, $Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1);
</pre> <h3>$hCard-&gt;Reconnect($share_mode, $preferred_protocol, $initialization);</h3>
<p>Reconnect() can be used to re-negotiate an already opened connection. This implies that the &quot;Chipcard::PCSC::Card&quot; object is connected and has &quot;$hCard-&gt;{hCard}&quot; set accordingly.</p>
<p>Reconnecting to a smart card is used to change the share mode and the current protocol.</p>
<p>The return value upon successful completion is the protocol choose to communicate with the smart card. It can be any of the following:</p>
<ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0 <p>the T=0 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1 <p>the T=1 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW <p>raw protocol</p> </li> <li>$share_mode <p>is the desired mode of connection to the reader. It can be any of the following:</p> </li>
</ul> <ul> <li>$Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE <p>the application do not share the reader</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_SHARED <p>the application will allow others to share the reader.</p> </li> <li>$Chipcard::PCSC::SCARD_SHARE_DIRECT <p>(not used by PCSClite)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>$preferred_protocol <p>is the protocol which should be used if possible. If the protocol is not available, another protocol will be used and &quot;$hCard-&gt;{dwProtocol}&quot; will be set accordingly. $preferred_protocol accept the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0 <p>the T=0 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1 <p>the T=1 protocol</p> </li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW <p>raw protocol</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>$initialization <p>is the action to take when reconnecting to the smart card. It can be any of the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_LEAVE_CARD <p>do nothing on close</p> </li> <li>$Chipcard::PCSC::SCARD_RESET_CARD <p>reset on close</p> </li> <li>$Chipcard::PCSC::SCARD_UNPOWER_CARD <p>power down on close</p> </li> <li>$Chipcard::PCSC::SCARD_EJECT_CARD <p>eject on close</p> </li>
</ul>  <h3>$hCard-&gt;Reconnect($share_mode, $preferred_protocol);</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Reconnect($share_mode, $preferred_protocol,
    $Chipcard::PCSC::SCARD_LEAVE_CARD);
</pre> <h3>$hCard-&gt;Reconnect($share_mode);</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Reconnect($share_mode,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1,
    $Chipcard::PCSC::SCARD_LEAVE_CARD);
</pre> <h3>$hCard-&gt;<b>Reconnect()</b>;</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Reconnect($Chipcard::PCSC::SCARD_SHARE_EXCLUSIVE,
    $Chipcard::PCSC::SCARD_PROTOCOL_T0 |
    $Chipcard::PCSC::SCARD_PROTOCOL_T1,
    $Chipcard::PCSC::SCARD_LEAVE_CARD);
</pre> <h3>$hCard-&gt;Disconnect($initialization);</h3>
<p>Disconnect() closes the connection to the smart card reader. It returns true upon successful completion or undef otherwise. &quot;$hCard-&gt;{hContext}&quot; will be set to undef if the connection is successfully closed.</p>
<dl> 
<dt>•</dt> 
<dd>$initialization <p>is the action to take when reconnecting to the smart card. It can be any of the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_LEAVE_CARD <p>do nothing on close</p> </li> <li>$Chipcard::PCSC::SCARD_RESET_CARD <p>reset on close</p> </li> <li>$Chipcard::PCSC::SCARD_UNPOWER_CARD <p>power down on close</p> </li> <li>$Chipcard::PCSC::SCARD_EJECT_CARD <p>eject on close</p> </li>
</ul>  <h3>$hCard-&gt;<b>Disconnect()</b>;</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;Disconnect($Chipcard::PCSC::SCARD_EJECT_CARD);
</pre> <h3>$hCard-&gt;<b>Status()</b>;</h3>
<p>Status() returns the current status of the connection to a smart card. It is used to retrieve the ATR (Answer To Reset) value as well as the protocol being used to communicate.</p>
<p>The return value is the &quot;undef&quot; value if an error occurs. In such a case, $! should be set with a string describing the error. Upon successful completion &quot;Status&quot; returns an array as follows: ($reader_name, $reader_state, $protocol, &quot;\@atr&quot;)</p>
<ul> <li>$reader_name <p>is a string containing the name of the reader</p> </li> <li>$reader_state <p>is a scalar containing the current state of the reader.</p> <p>It can be any combination of the following values:</p> </li>
</ul> <ul> <li>$Chipcard::PCSC::SCARD_UNKNOWN <p>unknown state</p> </li> <li>$Chipcard::PCSC::SCARD_ABSENT <p>card is absent</p> </li> <li>$Chipcard::PCSC::SCARD_PRESENT <p>card is present</p> </li> <li>$Chipcard::PCSC::SCARD_SWALLOWED <p>card not powered</p> </li> <li>$Chipcard::PCSC::SCARD_POWERED <p>card is powered</p> </li> <li>$Chipcard::PCSC::SCARD_NEGOTIABLE <p>ready for PTS</p> </li> <li>$Chipcard::PCSC::SCARD_SPECIFIC <p>PTS has been set</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>$protocol <p>is the protocol being used. It can be any of the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T0,</li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_T1,</li> <li>$Chipcard::PCSC::SCARD_PROTOCOL_RAW</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>\@atr <p>is a reference to an array containing the ATR. Each cell of the array contains one byte of the ATR. This parameter is however optional as the ATR may not be available under some circumstances. For instance when the card is not inserted, no ATR can be returned and this parameter will be &quot;undef&quot;.</p> </dd>
</dl> <h3>$hCard-&gt;Transmit(\@data);</h3>
<p>Transmit() is used to exchange data with the card.</p>
<p>It returns a reference to an anonymous array holding the answer to the emitted data. In case of an error, the reference is the &quot;undef&quot; value.</p>
<dl> 
<dt>•</dt> 
<dd>\@data <p>is a reference to the data to be sent to the card.</p> </dd>
</dl>
<p>Here is a small sample of how to use &quot;transmit&quot;:</p>

<pre> $SendData = [0x00, 0xA4, 0x01, 0x00, 0x02, 0x01, 0x00];
 $RecvData = $hCard-&gt;Transmit($SendData);
 print &quot;  Recv = &quot;;
 foreach $tmpVal (@{$RecvData}) {
     printf (&quot;%02X &quot;, $tmpVal);
 } print &quot;\n&quot;;
</pre> <h3>$hCard-&gt;<b>BeginTransaction()</b>;</h3>
<p>BeginTransaction() is used to temporarily get exclusive control over the smart card.</p>
<p>It returns TRUE upon successful completion and FALSE otherwise. $Chipcard::PCSC::errno should be set accordingly in case of an error. See section <i>ERROR HANDLING</i> in <i>Chipcard::PCSC</i> man page for more information.</p> <h3>$hCard-&gt;EndTransaction($disposition);</h3>
<p>EndTransaction() is used to end a transaction initiated with BeginTransaction().</p>
<p>It returns &quot;TRUE&quot; upon successful completion and FALSE otherwise. $Chipcard::PCSC::errno should be set accordingly in case of an error. See section <i>ERROR HANDLING</i> in <i>Chipcard::PCSC</i> man page for more information.</p>
<dl> 
<dt>•</dt> 
<dd>$disposition <p>is the action to take when ending the transaction. It can be any of the following values:</p> </dd>
</dl> <ul> <li>$Chipcard::PCSC::SCARD_LEAVE_CARD <p>do nothing on close</p> </li> <li>$Chipcard::PCSC::SCARD_RESET_CARD <p>reset on close</p> </li> <li>$Chipcard::PCSC::SCARD_UNPOWER_CARD <p>power down on close</p> </li> <li>$Chipcard::PCSC::SCARD_EJECT_CARD <p>eject on close</p> </li>
</ul>  <h3>$hCard-&gt;<b>EndTransaction()</b>;</h3>
<p>This method is equivalent to:</p>

<pre> $hCard-&gt;EndTransaction($Chipcard::PCSC::SCARD_LEAVE_CARD);
</pre> <h3>$hCard-&gt;TransmitWithCheck($apdu, $sw_expected [, $debug]);</h3>
<p>This method is a wrapper around $hCard-&gt;<b>Transmit()</b>. The $apdu parameter is an ASCII text like &quot;00 A4 01 00 02 01 00&quot;, $sw_expected is a Perl regular expression like &quot;90 [01]0&quot;.</p>
<p>If the status word returned matches the expression $sw_expected the method returns a list ($sw, $recv). $sw is the status word (like &quot;90 00&quot;) of the command, $recv is the result of the command.</p>
<p>If the status word do not match the expression $sw_expected the method returns undef and the variable $Chipcard::PCSC::Card::Error is set.</p>
<p>The $debug argument is optional. If present the method will print on stdout the command sent and the response from the card.</p>
<p>Example:</p>

<pre> ($sw, $RecvData) = $hCard-&gt;TransmitWithCheck($SendData, &quot;6E 00&quot;, 1);
 warn &quot;TransmitWithCheck: $Chipcard::PCSC::Card::Error&quot; unless defined $sw;
</pre> <h3>$hCard-&gt;Control($control_code, \@data);</h3>
<p>This method uses PC/SC <b>SCardControl()</b> to send data specific to the reader driver. See your driver documentation to know what data to use.</p>
<p>Example:</p>

<pre> $data = Chipcard::PCSC::ascii_to_array (&quot;01 23 45&quot;);
 $RecvData = $hCard-&gt;Control(0x42000001, $SendData);
 die (&quot;Can't Control data: $Chipcard::PCSC::errno&quot;) unless (defined ($RecvData));
</pre> <h3>ISO7816Error($sw);</h3>
<p>This method returns the ASCII text corresponding to the status word $sw according to ISO 7816-4 specifications.</p>
<p>Example:</p>

<pre> $sw = &quot;90 00&quot;;
 print &quot;$sw: &quot; . &amp;Chipcard::PCSC::Card::ISO7816Error($sw) . &quot;\n&quot;;
</pre> <h2>SEE ALSO</h2>
<p><i>pcscd</i> man page has useful information about PC/SC-lite. <i>Chipcard::PCSC</i> man page holds all the necessary information to create the PCSC object which will be the basis of &quot;Chipcard::PCSC::Card&quot;.</p> <h2>COPYRIGHT</h2>
<p>(C) Lionel VICTOR, 2001, GNU GPL</p>
<p>(C) Ludovic ROUSSEAU, 2003-2008, GNU GPL</p> <h2>AUTHORS / ACKNOWLEDGEMENT</h2>
<pre> Lionel VICTOR &lt;lionel.victor@unforgettable.com&gt;
               &lt;lionel.victor@free.fr&gt;
 Ludovic ROUSSEAU &lt;ludovic.rousseau@free.fr&gt;
</pre>
