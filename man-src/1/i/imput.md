---
title: "imput(1)"
name: "imput"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imput/"
description: "imput – put mail/news message into networks"
---

<p>imput – put mail/news message into networks</p> <h2>SYNOPSIS</h2>
<pre><code>imput [OPTIONS] [MSG]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imput</i> command dispatches mail/news message by way of SMTP/NNTP.</p>
<p>This command is provided by IM (Internet Message).</p>
<dl> 
<dt>With UCB Mail</dt> 
<dd>Define &quot;sendmail&quot; environment variable with value &quot;imput&quot;.</dd> 
<dt>With Mew 1.x</dt> 
<dd>Eval (setq mew-prog-imput &quot;imput&quot;).</dd> 
<dt>With MH</dt> 
<dd>Define sendproc in ~/.mh_profile like &quot;sendproc: imput&quot;.</dd> 
<dt>With sendmail.el (if you are using VM or ...)</dt> 
<dd>Eval (setq sendmail-program &quot;imput&quot;).</dd> 
<dt>With mh-e (4 or later)</dt> 
<dd>Eval (setq mh-send-prog &quot;imput&quot;).</dd> 
<dt>With pine</dt> 
<dd>Define &quot;sendmail-path&quot; in ~/.pinerc, for example: <p>sendmail-path=/usr/local/bin/imput -Report -ObeyHeader -IgnoreDot</p> </dd> 
<dt>With applications which use sendmail</dt> 
<dd>Replace sendmail to this program but if daemon sendmail is required, original sendmail should be renamed to sendmail.bin or something else for starting daemon mode sendmail and for newaliasing.</dd> 
<dt>With applications which use inews</dt> 
<dd>Header generation by command line option not supported.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd> 
<dt><i>--help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--debug={on,off}</i></dt> 
<dd>Set all debug options.</dd> 
<dt><i>--debugflag=DEBUG_OPTION</i></dt> 
<dd>Set specific debug options (separated with ',').</dd> 
<dt><i>--verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--require=STRING</i></dt> 
<dd>User defined perl script to be required.</dd> 
<dt><i>--smtpservers=STRING</i></dt> 
<dd>List of SMTP servers (separated with ','). <p>Each element should be server[/remote_port][%local_port]</p> </dd> 
<dt><i>--emgsmtpsvrs=STRING</i></dt> 
<dd>List of SMTP servers for Emergency Use (i.e. error reporting).</dd> 
<dt><i>--trynextonfatal={on,off}</i></dt> 
<dd>Try next SMTP server evenif permanent failure.</dd> 
<dt><i>--nntpservers=STRING</i></dt> 
<dd>List of NNTP servers (separated with ','). <p>Each element should be server[/remote_port][%local_port]</p> </dd> 
<dt><i>--nntpauthuser=STRING</i></dt> 
<dd>User name for NNTP authentication.</dd> 
<dt><i>--clientname=STRING</i></dt> 
<dd>Name as a SMTP client (used for SMTP HELO).</dd> 
<dt><i>--sshserver=STRING</i></dt> 
<dd>SSH port relay server.</dd> 
<dt><i>--obeymtadomain={on,off}</i></dt> 
<dd>Do not qualify local addresses with default domain.</dd> 
<dt><i>--fromdomain=STRING</i></dt> 
<dd>Default domain name for sender.</dd> 
<dt><i>--todomain=STRING</i></dt> 
<dd>Default domain name for recipients.</dd> 
<dt><i>--msgiduser=STRING</i></dt> 
<dd>A user name for Message-Id generation.</dd> 
<dt><i>--msgiddomain=STRING</i></dt> 
<dd>A domain name for Message-Id generation.</dd> 
<dt><i>--nomsgidfornews=STRING</i></dt> 
<dd>Strip Message-Id when posting to news system.</dd> 
<dt><i>--user=STRING</i></dt> 
<dd>Local part of the sender address.</dd> 
<dt><i>--address=STRING</i></dt> 
<dd>Address used in From: header; equivalent to User@FromDomain</dd> 
<dt><i>--name=STRING</i></dt> 
<dd>Commentary name for sender.</dd> 
<dt><i>--nameincomment={on,off}</i></dt> 
<dd>Show commentary name in () on From: header.</dd> 
<dt><i>--org=STRING</i></dt> 
<dd>Name of organization for news posting.</dd> 
<dt><i>--subj=STRING</i></dt> 
<dd>A string for subject field.</dd> 
<dt><i>--nscmpl={on,off}</i></dt> 
<dd>Use domain-part completion with nameserver.</dd> 
<dt><i>--showrcpts={on,off}</i></dt> 
<dd>Allow to show recipients in header as To: if no To: in original.</dd> 
<dt><i>--metoo={on,off}</i></dt> 
<dd>Request DCC to me.</dd> 
<dt><i>--dcc=STRING</i></dt> 
<dd>Supplemental DCC address.</dd> 
<dt><i>--fcc=STRING</i></dt> 
<dd>Folder name to save FCC.</dd> 
<dt><i>--receipt={on,off}</i></dt> 
<dd>Need a report of successful delivery.</dd> 
<dt><i>--group=STRING</i></dt> 
<dd>Newsgroup names to be posted in.</dd> 
<dt><i>--jpconv={on,off}</i></dt> 
<dd>Convert japanese character encoding from EUC/SJIS to JIS.</dd> 
<dt><i>--defcode=STRING</i></dt> 
<dd>Default classification of japanese character code (EUC/SJIS/8BIT). Default value is &quot;8bit&quot;.</dd> 
<dt><i>--jpheader={on,off}</i></dt> 
<dd>Encode japanese JIS characters to MIME style at header. Default value is &quot;on&quot;.</dd> 
<dt><i>--hdrqencoding={on,off}</i></dt> 
<dd>Header encoding type: 0 is B; 1 is Q.</dd> 
<dt><i>--nohdrfolding={on,off}</i></dt> 
<dd>Do not fold long header lines.</dd> 
<dt><i>--sortheader=STRING</i></dt> 
<dd>Header sequence for sorting (labels separated with ',').</dd> 
<dt><i>--8to7={on,off}</i></dt> 
<dd>Convert 8bit body to 7bit by base64/quoted-printable encoding.</dd> 
<dt><i>--8bitlabel=STRING</i></dt> 
<dd>Sub-type label for unknown 8bit body on Content-Type:. Default value is &quot;unknown-8bit&quot;.</dd> 
<dt><i>--lines=NUM</i></dt> 
<dd>Line numbers for splitting into partial messages.</dd> 
<dt><i>--sleep=NUM</i></dt> 
<dd>Sleep interval for dispatching each splitted messages. Default value is 10.</dd> 
<dt><i>--log=STRING</i></dt> 
<dd>File name to write delivery log. Default value is &quot;putlog&quot;.</dd> 
<dt><i>--syslog={on,off}</i></dt> 
<dd>Use SYSLOG feature instead of writing to a file directly.</dd> 
<dt><i>--report={on,off}</i></dt> 
<dd>Report errors via mail. Default value is &quot;on&quot;.</dd> 
<dt><i>--msgid={on,off}</i></dt> 
<dd>Generate Message-Id header line. Default value is &quot;on&quot;.</dd> 
<dt><i>--pidmsgid={on,off}</i></dt> 
<dd>Generate Message-Id with Process ID.</dd> 
<dt><i>--uidmsgid={on,off}</i></dt> 
<dd>Generate Message-Id with User ID instead of login name.</dd> 
<dt><i>--date={on,off}</i></dt> 
<dd>Generate Date header line. Default value is &quot;on&quot;.</dd> 
<dt><i>--newsgmtdate={on,off}</i></dt> 
<dd>Generate date field in GMT for posting news.</dd> 
<dt><i>--uselines={on,off}</i></dt> 
<dd>Generate Lines header line. Default value is &quot;on&quot;.</dd> 
<dt><i>--aliasesfile=STRING</i></dt> 
<dd>List of files for mail address aliasing. Default value is &quot;Aliases&quot;.</dd> 
<dt><i>--addrbook=STRING</i></dt> 
<dd>List of Addrbook files.</dd> 
<dt><i>--hostaliases=STRING</i></dt> 
<dd>List of files for domain part completion.</dd> 
<dt><i>--fccpartial={on,off}</i></dt> 
<dd>Save FCC with partial format.</dd> 
<dt><i>--dead=STRING</i></dt> 
<dd>Path of file to save unsent message as a deadletter. Default value is &quot;dead.letter&quot;.</dd> 
<dt><i>--justqueuing={on,off}</i></dt> 
<dd>Just store message into queue without attempt of delivery.</dd> 
<dt><i>--queuing={on,off}</i></dt> 
<dd>Store message into queue on delivery failure.</dd> 
<dt><i>--processqueue={on,off}</i></dt> 
<dd>Process queued messages.</dd> 
<dt><i>--queuestatus={on,off}</i></dt> 
<dd>Show list of queued messages.</dd> 
<dt><i>--folder=STRING</i></dt> 
<dd>Path of draft folder directory.</dd> 
<dt><i>--mimebcc={on,off}</i></dt> 
<dd>Use MIME (message/rfc822) style BCC. Default value is &quot;on&quot;.</dd> 
<dt><i>--trashmark=STRING</i></dt> 
<dd>Prefix character for draft message file renaming. Default value is &quot;#&quot;.</dd> 
<dt><i>--preserve={on,off}</i></dt> 
<dd>Preserve draft message as is even if dispatched successfully.</dd> 
<dt><i>--message=STRING</i></dt> 
<dd>Path/name of draft message.</dd> 
<dt><i>--pgpsign={on,off}</i></dt> 
<dd>Generate PGP signature for body-part.</dd> 
<dt><i>--multipartadd=STRING,STRING...</i></dt> 
<dd>Path/name of message to be added as a part of multipart message.</dd> 
<dt><i>--filenameadd={on,off}</i></dt> 
<dd>Add filename field at Content-Disposition header.</dd> 
<dt><i>--smtp={on,off}</i></dt> 
<dd>Perform SMTP style input mode.</dd> 
<dt><i>--annotate={on,off}</i></dt> 
<dd>Annotate on the parent message (MsgDB required).</dd> 
<dt><i>--dist={on,off}</i></dt> 
<dd>Redistribution mode (using Resent-*:).</dd> 
<dt><i>--distmsg=STRING</i></dt> 
<dd>Path of message for redistribution.</dd> 
<dt><i>--obeyheader={on,off}</i></dt> 
<dd>Collect recipients from message header.</dd> 
<dt><i>--ignoredot={on,off}</i></dt> 
<dd>Ignore DOT for message termination.</dd> 
<dt><i>--newscheck={on,off}</i></dt> 
<dd>No news posting if To, Cc header found evenif Newsgroups: exists.</dd> 
<dt><i>--esmtp={on,off}</i></dt> 
<dd>Enforce ESMTP (always begins with EHLO).</dd> 
<dt><i>--newspost={on,off}</i></dt> 
<dd>Enable NNTP. Default value is &quot;on&quot;.</dd> 
<dt><i>--addheader=STRING,STRING...</i></dt> 
<dd>Header lines to be added.</dd>
</dl>
<p>For compatibility with the send command (provided by MH/nmh):</p>

<pre>        -mime
        -nomime
        -msgid
        -nomsgid
        -watch
        -nowatch
        -verbose
        -noverbose
        -draftmessage=&lt;string&gt;
        -draftf=&lt;string&gt;
        -draftfolder=&lt;string&gt;
        -nodraftfolder
        -draftm=&lt;string&gt;
        -draft
        -alias=&lt;string&gt;
        -aliasesfile=&lt;string&gt;
        -filter=&lt;string&gt;
        -nofilter
        -format
        -noformat
        -forward
        -noforward
        -push
        -nopush
        -width=&lt;num&gt;
        -split=&lt;num&gt;
        -version
        -help
        -hencode
        -nohencode
        -library=&lt;string&gt;
        -server=&lt;string&gt;
        -client=&lt;string&gt;
        -bs
        -f=&lt;string&gt;
        -t
        -v
        -odb
        -odi
        -oem
        -oi
        -i
        -om
        -m
        -odq
        -q
        -bp
        -J
        -h
        -s=&lt;string&gt;
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
