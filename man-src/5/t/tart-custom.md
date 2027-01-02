---
title: "tart-custom(5)"
name: "tart-custom"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tart-custom/"
description: "tart-custom – Template format for LinuxTaRT"
---

<p><b>tart-custom</b> - Template format for LinuxTaRT</p> <h2>DESCRIPTION</h2>
<p>LinuxTaRT can use a user defined template file to generate the signature. The name and location of this file can be specified in ~/.tartrc, but defaults to the following location:</p>
<p>~/.tart-custom</p> <h2>PARAMETERS</h2>
<p>LinuxTaRT recognizes the following directives in the template and replaces them with the corresponding values:</p>
<dl> 
<dt><b>%c1</b> - <i>CustomText1 from .tartrc</i></dt> 
 
<dt><b>%c2</b> - <i>CustomText2 from .tartrc</i></dt> 
 
<dt><b>%tg</b> - <i>tagline</i></dt> 
<dd>Randomly selected from the tagline database.</dd> 
<dt><b>%hr</b> - <i>horizontal line</i></dt> 
 
<dt><b>%dt</b> - <i>todays date</i></dt> 
<dd>In the format: Monday, February 25, 2002</dd> 
<dt><b>%12</b> - <i>current hour</i></dt> 
<dd>12-hour format</dd> 
<dt><b>%24</b> - <i>current hour</i></dt> 
<dd>24-hour format</dd> 
<dt><b>%mn</b> - <i>current minutes</i></dt> 
 
<dt><b>%ap</b> - <i>AM / PM</i></dt> 
 
<dt><b>%ut</b> - <i>system uptime</i></dt> 
<dd>For RiscOS or systems with the sysinfo function.</dd> 
<dt><b>%ib</b> - <i>time in ibeats</i></dt> 
 
<dt><b>%vi</b> - <i>LinuxTaRT version string</i></dt> 
 
<dt><b>%%</b> - <i>the percent symbol (%)</i></dt> 

</dl>
<p>Any other characters in the template are copied to the signature as is.</p> <h2>EXAMPLES</h2>
<p>The following template:</p>
<p>LinuxTaRT - The Automatic Random Tagline <br/> %hr <br/> /dev/random says: <br/> %tg</p>
<p>http://mycompany.com <br/> %hr</p>
<p>Generates the following signature:</p>
<p>LinuxTaRT - The Automatic Random Tagline <br/> ------------------------------------------------------- <br/> /dev/random says: <br/> Best way to dispose of the Borg: Give them Windows 3.1.</p>
<p>http://mycompany.com <br/> -------------------------------------------------------</p> <h2>FILES</h2>
<p>~/.custom</p> <h2>SEE ALSO</h2>
<p>tart(1) tartrc(5) tartdates(5)</p>
