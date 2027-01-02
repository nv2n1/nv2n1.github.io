---
title: "raspirev(7)"
name: "raspirev"
section: "7"
letter: "r"
url: "/docs/linux/man/7-raspirev/"
description: "raspirev – Raspberry Pi revision codes"
---

<p>raspirev – Raspberry Pi revision codes</p> <h2>DESCRIPTION</h2>
<p>Each distinct Raspberry Pi model revision has a unique revision code. You can look up a Raspberry Pi's revision code by running:</p>

<pre>$ <b>cat /proc/cpuinfo</b>
</pre>
<p>The last three lines show the hardware type, the revision code, and the Pi's unique serial number. For example:</p>

<pre>Hardware    : BCM2835
Revision    : a02082
Serial      : 00000000765fc593
</pre>
<p><b>Note:</b> As of the 4.9 kernel, all Pis report BCM2835, even those with BCM2836, BCM2837 and BCM2711 processors. You should not use this string to detect the processor. Decode the revision code using the information below, or read <i>/sys/firmware/devicetree/base/model</i></p> <h2>OLD-STYLE REVISION CODES</h2>
<p>The first set of Raspberry Pi models were given sequential hex revision codes from 0002 to 0015:</p>
<table> <tr> <td>Code</td> <td>Model</td> <td>Revision</td> <td>RAM</td> <td>Manufacturer</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td>0002</td> <td>B</td> <td>1.0</td> <td>256MB</td> <td>Egoman</td> </tr> <tr> <td>0003</td> <td>B</td> <td>1.0</td> <td>256MB</td> <td>Egoman</td> </tr> <tr> <td>0004</td> <td>B</td> <td>2.0</td> <td>256MB</td> <td>Sony UK</td> </tr> <tr> <td>0005</td> <td>B</td> <td>2.0</td> <td>256MB</td> <td>Qisda</td> </tr> <tr> <td>0006</td> <td>B</td> <td>2.0</td> <td>256MB</td> <td>Egoman</td> </tr> <tr> <td>0007</td> <td>A</td> <td>2.0</td> <td>256MB</td> <td>Egoman</td> </tr> <tr> <td>0008</td> <td>A</td> <td>2.0</td> <td>256MB</td> <td>Sony UK</td> </tr> <tr> <td>0009</td> <td>A</td> <td>2.0</td> <td>256MB</td> <td>Qisda</td> </tr> <tr> <td>000d</td> <td>B</td> <td>2.0</td> <td>512MB</td> <td>Egoman</td> </tr> <tr> <td>000e</td> <td>B</td> <td>2.0</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>000f</td> <td>B</td> <td>2.0</td> <td>512MB</td> <td>Egoman</td> </tr> <tr> <td>0010</td> <td>B+</td> <td>1.2</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>0011</td> <td>CM1</td> <td>1.0</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>0012</td> <td>A+</td> <td>1.1</td> <td>256MB</td> <td>Sony UK</td> </tr> <tr> <td>0013</td> <td>B+</td> <td>1.2</td> <td>512MB</td> <td>Embest</td> </tr> <tr> <td>0014</td> <td>CM1</td> <td>1.0</td> <td>512MB</td> <td>Embest</td> </tr> <tr> <td>0015</td> <td>A+</td> <td>1.1</td> <td>256MB/512MB</td> <td>Embest</td> </tr>
</table> <h2>NEW-STYLE REVISION CODES</h2>
<p>With the launch of the Raspberry Pi 2, new-style revision codes were introduced. Rather than being sequential, each bit of the hex code represents a piece of information about the revision:</p>

<pre>NOQuuuWuFMMMCCCCPPPPTTTTTTTTRRRR
</pre>
<dl> 
<dt><b>N</b></dt> 
<dd>Overvoltage</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Overvoltage allowed</dd> 
<dt><b>1</b></dt> 
<dd>Overvoltage disallowed</dd>
</dl> <dl> 
<dt><b>O</b></dt> 
<dd>OTP Programming; see <b>raspiotp</b>(7)</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>OTP programming allowed</dd> 
<dt><b>1</b></dt> 
<dd>OTP programming disallowed</dd>
</dl> <dl> 
<dt><b>Q</b></dt> 
<dd>OTP Reading; see <b>raspiotp</b>(7)</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>OTP reading allowed</dd> 
<dt><b>1</b></dt> 
<dd>OTP reading disallowed</dd>
</dl> <dl> 
<dt><b>uuu</b></dt> 
<dd>Unused</dd> 
<dt><b>W</b></dt> 
<dd>Warranty bit</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Warranty is intact</dd> 
<dt><b>1</b></dt> 
<dd>Warranty has been voided by overclocking</dd>
</dl> <dl> 
<dt><b>u</b></dt> 
<dd>Unused</dd> 
<dt><b>F</b></dt> 
<dd>New flag</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>new-style revision</dd> 
<dt><b>0</b></dt> 
<dd>old-style revision</dd>
</dl> <dl> 
<dt><b>MMM</b></dt> 
<dd>Memory size</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>256MB</dd> 
<dt><b>1</b></dt> 
<dd>512MB</dd> 
<dt><b>2</b></dt> 
<dd>1GB</dd> 
<dt><b>3</b></dt> 
<dd>2GB</dd> 
<dt><b>4</b></dt> 
<dd>4GB</dd> 
<dt><b>5</b></dt> 
<dd>8GB</dd>
</dl> <dl> 
<dt><b>CCCC</b></dt> 
<dd>Manufacturer</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Sony UK</dd> 
<dt><b>1</b></dt> 
<dd>Egoman</dd> 
<dt><b>2</b></dt> 
<dd>Embest</dd> 
<dt><b>3</b></dt> 
<dd>Sony Japan</dd> 
<dt><b>4</b></dt> 
<dd>Embest</dd> 
<dt><b>5</b></dt> 
<dd>Stadium</dd>
</dl> <dl> 
<dt><b>PPPP</b></dt> 
<dd>Processor</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>BCM2835</dd> 
<dt><b>1</b></dt> 
<dd>BCM2836</dd> 
<dt><b>2</b></dt> 
<dd>BCM2837</dd> 
<dt><b>3</b></dt> 
<dd>BCM2711</dd>
</dl> <dl> 
<dt><b>TTTTTTTT</b></dt> 
<dd>Type</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>A</dd> 
<dt><b>1</b></dt> 
<dd>B</dd> 
<dt><b>2</b></dt> 
<dd>A+</dd> 
<dt><b>3</b></dt> 
<dd>B+</dd> 
<dt><b>4</b></dt> 
<dd>2B</dd> 
<dt><b>5</b></dt> 
<dd>Alpha (early prototype)</dd> 
<dt><b>6</b></dt> 
<dd>CM1</dd> 
<dt><b>8</b></dt> 
<dd>3B</dd> 
<dt><b>9</b></dt> 
<dd>Zero</dd> 
<dt><b>a</b></dt> 
<dd>CM3</dd> 
<dt><b>c</b></dt> 
<dd>Zero W</dd> 
<dt><b>d</b></dt> 
<dd>3B+</dd> 
<dt><b>e</b></dt> 
<dd>3A+</dd> 
<dt><b>f</b></dt> 
<dd>Internal use only</dd> 
<dt><b>10</b></dt> 
<dd>CM3+</dd> 
<dt><b>11</b></dt> 
<dd>4B</dd> 
<dt><b>13</b></dt> 
<dd>400</dd> 
<dt><b>14</b></dt> 
<dd>CM4</dd>
</dl> <dl> 
<dt><b>RRRR</b></dt> 
<dd>Revision (0, 1, 2, etc.)</dd>
</dl>
<p>New-style revision codes in use at the time of writing:</p>
<table> <tr> <td>Code</td> <td>Model</td> <td>Revision</td> <td>RAM</td> <td>Manufacturer</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td>900021</td> <td>A+</td> <td>1.1</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>900032</td> <td>B+</td> <td>1.2</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>900092</td> <td>Zero</td> <td>1.2</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>900093</td> <td>Zero</td> <td>1.3</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>9000c1</td> <td>Zero W</td> <td>1.1</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>9020e0</td> <td>3A+</td> <td>1.0</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>920092</td> <td>Zero</td> <td>1.2</td> <td>512MB</td> <td>Embest</td> </tr> <tr> <td>920093</td> <td>Zero</td> <td>1.3</td> <td>512MB</td> <td>Embest</td> </tr> <tr> <td>900061</td> <td>CM</td> <td>1.1</td> <td>512MB</td> <td>Sony UK</td> </tr> <tr> <td>a01040</td> <td>2B</td> <td>1.0</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a01041</td> <td>2B</td> <td>1.1</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a02082</td> <td>3B</td> <td>1.2</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a020a0</td> <td>CM3</td> <td>1.0</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a020d3</td> <td>3B+</td> <td>1.3</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a02042</td> <td>2B (BCM2837)</td> <td>1.2</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a21041</td> <td>2B</td> <td>1.1</td> <td>1GB</td> <td>Embest</td> </tr> <tr> <td>a22042</td> <td>2B (BCM2837)</td> <td>1.2</td> <td>1GB</td> <td>Embest</td> </tr> <tr> <td>a22082</td> <td>3B</td> <td>1.2</td> <td>1GB</td> <td>Embest</td> </tr> <tr> <td>a220a0</td> <td>CM3</td> <td>1.0</td> <td>1GB</td> <td>Embest</td> </tr> <tr> <td>a32082</td> <td>3B</td> <td>1.2</td> <td>1GB</td> <td>Sony Japan</td> </tr> <tr> <td>a52082</td> <td>3B</td> <td>1.2</td> <td>1GB</td> <td>Stadium</td> </tr> <tr> <td>a22083</td> <td>3B</td> <td>1.3</td> <td>1GB</td> <td>Embest</td> </tr> <tr> <td>a02100</td> <td>CM3+</td> <td>1.0</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>a03111</td> <td>4B</td> <td>1.1</td> <td>1GB</td> <td>Sony UK</td> </tr> <tr> <td>b03111</td> <td>4B</td> <td>1.1</td> <td>2GB</td> <td>Sony UK</td> </tr> <tr> <td>b03112</td> <td>4B</td> <td>1.2</td> <td>2GB</td> <td>Sony UK</td> </tr> <tr> <td>c03111</td> <td>4B</td> <td>1.1</td> <td>4GB</td> <td>Sony UK</td> </tr> <tr> <td>c03112</td> <td>4B</td> <td>1.2</td> <td>4GB</td> <td>Sony UK</td> </tr> <tr> <td>d03114</td> <td>4B</td> <td>1.4</td> <td>8GB</td> <td>Sony UK</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b>raspiotp</b>(7), <b>[SOURCE]</b></p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[SOURCE]</b></dt> 
<dd>https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-revision-codes</dd>
</dl>
