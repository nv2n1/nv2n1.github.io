---

title: "bt-obex(1)"
name: "bt-obex"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bt-obex/"
description: "bt-obex – a bluetooth OBEX client/server"
---

<p>bt-obex – a bluetooth OBEX client/server</p> <h2>SYNOPSIS</h2>
<p>bt-obex [OPTION...]</p><p>Help Options: -h, --help</p><p>Application Options: -a, --adapter=&lt;name|mac&gt; -s, --server [&lt;path&gt;] -p, --opp &lt;name|mac&gt; &lt;file&gt; -f, --ftp=&lt;name|mac&gt;</p><h2>DESCRIPTION</h2>
<p>This utility implemented support of Object Push Profile (OPP) and File Transfer Profile (FTP). You can send and receive files to/from remote device using this tool.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> <br/> Show help</p>
<p><b>-a, --adapter &lt;name|mac&gt;</b> <br/> Specify adapter to use by his Name or MAC address <br/> (if this option does not defined - default adapter used)</p>
<p><b>-s, --server [&lt;path&gt;]</b> <br/> Register agent at OBEX server and set incoming/root directory to <br/> `path` or current folder will be used; Agent is used to <br/> accept/reject incoming bluetooth object push requests</p>
<p><b>-p, --opp &lt;name|mac&gt; &lt;file&gt;</b> <br/> Send local file to the specified remote device using object push <br/> profile</p>
<p><b>-f, --ftp &lt;name|mac&gt;</b> <br/> Start FTP session with remote device; If session opened <br/> successfuly, FTP shell will be opened</p>

<pre>    FTP commands:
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
</pre> <h2>AUTHOR</h2>
<p>Alexander Orlenko &lt;zxteam@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bt-adapter/">bt-adapter</a></i>(1) <i><a href="/docs/linux/man/1-bt-agent/">bt-agent</a></i>(1) <i><a href="/docs/linux/man/1-bt-device/">bt-device</a></i>(1) <i><a href="/docs/linux/man/1-bt-network/">bt-network</a></i>(1)</p>
