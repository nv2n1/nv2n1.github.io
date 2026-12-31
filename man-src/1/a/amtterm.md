---

title: "amtterm(1)"
name: "amtterm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amtterm/"
description: "amtterm – Intel AMT serial-over-lan (sol) client."
---

<p>amtterm – Intel AMT serial-over-lan (sol) client.</p> <h2>SYNOPSIS</h2>
<pre><code>amtterm [ options ] host [ port ]</code></pre><h2>DESCRIPTION</h2>
<p><b>amtterm</b> provides access to the serial-over-lan port of Intel AMT managed machines. <b>host</b> is the hostname or IP address of the machine amtterm should connect to. <b>port</b> is the tcp port to use and defaults to 16994 (standard AMT redirection port) if unspecified.</p>
<p>For more inforamtions on Intel AMT check <a href="/docs/linux/man/7-amt-howto/">amt-howto</a>(7).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help text.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose (default).</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-u &lt;user&gt;</b></dt> 
<dd>Specify username, defaults to &quot;admin&quot;.</dd> 
<dt><b>-p &lt;pass&gt;</b></dt> 
<dd>Specify password. <b>amtterm</b> will prompt on the terminal if unspecified.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>AMT_PASSWORD</b></dt> 
<dd>Default value for the password.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gamt/">gamt</a>(1), <a href="/docs/linux/man/1-amttool/">amttool</a>(1), <a href="/docs/linux/man/7-amt-howto/">amt-howto</a>(7)</p> <h2>AUTHOR</h2>
<p>(c) 2007 Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
