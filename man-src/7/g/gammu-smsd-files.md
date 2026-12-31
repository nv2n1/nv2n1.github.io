---
title: "gammu-smsd-files(7)"
name: "gammu-smsd-files"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-files/"
description: "gammu-smsd-files – gammu-smsd(1) backend using filesystem as a message storage"
---

<p>gammu-smsd-files – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) backend using filesystem as a message storage</p> <h2>DESCRIPTION</h2>
<p>FILES backend stores all data on a filesystem in folders defined by configuration (see SMSD Configuration File for description of configuration options).</p> <h2>RECEIVING OF MESSAGES</h2>
<p>Received messages are stored in a folder defined by configuration. The filename will be <b>IN&lt;date&gt;_&lt;time&gt;_&lt;serial&gt;_&lt;sender&gt;_&lt;sequence&gt;.&lt;ext&gt;</b>, for example <b>IN20021130_021531_00_+45409000931640979_00.txt</b>.</p>
<p>Explanation of fields:</p> <dl> 
<dt><b><b>&lt;date&gt;</b></b></dt> 
<dd>date in format <b>YYYYMMDD</b></dd> 
<dt><b><b>&lt;time&gt;</b></b></dt> 
<dd>time in format <b>HHMMSS</b></dd> 
<dt><b><b>&lt;sender&gt;</b></b></dt> 
<dd>sender number</dd> 
<dt><b><b>&lt;serial&gt;</b></b></dt> 
<dd>order of a message (in case more messages were received at same time), in format <b>NN</b></dd> 
<dt><b><b>&lt;sequence&gt;</b></b></dt> 
<dd>part of the message for multipart messages, in format <b>NN</b></dd> 
<dt><b><b>&lt;ext&gt;</b></b></dt> 
<dd><b>txt</b> for text message, 8-bit messages are stored with <b>bin</b> extension, <b>smsbackup</b> for SMS Backup Format</dd>
</dl><p>The content of the file is content of the message and the format is defined by configuration directive <b>InboxFormat</b> (see SMSD Configuration File).</p> <h2>TRANSMITTING OF MESSAGES</h2>
<p>Transmitted messages are read from a folder defined by configuration. The filename should be one of the following formats:</p> <ul> <li><b>OUT&lt;recipient&gt;.&lt;ext&gt;</b></li> <li><b>OUT&lt;priority&gt;_&lt;recipient&gt;_&lt;serial&gt;.&lt;ext&gt;</b></li> <li><b>OUT&lt;priority&gt;&lt;date&gt;_&lt;time&gt;_&lt;serial&gt;_&lt;recipient&gt;_&lt;note&gt;.&lt;ext&gt;</b></li>
</ul><p>Explanation of fields:</p> <dl> 
<dt><b><b>&lt;recipient&gt;</b></b></dt> 
<dd>recipient number where to send message</dd> 
<dt><b><b>&lt;priority&gt;</b></b></dt> 
<dd>an alphabetic character (A-Z) A = highest priority</dd> 
<dt><b><b>&lt;ext&gt;</b></b></dt> 
<dd><b>txt</b> for normal text SMS, <b>smsbackup</b> for SMS Backup Format</dd> 
<dt><b><b>&lt;note&gt;</b></b></dt> 
<dd>any arbitrary text which is ignored</dd>
</dl><p>For text messages, you can additionally append flags to extension:</p> <dl> 
<dt><b><b>d</b></b></dt> 
<dd>delivery report requested</dd> 
<dt><b><b>f</b></b></dt> 
<dd>flash SMS</dd> 
<dt><b><b>b</b></b></dt> 
<dd>WAP bookmark as name,URL</dd>
</dl>
<p>Other fields are same as for received messages.</p>
<p>For example OUTG20040620_193810_123_+4512345678_xpq.txtdf is a flash text SMS requesting delivery reports.</p>
<p>SMSes will be transmitted sequentially based on the file name. The contents of the file is the SMS to be transmitted (in Unicode or standard character set).</p>
<p>The contents of the file is the SMS to be transmitted (in Unicode or standard character set), for WAP bookmarks it is split on as Name,URL, for text messages whole file content is used.</p>
<p>Please note that if file is not in Unicode, encoding is detected based on locales, which do not have to be configured if SMSD is running from init script. If this is your case, please add locales definition to init script.</p> <h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
