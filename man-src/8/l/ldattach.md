---
title: "ldattach(8)"
name: "ldattach"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ldattach/"
description: "ldattach – attach a line discipline to a serial line"
---

<p>ldattach – attach a line discipline to a serial line</p> <h2>SYNOPSIS</h2>
<pre><code>ldattach [-1278denoVh] [-i iflag]
    [-s speed] [-m mtu] ldisc device</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ldattach</b> daemon opens the specified <i>device</i> file (which should refer to a serial device) and attaches the line discipline <i>ldisc</i> to it for processing of the sent and/or received data. It then goes into the background keeping the device open so that the line discipline stays loaded.</p>
<p>The line discipline <i>ldisc</i> may be specified either by name or by number.</p>
<p>In order to detach the line discipline, <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) the <b>ldattach</b> process.</p>
<p>With no arguments, <b>ldattach</b> prints usage information.</p> <h2>LINE DISCIPLINES</h2>
<p>Depending on the kernel release, the following line disciplines are supported:</p>
<p><b>TTY</b>(<b>0</b>)</p>
<p>The default line discipline, providing transparent operation (raw mode) as well as the habitual terminal line editing capabilities (cooked mode).</p>
<p><b>SLIP</b>(<b>1</b>)</p>
<p>Serial Line IP (SLIP) protocol processor for transmitting TCP/IP packets over serial lines.</p>
<p><b>MOUSE</b>(<b>2</b>)</p>
<p>Device driver for RS232 connected pointing devices (serial mice).</p>
<p><b>PPP</b>(<b>3</b>)</p>
<p>Point to Point Protocol (PPP) processor for transmitting network packets over serial lines.</p>
<p><b>STRIP</b>(<b>4</b>); <b>AX25</b>(<b>5</b>); <b>X25</b>(<b>6</b>)</p>
<p>Line driver for transmitting X.25 packets over asynchronous serial lines.</p>
<p><b>6PACK</b>(<b>7</b>); <b>R3964</b>(<b>9</b>)</p>
<p>Driver for Simatic R3964 module.</p>
<p><b>IRDA</b>(<b>11</b>)</p>
<p>Linux IrDa (infrared data transmission) driver - see <i></i> &lt;http://irda.sourceforge.net/&gt;</p>
<p><b>HDLC</b>(<b>13</b>)</p>
<p>Synchronous HDLC driver.</p>
<p><b>SYNC_PPP</b>(<b>14</b>)</p>
<p>Synchronous PPP driver.</p>
<p><b>HCI</b>(<b>15</b>)</p>
<p>Bluetooth HCI UART driver.</p>
<p><b>GIGASET_M101</b>(<b>16</b>)</p>
<p>Driver for Siemens Gigaset M101 serial DECT adapter.</p>
<p><b>PPS</b>(<b>18</b>)</p>
<p>Driver for serial line Pulse Per Second (PPS) source.</p>
<p><b>GSM0710</b>(<b>21</b>)</p>
<p>Driver for GSM 07.10 multiplexing protocol modem (CMUX).</p> <h2>OPTIONS</h2>
<p><b>-1</b>, <b>--onestopbit</b></p>
<p>Set the number of stop bits of the serial line to one.</p>
<p><b>-2</b>, <b>--twostopbits</b></p>
<p>Set the number of stop bits of the serial line to two.</p>
<p><b>-7</b>, <b>--sevenbits</b></p>
<p>Set the character size of the serial line to 7 bits.</p>
<p><b>-8</b>, <b>--eightbits</b></p>
<p>Set the character size of the serial line to 8 bits.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Keep <b>ldattach</b> in the foreground so that it can be interrupted or debugged, and to print verbose messages about its progress to standard error output.</p>
<p><b>-e</b>, <b>--evenparity</b></p>
<p>Set the parity of the serial line to even.</p>
<p><b>-i</b>, <b>--iflag</b> <i>value</i>...</p>
<p>Set the specified bits in the c_iflag word of the serial line. The given <i>value</i> may be a number or a symbolic name. If <i>value</i> is prefixed by a minus sign, the specified bits are cleared instead. Several comma-separated values may be given in order to set and clear multiple bits.</p>
<p><b>-n</b>, <b>--noparity</b></p>
<p>Set the parity of the serial line to none.</p>
<p><b>-o</b>, <b>--oddparity</b></p>
<p>Set the parity of the serial line to odd.</p>
<p><b>-s</b>, <b>--speed</b> <i>value</i></p>
<p>Set the speed (the baud rate) of the serial line to the specified <i>value</i>.</p>
<p><b>-c</b>, <b>--intro-command</b> <i>string</i></p>
<p>Define an intro command that is sent through the serial line before the invocation of <b>ldattach</b>. E.g. in conjunction with line discipline GSM0710, the command 'AT+CMUX=0\r' is commonly suitable to switch the modem into the CMUX mode.</p>
<p><b>-p</b>, <b>--pause</b> <i>value</i></p>
<p>Sleep for <i>value</i> seconds before the invocation of <b>ldattach</b>. Default is one second.</p>
<p><b>-m</b>, <b>--mtu</b> <i>value</i></p>
<p>Set maximum frame size for GSM0710 CMUX. If not specified, traditionally the default of 127 have been set by <b>ldattach</b>. This differs from 3GPP TS 27.010 default value of 31 bytes, so it is recommended to specify</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>Tilman Schmidt</i> &lt;tilman@imap.cc&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-inputattach/">inputattach</a></b>(1), <b><a href="/docs/linux/man/4-ttys/">ttys</a></b>(4)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ldattach</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
