---
title: "controlchan(8)"
name: "controlchan"
section: "8"
letter: "c"
url: "/docs/linux/man/8-controlchan/"
description: "controlchan – Channel-fed control message handler"
---

<p>controlchan – Channel-fed control message handler</p> <h2>SYNOPSIS</h2>
<pre><code>controlchan [-ch]</code></pre><h2>DESCRIPTION</h2>
<p><b>controlchan</b> removes the responsibility for handling control messages (except cancels) from <b>innd</b> and instead processes them from a channel or file feed.</p>
<p>The two Perl modules &quot;Encode&quot; and &quot;MIME::Parser&quot; are required by <b>controlchan</b>.</p>
<p>To reduce load, <b>controlchan</b> keeps a copy of <i>control.ctl</i> and <i>control.ctl.local</i> in memory and checks permissions (including any required PGP headers) before any scripts are called. These two configuration files are automatically reloaded when <b>controlchan</b> notices they have been modified. Also, the default case of an unrecognized control article is handled internally. The &quot;drop&quot; case is handled with far less fuss.</p>
<p>Normally, <b>controlchan</b> is invoked by <b>innd</b> as configured in <i>newsfeeds</i>. An example entry is below. Make sure that the newsgroup &quot;control.cancel&quot; exists so that <b>controlchan</b> does not have to scan through cancels, which it will not be processing anyway.</p>

<pre>    controlchan!\
        :!*,control,control.*,!control.cancel\
        :AC,Tc,Wnsm\
        :&lt;pathbin in inn.conf&gt;/controlchan
</pre>
<p><b>controlchan</b> can also be manually invoked with a mere path to a file (containing a complete control article with its headers and its body) or a token on its standard input:</p>

<pre>    echo '/path/to/a/control/article' | controlchan
    echo '@0303465234000000000000235AE000000002@' | controlchan
</pre>
<p>Note that in the (very, very unlikely) event that you need to process ihave/sendme control messages, be sure that <i>logipaddr</i> is set to false in <i>inn.conf</i>, because in this case <b>controlchan</b> needs a site name, not an IP address.</p>
<p><b>controlchan</b> tries to report all log messages through <a href="/docs/linux/man/3-syslog/">syslog</a>(3), unless connected to an interactive terminal.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>By default, <b>controlchan</b> does not process articles whose Date or Injection-Date header fields are too far in the past (more than <i>artcutoff</i> days, as set in <i>inn.conf</i>) or one day in the future. It allows preventing a malicious replay of old control articles. <p>Using the <b>-c</b> flag disables this check on the cutoff date.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Gives usage information.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Katsuhiro Kondou &lt;kondou@nec.co.jp&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-control-ctl/">control.ctl</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5).</p>
