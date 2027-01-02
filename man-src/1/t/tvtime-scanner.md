---
title: "tvtime-scanner(1)"
name: "tvtime-scanner"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tvtime-scanner/"
description: "tvtime-scanner – an all-band scanner for tvtime to help users of European cable providers that do not use standard frequencies"
---

<p>tvtime-scanner – an all-band scanner for <b>tvtime</b> to help users of European cable providers that do not use standard frequencies</p>
 <h2>SYNOPSIS</h2>
<pre><code>tvtime-scanner [ OPTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>tvtime-scanner</b> allows a user to scan all frequencies for stations. This is useful for European cable provides such as <b>UPC</b> or <b>Casema</b> which do not use standard frequency tables for their channels. <b>tvtime-scanner</b> checks for frequencies across the full band and writes it to your stationlist.xml file in a table called &quot;Custom&quot;. This can be selected by running &quot;tvtime --frequencies=custom&quot; or by selecting the Custom frequency table within the OSD menu inside <b>tvtime.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information.  </dd> 
<dt><b>-F, --configfile=FILE</b></dt> 
<dd>Additional config file to load settings from.  </dd> 
<dt><b>-d, --device=NAME</b></dt> 
<dd>video4linux device to use (defaults to <i>/dev/video0</i>).  </dd> 
<dt><b>-i, --input=INPUTNUM</b></dt> 
<dd>video4linux input number (defaults to <i>0</i>). Cards commonly have a bunch of sources, for example, on my WinTV card, <i>source 0</i> is my tuner and <i>source 1</i> is the composite input. The scanner requires using an input that has a tuner.  </dd> 
<dt><b>-n, --norm=NORM</b></dt> 
<dd>The mode to set the tuner to (defaults to <i>NTSC</i>). Valid modes are: <table> <tr> <td>•</td> <td>NTSC</td> </tr> <tr> <td>•</td> <td>PAL</td> </tr> <tr> <td>•</td> <td>SECAM</td> </tr> <tr> <td>•</td> <td>PAL-NC</td> </tr> <tr> <td>•</td> <td>PAL-M</td> </tr> <tr> <td>•</td> <td>PAL-N</td> </tr> <tr> <td>•</td> <td>NTSC-JP</td> </tr> </table>  </dd>
</dl> <h2>AUTHORS</h2>
<p>Billy Biggs.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime</b>(1), <b>tvtime-configure</b>(1), <i>tvtime.xml</i>(5),</p>
