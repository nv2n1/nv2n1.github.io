---
title: "sisu-webrick(1)"
name: "sisu-webrick"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sisu-webrick/"
description: "sisu – documents: structuring, publishing in multiple formats, and search"
---

<p>sisu – documents: structuring, publishing in multiple formats, and search</p> <h2>SYNOPSIS</h2>
<pre><code>sisu -W</code></pre><h2>SISU - SISU_WEBRICK,</h2>
<p>RALPH AMISSAH</p>
 
 
 <h2>1.1 NAME</h2>
<p><b>SiSU</b> - Structured information, Serialized Units - a document publishing system</p>
 <h2>1.2 SYNOPSIS</h2>
<p>sisu_webrick  [port]</p>
<p>or</p>
<p>sisu --Webrick  [port]</p>
<p>or</p>
<p>sisu -W  [port]</p>
 <h2>1.3 DESCRIPTION</h2>
<p>sisu_webrick is part of <b>SiSU</b> (man sisu) sisu_webrick starts <b>Ruby</b> ´s Webrick web-server and points it to the directories to which <b>SiSU</b> output is written, providing a list of these directories (assuming <b>SiSU</b> is in use and they exist).</p>
<p>The default port for sisu_webrick is set to 8081, this may be modified in the yaml file: ~/.sisu/sisurc.yml a sample of which is provided as /etc/sisu/sisurc.yml (or in the equivalent directory on your system).</p>
 <h2>1.4 SUMMARY OF MAN PAGE</h2>
<p>sisu_webrick, may be started on it´s own with the command: sisu_webrick [port] or using the sisu command with the -W flag: sisu -W  [port]</p>
<p>where no port is given and settings are unchanged the default port is 8081</p>
 <h2>1.5 DOCUMENT PROCESSING COMMAND FLAGS</h2>
<p>sisu -W  [port] starts <b>Ruby</b> Webrick web-server, serving <b>SiSU</b> output directories, on the port provided, or if no port is provided and the defaults have not been changed in ~/.sisu/sisurc.yaml then on port 8081</p>
 <h2>1.6 FURTHER INFORMATION</h2>
<p>For more information on <b>SiSU</b> see: &lt;http://www.jus.uio.no/sisu&gt;</p>
<p>or man sisu</p>
 <h2>1.7 AUTHOR</h2>
<p>Ralph Amissah ralph@amissah.com or ralph.amissah@gmail.com</p>
 <h2>1.8 SEE ALSO</h2><p> sisu(1)</p>
<p> <br/> sisu_vim(7)</p>
<p> <br/> sisu(8)</p>
 <h2>HOMEPAGE</h2>
<p>More information about <b>SiSU</b> can be found at &lt;<i>http://www.sisudoc.org/</i>&gt; or &lt;<i>http://www.jus.uio.no/sisu/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p><b>SiSU</b> is written by Ralph Amissah &lt;<i>ralph@amissah.com</i>&gt;.</p>
