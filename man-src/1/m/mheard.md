---

title: "mheard(1)"
name: "mheard"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mheard/"
description: "mheard – display AX.25 calls recently heard."
---

<p>mheard – display AX.25 calls recently heard.</p> <h2>SYNOPSIS</h2>
<pre><code>mheard [-d cmnsa] [-n] [-o cfpt] [-v] [port...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Mheard</b> displays information about most recently heard AX.25 callsigns, the interface upon which they were heard, the total packets heard, the time at which the last one was heard and other information. <b>Mheard</b> displays different information, in different orders depending on the settings of the arguments. Information on specific ports can be displayed by giving the port names as arguments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d cmnsa</b></dt> 
<dd>Sets the information that is displayed for each AX.25 callsign heard. The different arguments are:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Display all the information with regard to callsigns, from-callsign, to-callsign, port name, and any digipeaters that may be in use.</dd> 
<dt><b>m</b></dt> 
<dd>Display miscellaneous information, the from-callsign, port name, no frames heard, the last type of frames heard, and which different PIDs have been heard from that station.</dd> 
<dt><b>n</b></dt> 
<dd>Display the default information. This is the from-callsign, port name, no frames heard and the date and time last heard.</dd> 
<dt><b>s</b></dt> 
<dd>Displays statistics about the station heard, the from-callsign, port name, no I frames, no S frames, no U frames, time first heard, and time last heard.</dd> 
<dt><b>a</b></dt> 
<dd>Display the data from c and s combined in one view. Requires wide screen.</dd>
</dl> <dl> 
<dt><b>-n</b></dt> 
<dd>Suppresses the displaying of titles.</dd> 
<dt><b>-o cfpt</b></dt> 
<dd>Sets the ordering of the information displayed. The meanings of the different arguments are:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Sort list by from-callsign.</dd> 
<dt><b>f</b></dt> 
<dd>Sort list by number of frames heard.</dd> 
<dt><b>p</b></dt> 
<dd>Sort list by port name.</dd> 
<dt><b>t</b></dt> 
<dd>Sort list by the time last heard, this is the default.</dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<p>/var/ax25/mheard/mheard.dat <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/8-mheardd/">mheardd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
