---

title: "bt-obex(1)"
name: "bt-obex"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-obex/"
description: "bt-obex – a bluetooth OBEX client/server"
---

<p> bt-obex &#8211; a bluetooth OBEX client/server </p>
<h2>SYNOPSIS</h2>
<p> bt-obex [OPTION&#8230;] </p>
<p> Help Options:<br/>
&nbsp;&nbsp;-h, &#8211;help </p>
<p> Application Options:<br/>
&nbsp;&nbsp;-a, &#8211;adapter=&lt;name|mac&gt;<br/>
&nbsp;&nbsp;-s, &#8211;server&nbsp;[&lt;path&gt;]<br/>
&nbsp;&nbsp;-p, &#8211;opp&nbsp;&lt;name|mac&gt;&nbsp;&lt;file&gt;<br/>
&nbsp;&nbsp;-f, &#8211;ftp=&lt;name|mac&gt;</p>
<h2>DESCRIPTION</h2>
<p> This utility implemented support of Object Push Profile (OPP) and File Transfer Profile (FTP). You can send and receive files to/from remote device using this tool.</p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code><br/>
&nbsp;Show help </p>
<p> <code>-a, --adapter &lt;name|mac&gt;</code><br/>
&nbsp;Specify adapter to use by his Name or&nbsp;MAC&nbsp;address<br/>
&nbsp;(if this option does not defined &#8211; default adapter used) </p>
<p> <code>-s, --server [&lt;path&gt;]</code><br/>
&nbsp;Register agent at&nbsp;OBEX&nbsp;server and set incoming/root directory to<br/>
&nbsp;`path`&nbsp;or current folder will be used;&nbsp;Agent is used to<br/>
&nbsp;accept/reject incoming bluetooth object push requests </p>
<p> <code>-p, --opp &lt;name|mac&gt; &lt;file&gt;</code><br/>
&nbsp;Send local file to the specified remote device using object push<br/>
&nbsp;profile </p>
<p> <code>-f, --ftp &lt;name|mac&gt;</code><br/>
&nbsp;Start&nbsp;FTP&nbsp;session with remote device;&nbsp;If session opened<br/>
&nbsp;successfuly,&nbsp;FTP&nbsp;shell will be opened </p>
<pre>
    FTP commands:
        help                    Show help message
        exit                    Close FTP session
        cd &lt;folder&gt;             Change the current folder of the remote device
        mkdir &lt;folder&gt;          Create a new folder in the remote device
        ls                      List folder contents
        get &lt;src&gt; &lt;dst&gt;         Copy the src file (from remote device) to the dst file (on local filesystem)
        put &lt;src&gt; &lt;dst&gt;         Copy the src file (from local filesystem) to the dst file (on remote device)
        cp &lt;src&gt; &lt;dst&gt;          Copy a file within the remote device from src file to dst file
        mv &lt;src&gt; &lt;dst&gt;          Move a file within the remote device from src file to dst file
        rm &lt;target&gt;             Deletes the specified file/folder
</pre>
<h2>AUTHOR</h2>
<p> Alexander Orlenko &lt;zxteam [at] gmail.com&gt;.</p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1) </p>
