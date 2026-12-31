---

title: "innmail(1)"
name: "innmail"
section: "1"
letter: "i"
url: "/docs/linux/man/1-innmail/"
description: "innmail – Simple mail-sending program"
---

<p>innmail – Simple mail-sending program</p> <h2>SYNOPSIS</h2>
<pre><code>innmail [-h] [-a header] [-s subject] address [address ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>innmail</b> is a Perl script intended to provide the non-interactive mail-sending functionality of <a href="/docs/linux/man/1-mail/">mail</a>(1) while avoiding nasty security problems. It takes the body of a mail message on standard input and sends it to the specified addresses by invoking the value of <i>mta</i> in <i>inn.conf</i>.</p>
<p>At least one address (formatted for the MTA specified in <i>inn.conf</i>, if it matters) is required. <b>innmail</b> will sanitize the addresses so that they contain only alphanumerics and the symbols &quot;@&quot;, &quot;.&quot;, &quot;-&quot;, &quot;+&quot;, &quot;_&quot;, and &quot;%&quot;.</p>
<p><b>innmail</b> was written to be suitable for the <i>mailcmd</i> setting in <i>inn.conf</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>header</i></dt> 
<dd>Specifies an additional header field to add in the headers of the message. It should be a well-formed header field surrounded by quotes, consisting of a name and a body separated with a colon and a space. For instance, &quot;Auto-Submitted: auto-generated&quot; is used by some programs invoking <b>innmail</b>. <p>You may provide more than one header field if <i>header</i> is a multi-line string, which can for instance be done with these commands:</p>  <pre>    HEADERS=$(echo -e &quot;Hdr1: Body1\nHdr2: Body2&quot;)
    echo &quot;test&quot; | innmail -a &quot;$HEADERS&quot; -s Test joe
    </pre> </dd> 
<dt><b>-h</b></dt> 
<dd>Gives usage information.</dd> 
<dt><b>-s</b> <i>subject</i></dt> 
<dd>Sets the Subject header field body of the message. A warning is issued if this option is omitted.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This sends a one-line message to the local user &quot;joe&quot;:</p>

<pre>    echo &quot;A one-line message.&quot; | innmail -s &quot;Simple message&quot; joe
</pre>
<p><b>innmail</b> by default is used by INN for sending nightly reports to the news administrator, as well as errors during the execution of a few programs.</p> <h2>BUGS</h2>
<p><b>innmail</b> fails on addresses that begin with &quot;-&quot;, although one might hope that the news server will not need to contact any such addresses.</p>
<p>There are many &quot;correct&quot; addresses that will be silently modified by the sanitization process. A news administrator should be careful to use particularly sane addresses if they may be passed to <b>innmail</b>.</p> <h2>HISTORY</h2>
<p><b>innmail</b> was written by James Brister &lt;brister@vix.com&gt; for InterNetNews. This manual page was originally written by Jeffrey M. Vinocur.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/1-mail/">mail</a>(1).</p>
