---

title: "xsensors(1)"
name: "xsensors"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsensors/"
description: "xsensors – display hardware sensor information as a graphical read-out."
---

<p>xsensors – display hardware sensor information as a graphical read-out.</p>
 <h2>SYNOPSIS</h2>
<pre><code>xsensors [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>View the output from the libsensors library regarding hardware health in a graphical read-out.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>display all temperatures in Fahrenheit.</dd> 
<dt><b>-c</b> filename</dt> 
<dd>specify the libsensors configuration file.</dd> 
<dt><b>-i</b> filename</dt> 
<dd>specify the image file to use as the graphical theme.</dd> 
<dt><b>-t</b> time</dt> 
<dd>specify the update interval in seconds.</dd> 
<dt><b>-v</b></dt> 
<dd>display the version number.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>To find the proper kernel modules necessary for xsensors to work, please run the <b>sensors-detect</b> command as superuser and follow the on-screen instructions; a reboot may be required. The <b>sensors-detect</b> command is provided by the <i>lm-sensors</i> package.</p>
 <h2>FILES</h2>
<p><i>/usr/share/pixmaps/xsensors/default.xpm</i>: the default graphical theme.</p>
<p><i>/etc/sensors3.conf</i>: the default configuration file.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Nick Rusnov &lt;nickrusnov@debian.org&gt; and Nanley Chery &lt;nanleychery@gmail.com&gt; for the Debian GNU/Linux system (but may be used by others).</p>
