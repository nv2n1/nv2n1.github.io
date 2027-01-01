---
title: "iberr(3)"
name: "iberr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iberr/"
description: "iberr – holds error code"
---

<p>iberr – holds error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
volatile int iberr;</code></pre><h2>DESCRIPTION</h2>
<p>iberr is set whenever a function from the 'traditional' or 'multidevice' API fails with an error. The meaning of each possible value of iberr is summarized in the following table:</p>
<p><b>Table 3. iberr error codes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>meaning</b></td> </tr> <tr> <td>EDVR</td> <td>0</td> <td>A system call has failed. ibcnt/ibcntl will be set to the 	value of errno.</td> </tr> <tr> <td>ECIC</td> <td>1</td> <td>Your interface board needs to be controller-in-charge, but 	is not.</td> </tr> <tr> <td>ENOL</td> <td>2</td> <td>You have attempted to write data or command bytes, but 	there are no listeners currently addressed.</td> </tr> <tr> <td>EADR</td> <td>3</td> <td>The interface board has failed to address itself properly 	before starting an io operation.</td> </tr> <tr> <td>EARG</td> <td>4</td> <td>One or more arguments to the function call were invalid.</td> </tr> <tr> <td>ESAC</td> <td>5</td> <td>The interface board needs to be system controller, but is not.</td> </tr> <tr> <td>EABO</td> <td>6</td> <td>A read or write of data bytes has been aborted, possibly due 	to a timeout or reception of a device clear command.</td> </tr> <tr> <td>ENEB</td> <td>7</td> <td>The GPIB interface board does not exist, its driver is not 	loaded, or it is not configured properly.</td> </tr> <tr> <td>EDMA</td> <td>8</td> <td>Not used (DMA error), included for compatibility purposes.</td> </tr> <tr> <td>EOIP</td> <td>10</td> <td>Function call can not proceed due to an asynchronous IO operation (ibrda(), ibwrta(), or ibcmda()) in progress.</td> </tr> <tr> <td>ECAP</td> <td>11</td> <td>Incapable of executing function call, due the GPIB board lacking 	the capability, or 	the capability being disabled in software.</td> </tr> <tr> <td>EFSO</td> <td>12</td> <td>File system error. ibcnt/ibcntl will be set to the value of errno.</td> </tr> <tr> <td>EBUS</td> <td>14</td> <td>An attempt to write command bytes to the bus has timed out.</td> </tr> <tr> <td>ESTB</td> <td>15</td> <td>One or more serial poll status bytes have been lost. This can 	occur due to 	too many status bytes accumulating (through automatic serial polling) without being read.</td> </tr> <tr> <td>ESRQ</td> <td>16</td> <td>The serial poll request service line is stuck on. This can occur 	if a physical device on the bus requests service, but its GPIB address has 	not been opened 	(via ibdev() for example) by any process. Thus the automatic serial 	polling routines are unaware of the device's existence and will never 	serial poll it.</td> </tr> <tr> <td>ECNF</td> <td>17</td> <td>There is a syntax or value error in the configuration file. This error 	 can be returned by ibfind() and ibdev().</td> </tr> <tr> <td>ETAB</td> <td>20</td> <td>This error can be returned by 	ibevent(), FindLstn(), or 	FindRQS(). See their descriptions for more information.</td> </tr>
</table>

<p>If you wish to avoid using a global variable, you may instead use <br/> ThreadIberr() which returns a thread-specific value.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
