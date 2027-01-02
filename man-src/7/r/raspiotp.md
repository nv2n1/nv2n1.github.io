---
title: "raspiotp(7)"
name: "raspiotp"
section: "7"
letter: "r"
url: "/docs/linux/man/7-raspiotp/"
description: "raspiotp – the Raspberry Pi OTP register bits"
---

<p>raspiotp – the Raspberry Pi OTP register bits</p> <h2>DESCRIPTION</h2>
<p>All SoCs used by the Raspberry Pi range have a inbuilt One-Time Programmable (OTP) memory block. It is 66 32-bit values long, although only a few locations have factory-programmed data. The <b>vcgencmd</b>(1) utility can be used to display the contents of the OTP like so:</p>

<pre>$ <b>vcgencmd otp_dump</b>
</pre> <h2>OTP REGISTERS</h2>
<p>This list contains the publicly available information on the registers. If a register or bit is not defined here, then it is not public.</p>
<dl> 
<dt><b>17</b></dt> 
<dd>bootmode register</dd>
</dl> <dl> 
<dt><b>Bit 1</b></dt> 
<dd>sets the oscillator frequency to 19.2MHz</dd> 
<dt><b>Bit 3</b></dt> 
<dd>enables pull ups on the SDIO pins</dd> 
<dt><b>Bit 19</b></dt> 
<dd>enables GPIO bootmode</dd> 
<dt><b>Bit 20</b></dt> 
<dd>sets the bank to check for GPIO bootmode</dd> 
<dt><b>Bit 21</b></dt> 
<dd>enables booting from SD card</dd> 
<dt><b>Bit 22</b></dt> 
<dd>sets the bank to boot from</dd> 
<dt><b>Bit 28</b></dt> 
<dd>enables USB device booting</dd> 
<dt><b>Bit 29</b></dt> 
<dd>enables USB host booting (ethernet and mass storage)</dd>
</dl> <dl> 
<dt><b>18</b></dt> 
<dd>copy of bootmode register</dd> 
<dt><b>28</b></dt> 
<dd>serial number</dd> 
<dt><b>29</b></dt> 
<dd>~(serial number)</dd> 
<dt><b>30</b></dt> 
<dd>revision code; <b>raspirev</b>(7)</dd> 
<dt><b>36-43</b></dt> 
<dd>customer OTP values (see <b>INDUSTRIAL USE</b> below)</dd> 
<dt><b>45</b></dt> 
<dd>MPG2 decode key</dd> 
<dt><b>46</b></dt> 
<dd>WVC1 decode key</dd> 
<dt><b>64-65</b></dt> 
<dd>MAC address; if set, system will use this in preference to the automatically generated address based on the serial number</dd> 
<dt><b>66</b></dt> 
<dd>advanced boot register</dd>
</dl> <dl> 
<dt><b>Bits 0-6</b></dt> 
<dd>GPIO for ETH_CLK output pin</dd> 
<dt><b>Bit 7</b></dt> 
<dd>enables ETH_CLK output</dd> 
<dt><b>Bits 8-14</b></dt> 
<dd>GPIO for LAN_RUN output pin</dd> 
<dt><b>Bit 15</b></dt> 
<dd>enables LAN_RUN output</dd> 
<dt><b>Bit 24</b></dt> 
<dd>extends USB HUB timeout parameter</dd> 
<dt><b>Bit 25</b></dt> 
<dd>ETH_CLK frequency: 0=25MHz, 1=24MHz</dd>
</dl> <h2>INDUSTRIAL USE</h2>
<p>The Raspberry Pi is often used as part of another product. This section describes some extra facilities available to use other capabilities of the Pi.</p> <h3>Customer OTP settings</h3>
<p>There are a number of OTP values that can be used. To see a list of all the OTP values, you can use:</p>

<pre>$ <b>vcgencmd otp_dump</b>
</pre>
<p>In register locations 36 to 43 (inclusive), there are eight rows of 32 bits available for the customer (detailed in <b>OTP REGISTERS</b> above).</p>
<p>To program these bits, you will need to use the vcmailbox. This is a Linux driver interface to the firmware which will handle the programming of the rows. To do this, please refer to the documentation at [MAILBOX], and the <b>vcmailbox</b>(1) example application. For example:</p>

<pre>$ <b>vcmailbox 0x00010004 8 8 0 0</b>
0x00000020 0x80000000 0x00010004 0x00000008 0x800000008 0xnnnnnnnn
0x00000000 0x00000000
</pre>
<p>The above uses the <b>GET_BOARD_SERIAL</b> tag (detailed under [MAILBOX]) with a request size of 8 bytes and response size of 8 bytes (sending two integers for the request 0, 0). The response to this will be two integers (0x00000020 and 0x80000000) followed by the tag code, the request length, the response length (with the 31st bit set to indicate that it is a response) then the 64 bit serial number (where the MS 32bits are always 0).</p>
<p>To set the customer OTP values you will need to use the <b>SET_CUSTOMER_OTP</b> (0x38021) tag as follows:</p>

<pre>$ <b>vcmailbox 0x00038021 </b><i>[8+rows*4] [8+rows*4] [start] [rows] [value]</i> ...
</pre>
<dl> 
<dt><b>start</b></dt> 
<dd>the first row to program from 0-7</dd> 
<dt><b>rows</b></dt> 
<dd>number of rows to program</dd> 
<dt><b>value</b></dt> 
<dd>each value to program</dd>
</dl>
<p>So, to program OTP customer rows 4, 5, and 6 to 0x11111111, 0x22222222, 0x33333333 respectively, you would use:</p>

<pre>$ <b>vcmailbox 0x00038021 20 20 4 3 0x11111111 0x22222222 0x33333333</b>
</pre>
<p>This will then program rows 40, 41, and 42. To read the values back, you can use:</p>

<pre>$ <b>vcmailbox 0x00030021 20 20 4 3 0 0 0</b>
0x0000002c 0x80000000 0x00030021 0x00000014 0x80000014 0x00000000
0x00000003 0x11111111 0x22222222 0x33333333
</pre>
<p>If you'd like to integrate this functionality into your own code, you should be able to achieve this by using the vcmailbox.c code as an example.</p> <h3>Locking the OTP changes</h3>
<p>It is possible to lock the OTP changes to avoid them being edited again. This can be done using a special argument with the OTP write mailbox:</p>

<pre>$ <b>vcmailbox 0x00038021 8 8 0xffffffff 0xaffe0000</b>
</pre>
<p>Once locked, the customer OTP values can no longer be altered. Note that this locking operation is irreversible.</p> <h3>Making customer OTP bits unreadable</h3>
<p>It is possible to prevent the customer OTP bits from being read at all. This can be done using a special argument with the OTP write mailbox:</p>

<pre>$ <b>vcmailbox 0x00038021 8 8 0xffffffff 0xaffebabe</b>
</pre>
<p>This operation is unlikely to be useful for the vast majority of users, and is irreversible.</p> <h2>SEE ALSO</h2>
<p><b>vcgencmd</b>(1), <b>raspirev</b>(7), <b>[SOURCE]</b></p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[MAILBOX]</b></dt> 
<dd><a href="https://github.com/raspberrypi/firmware/wiki/Mailbox-property-interface">Mailbox-property-interface</a></dd> 
<dt><b>[SOURCE]</b></dt> 
<dd><a href="https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#otp-register-and-bit-definitions">otp-register-and-bit-definitions</a> <p>and</p> <p><a href="https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#industrial-use-of-the-raspberry-pi">industrial-use-of-the-raspberry-pi</a></p> </dd>
</dl>
