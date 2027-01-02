---
title: "axmail(8)"
name: "axmail"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axmail/"
description: "axMail – A powerful but simple SMTP plugin for URONode."
---

<p>axMail – A powerful but simple SMTP plugin for URONode.</p> <h2>SYNOPSIS</h2>
<pre><code>axmail %u</code></pre><h2>DESCRIPTION</h2>
<p><b>axMail-FAX</b> is a simple but powerful SMTP mail plugin for URONode. This package allows an end user to read and send SMTP based mail via RF, with many options available.</p> <h2>COMMANDS</h2>
<p>The following commands are supported for users of <b>axMail-FAX:</b></p>
<dl> 
<dt><b>?</b></dt> 
<dd>Give short list of available commands.</dd> 
<dt><b>Autofwd - </b></dt> 
<dd>allows the end user for forward their mail to this location to any valid SMTP mailbox.&quot;</dd> 
<dt><b>Bye - </b></dt> 
<dd>Disconnect user from their mailbox.&quot;</dd> 
<dt><b>Cancel - </b></dt> 
<dd>Exit mailbox, discard any kills.&quot;</dd> 
<dt><b>Delete (number) - </b></dt> 
<dd>Delete message number #. Multiple numbers can be space delimited.&quot;</dd> 
<dt><b>Exit - </b></dt> 
<dd>Quit the mailbox, save changes.&quot;</dd> 
<dt><b>Help (command) - </b></dt> 
<dd>Display help for specific command.&quot;</dd> 
<dt><b>Info - </b></dt> 
<dd>Online information about this application.&quot;</dd> 
<dt><b>Kill - </b></dt> 
<dd>see Delete. Msg numbers can be space delimited for multi kills.&quot;</dd> 
<dt><b>List - </b></dt> 
<dd>List your mailbox messages for reading.&quot;</dd> 
<dt><b>Name - </b></dt> 
<dd>Enter or change your name in your outgoing mail. This does not change your email address.&quot;</dd> 
<dt><b>Quit - </b></dt> 
<dd>Quit the application, kill messages flagged for deletion.&quot;</dd> 
<dt><b>Read (number) - </b></dt> 
<dd>Read message number #. You may reply to it after reading it by using the Send Reply (SReply) command.&quot;</dd> 
<dt><b>Send - </b></dt> 
<dd>Send a message. axMail will prompt you through everything step by step and also will ask you for two layers of receipt generations.</dd> 
<dt><b>STatus - </b></dt> 
<dd>Quick listing of your mailbox status.&quot;</dd> 
<dt><b>Unkill - </b></dt> 
<dd>Undelete or unkill a message flagged for deletion.&quot;</dd> 
<dt><b>Verbose - </b></dt> 
<dd>Read your mail with full message headers for debugging.&quot;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/etc/ax25/axmail.conf</b></dt> 
<dd>axMail configuration file.</dd> 
<dt><b>/etc/postfix/main.cf</b></dt> 
<dd>postfix configuration file.</dd>
</dl> <h2>AUTHORS</h2>
<p>Brian Rogers (N1URO) &lt;n1uro@n1uro.com&gt;</p> <h2>OTHERS</h2>
<p>Marius Petrescu (YO2LOJ) &lt;mpetrescu@online.ro&gt; <br/> Bob Tenty (VE3TOK) &lt;ve3tok@gmail.com&gt; <br/> Heikki Hannikainen (OH7LZB) &lt;hessu@hes.iki.fi&gt;</p>
