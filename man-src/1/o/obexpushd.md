---
title: "obexpushd(1)"
name: "obexpushd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obexpushd/"
description: "obexpushd – receive files with OBEX protocol via Bluetooth or network connection"
---

<p>obexpushd – receive files with OBEX protocol via Bluetooth or network connection</p> <h2>SYNOPSIS</h2>
<pre><code>obexpushd [-B [[[address]:]channel]] [-I[app]] [-N [[[address]:]port]] [-p file] [-A] [-a file] [-o directory] [-s file] [-n | -d] [-h | -v]</code></pre><h2>DESCRIPTION</h2>
<p>obexpushd is a program that can be used to receive files using OBEX (OBject EXchange) protocol over Bluetooth or network connection. It can be used to receive files from mobile phones and other devices.</p>
<p>When run without -d or -n options obexpushd puts itself to the background and starts to listen for incoming connections via Bluetooth (default) and/or network connection(TCP). obexpushd saves all received files to it's current directory but can alternativly forward all received data to a script for further processing.</p> <h2>OPTIONS</h2>
<p><b>-B</b></p>
<p>Listen to Bluetooth connections. It is possible to specify an address of a local adapter and a channel number to listen to. Default is to use <i>channel</i> 9. The <i>address</i> can be either a bluetooth adapter interface name (e.g. &quot;hci0&quot;), only the number of that interface (e.g. &quot;0&quot;) or the interface address enclosed in brackets (e.g. &quot;[11:22:33:44:55:66]&quot;).</p>
<p><b>-N</b></p>
<p>Listen to network connections. If compiled with TcpOBEX support (openobex &gt; 1.3), it is possible to specify an address and a port number to listen to (default: *:650). Note that to bind to the default TCP OBEX port, you need root priviledges. The <i>address</i> can either be an IPv4 address in quad-dot-notation (e.g. &quot;127.0.0.1&quot;), an IPv6 address enclosed in brackets (e.g. &quot;[::1]&quot;) or a &quot;*&quot; as alias for &quot;[::]&quot;.</p>
<p><b>-p</b></p>
<p>Write the process ID of the daemon to <i>file</i></p>
<p><b>-A</b></p>
<p>Enable special security/filter support that is special to the transport layer. For bluetooth, this enforces bluetooth pairing (does not conform to protocol specification). For TCP, this enables usage of hosts.allow and hosts.deny files.</p>
<p><b>-a</b></p>
<p>Read <i>user</i>:<i>password</i> pairs from each line of <i>file</i>. Note that many client cannot handle authentication and will stop working when using this option. Note that no encoding is used, the plain byte sequence will be matched.</p>
<p><b>-o</b></p>
<p>Use <i>directory</i> for files to read or write. This option only affects file output (not scripts). If this option is not specified, the current working directory (&quot;.&quot;) is used.</p>
<p><b>-s</b></p>
<p>Open pipes to the script or program specified by <i>file</i>. These pipes are seen by the program as stdin and stdout. There is one argument which is one of the following:</p>
<p>•put</p><p>This requests data to be stored to a specific file. obexpushd is waiting for an acknoledge after the list of parameters. The script must either print a line with &quot;OK&quot; to stdout to get the data on stdin or a line with any other content to reject the transfer.</p> 
<p>•get</p><p>This requests a specific file to be sent to stdout. Just exit the script with a non-zero exit status to reject the transfer.</p> 
<p>•listdir</p><p>This requests a directory listing to be sent to stdout. You can use the provided obex-folder-listing to achieve a correctly formatted listing. Just exit the script with a non-zero exit status to reject the transfer.</p> 
<p>•capability</p><p>This requests an obex capability object (XML formatted data) to be sent to stdout. Just exit the script with a non-zero exit status to reject the transfer.</p> 
<p>•createdir</p><p>This requests creation of a new directory. No data is transferred. Just exit the script with a non-zero exit status to reject the request.</p> 
<p>•delete</p><p>This requests deletion of a file. No data is transferred. Just exit the script with a non-zero exit status to reject the request.</p> <p>Further parameters are fed to the script via stdin. Parameters that are transmitted via stdin or stdout have the form &quot;<i>Parameter</i>: <i>value</i>&quot;. The first empty line seperates parameters and data. The empty line can be the first line. In this case, no parameters are present. Line delimiter is system specific. The possible parameters are:</p>

<p>•&quot;From: <i>type</i>/<i>client-identifier</i>&quot;</p><p>This specifies the client address. Currently, types can be &quot;bluetooth&quot;, &quot;tcp&quot; or &quot;usb&quot;.</p>
<p>Usage: always present on stdin.</p> 
<p>•&quot;Name: <i>utf8-string</i>&quot;</p><p>This specifies the file name.</p>
<p>Usage: present on stdin for &quot;put&quot;, &quot;get&quot; and &quot;delete&quot;.</p> 
<p>•&quot;Length: <i>uint32</i>&quot;</p><p>This specifies the amount of data in bytes in the data section that follows.</p>
<p>Usage: required on stdout for &quot;get&quot;, else optional.</p> 
<p>•&quot;Type: <i>ascii-string</i>&quot;</p><p>This specifies the mime type of the data.</p>
<p>Usage: completely optional.</p> 
<p>•&quot;Time: <i>time-string</i>&quot;</p><p>This defines a time stamp where <i>time-string</i> is a time in ISO-8601 format (YYYYMMDDThhmmssZ).</p>
<p>Usage: completely optional.</p> 
<p>•&quot;Path: <i>ascii-string</i>&quot;</p><p>This defines a relative path to the published base directory.</p>
<p>Usage: present on stdin for &quot;put&quot;, &quot;get&quot;, &quot;listdir&quot;, &quot;createdir&quot; and &quot;delete&quot;.</p> <p>Unknown parameters shall be ignored.</p> <p><b>-n</b></p>
<p>Do not detach from terminal.</p>
<p><b>-d</b></p>
<p>Enable debug messages (implies -n).</p>
<p><b>-h</b></p>
<p>Show summary of options.</p>
<p><b>-v</b></p>
<p>Show version of program.</p> <h2>AUTHORS</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>conversion to docbook, all other changes</p>
<p><b>Eugeniy Meshcheryakov</b> &lt;eugen@debian.org&gt;</p>
<p>texted the first version of the obexpushd manpage</p>
