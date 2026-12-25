---
title: "doveadm-search-query(7)"
name: "doveadm-search-query"
section: "7"
letter: "d"
url: "/docs/linux/man/7-doveadm-search-query/"
description: "doveadm-search-query – Overview of search queries for doveadm mailbox commands"
---

<p><b>doveadm-search-query</b> - Overview of search queries for doveadm mailbox commands</p> <h2>DESCRIPTION</h2>
<p>Several <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) commands use a <i>search_query</i> in order to act only on matching messages. This manual page describes all <i>SEARCH KEYS</i>, which can be used in a <i>search_query</i>. The query is mostly compatible with the IMAP SEARCH command parameters, although there are some differences.</p>
<p>Each <i>search_query</i> consists at least of one <i>SEARCH KEY</i>. Most of the <i>SEARCH KEYS</i> require an argument. All <i>SEARCH KEYS</i> are case-insensitive. The shortest valid <i>search_query</i> is <b>ALL</b>. For example:</p>
 <pre>doveadm search ALL</pre> <p>Multiple search query expressions will be combined with the <b>AND</b> operator by default. To find all messages that are new and greater than 50 kilobyte, one can use:</p>
 <pre>doveadm search NEW LARGER 50k</pre> <p><b>OR</b>-ed <i>SEARCH KEYS</i> have to be written in parenthesis, when mixing ANDs and ORs. Shells commonly require escaping for parentheses. To find messages that were saved on the &quot;13th of April 2007&quot; AND have the \Seen and/or \Flagged flag set, one can use for example:</p>
 <pre>doveadm search SAVEDON 2007-04-13 \( SEEN OR FLAGGED \)</pre> <p>It's also possible to specify the mailbox, in which should be searched. Use either the keyword <b>mailbox</b> and the name of the mailbox or the keyword <b>mailbox-guid</b> and the mailbox's globally unique identifier in the <i>search_query</i>. To find all messages in the mailbox with the GUID &quot;44f68b13ce97044b837f000035ca9452&quot; use:</p>
 <pre>doveadm search mailbox-guid 44f68b13ce97044b837f000035ca9452 ALL</pre> <p>To list all deleted messages in the &quot;Trash&quot; folder use:</p>
 <pre>doveadm search mailbox Trash DELETED</pre> <h2>SEARCH KEYS</h2>
<p>The following search keys from the specification of IMAP version 4 revision 1 (see: RFC 3501) are supported:</p>
<p><i>sequence-set</i></p> <p>Matches messages with the given sequence numbers. The <i>sequence-set</i> may be a single sequence number. Can be a sequence range, written as <i>from</i>:<i>to</i>, e.g. <b>100</b>:<b>125</b>. As comma separated list of sequences, e.g. <b>11,50,4</b>. It's also possible to combine multiple sequences, e.g. <b>1,3,5,7,10:20</b>. Using * selects the last mail in the mailbox.</p>
<p>For example 1:100 matches the first 100 mails and 101:200 the next second hundred mails. 1,5,* matches the first, the fifth and the last email.</p>
<p>Use <b>UID</b> (see below) to search by unique ID.</p> 

<p><b>ALL</b></p> <p>Matches all messages.</p> 

<p><b>ANSWERED</b></p> <p>Matches messages with the IMAP flag \Answered set.</p> 

<p><b>BCC</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the BCC field of the message's IMAP envelope structure.</p> 

<p><b>BEFORE</b> <i>date specification</i></p> <p>Matches messages with an internal date before <i>date specification</i>.</p> 

<p><b>BODY</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the body part.</p> 

<p><b>CC</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the CC field of the message's IMAP envelope structure.</p> 

<p><b>DELETED</b></p> <p>Matches messages with the IMAP flag \Deleted set.</p> 

<p><b>DRAFT</b></p> <p>Matches messages with the IMAP flag \Draft set.</p> 

<p><b>FLAGGED</b></p> <p>Matches messages with the IMAP flag \Flagged set.</p> 

<p><b>FROM</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the FROM field of the message's IMAP envelope structure.</p> 

<p><b>HEADER</b> <i>field</i> <i>string</i></p> <p>Matches messages, which either have the named header <i>field</i>, when empty <i>string</i> was given. Or messages, where the given header <i>field</i>'s value contains the specified <i>string</i>.</p> 

<p><b>KEYWORD</b> <i>keyword</i></p> <p>Matches messages with the given IMAP <i>keyword</i> (e.g. $Forwarded) flag set.</p> 

<p><b>LARGER</b> <i>size</i></p> <p>Matches messages that are larger than the specified <i>size</i>.</p> 

<p><b>MAILBOX</b> <i>name</i></p> <p>Matches messages in the mailbox with the specified <i>name</i>.</p> 

<p><b>MAILBOX-GUID</b> <i>guid</i></p> <p>Matches messages in the mailbox with the specified <i>guid</i>.</p> 

<p><b>NEW</b></p> <p>Matches messages, which have the IMAP flag \Recent set <b>but not</b> the IMAP flag \Seen.</p> 

<p><b>NOT</b> <i>search key</i></p> <p>Inverse matching - matches massages, where the search doesn't match the specified <i>search key</i> or its value.</p> 

<p><b>OLD</b></p> <p>Matches messages, which do not have the IMAP flag \Recent set.</p> 

<p><b>ON</b> <i>date specification</i></p> <p>Matches messages whose internal date matches the given <i>date specification</i>.</p> 

<p><i>search key</i> <b>OR</b> <i>search key</i></p> <p>Matches messages where one of the OR-ed search keys matches.</p>
<p>Note: IMAP4rev1 uses the syntax: <b>OR</b> <i>search key search key</i></p> 

<p><b>RECENT</b></p> <p>Matches messages with the IMAP flag \Recent set.</p> 

<p><b>SEEN</b></p> <p>Matches messages with the IMAP flag \Seen set.</p> 

<p><b>SENTBEFORE</b> <i>date specification</i></p> <p>Matches messages with a Date: header before <i>date specification</i>.</p> 

<p><b>SENTON</b> <i>date specification</i></p> <p>Matches messages with a Date: header matching the given <i>date specification</i>.</p> 

<p><b>SENTSINCE</b> <i>date specification</i></p> <p>Matches messages with a Date: header matching or after the given <i>date specification</i>.</p> 

<p><b>SINCE</b> <i>date specification</i></p> <p>Matches messages whose internal date is within or after the given <i>date specification</i>.</p> 

<p><b>SMALLER</b> <i>size</i></p> <p>Matches messages with a size smaller than the given <i>size</i>.</p> 

<p><b>SUBJECT</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the SUBJECT field of the message's IMAP envelope structure.</p> 

<p><b>TEXT</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the message headers or body.</p> 

<p><b>TO</b> <i>string</i></p> <p>Matches messages, which contain <i>string</i> in the TO field of the message's IMAP envelope structure.</p> 

<p><b>UID</b> <i>sequence-set</i></p> <p>Matches messages with the given IMAP UID(s). See the <b>sequence-set</b> description for details on it. For example <b>1:10,100:200,</b>* matches the UIDs from 1 to 10, 100 to 200 and also the last mail.</p> 

<p><b>UNANSWERED</b></p> <p>Matches messages, which do not have the IMAP flag \Answered set.</p> 

<p><b>UNDELETED</b></p> <p>Matches messages, which do not have the IMAP flag \Deleted set.</p> 

<p><b>UNDRAFT</b></p> <p>Matches messages, which do not have the IMAP flag \Draft set.</p> 

<p><b>UNFLAGGED</b></p> <p>Matches messages, which do not have the IMAP flag \Flagged set.</p> 

<p><b>UNKEYWORD</b> <i>keyword</i></p> <p>Matches messages, which do not have the given IMAP <i>keyword</i> flag set</p> 

<p><b>UNSEEN</b></p> <p>Matches messages, which do not have the IMAP flag \Seen set.</p> 
 <h2>DOVEADM SEARCH KEYS</h2>
<p>Additional search keys, provided by <a href="/docs/linux/man/1-doveadm/">doveadm</a>(1).</p>
<p><b>SAVEDBEFORE</b> <i>date specification</i></p> <p>Matches messages, which were saved before <i>date specification</i>.</p> 

<p><b>SAVEDON</b> <i>date specification</i></p> <p>Matches messages whose save date matches the given <i>date specification</i>.</p> 

<p><b>SAVEDSINCE</b> <i>date specification</i></p> <p>Matches messages with a save date matching or after the given <i>date specification</i>.</p> 
 <h2>DATE SPECIFICATION</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) supports a few additional <i>date specification</i> formats. They can be used anywhere, where a <i>date specification</i> value is obligatory.</p>
<p><i>dd-mon-yyyy</i></p> <p>Default IMAP4rev1 date format.</p>
<p>Date components:</p> <p><i>day</i> : the day of month: <b>1</b>-<b>31</b>.</p>  <p><i>month</i> : the abbreviated month name: <b>Jan</b>, <b>Feb</b>, <b>Mar</b>, <b>Apr</b>, <b>May</b>, <b>Jun</b>, <b>Jul</b>, <b>Aug</b>, <b>Sep</b>, <b>Oct</b>, <b>Nov</b>, or <b>Dec</b>.</p>  <p><i>year</i> : four digits of year, e.g. <b>2007</b>.</p> 
<p>For example the &quot;13th of April 2007&quot; will be represented as <b>13-Apr-2007</b>.</p>

<p><i>dd-mon-yyyy hh:mm:ss [+-]zzzz</i></p> <p>Default IMAP4rev1 date-time format. See <i>dd-mon-yyyy</i> above for the date format.</p>
<p>Time format components:</p> <p><i>hh</i> : the hour</p>  <p><i>mm</i> : the minute</p>  <p><i>ss</i> : the second</p>  <p><i>[+-]zzzz</i> : the timezone as hhmm, e.g. <b>+0530</b>, <b>-0700</b></p> 

<p><i>interval</i></p> <p>Combination of a positive integer <i>number</i> and a <i>time unit</i>.</p>
<p>Available <i>time units</i> are:</p> <p><b>weeks</b> : abbreviated: <b>w</b></p>  <p><b>days</b> : abbreviated: <b>d</b></p>  <p><b>hours</b> : abbreviated: <b>h</b></p>  <p><b>mins</b> : abbreviated: <b>m</b></p>  <p><b>secs</b> : abbreviated: <b>s</b></p> 
<p>To match messages from last week, you may specify for example: <b>since 1w</b>, <b>since 1weeks</b> or <b>since 7days</b>.</p>

<p><i>Unix timestamp</i></p> <p>A 10 digit Unix timestamp, seconds since the 1st of January 1970, 00:00:00 UTC. For example the &quot;13th of April 2007&quot; will be represented as <b>1176418800</b>.</p> 

<p><i>YYYY-MM-DD</i></p> <p>Extended ISO-8601 calendar date format. For example the &quot;13th of April 2007&quot; will be represented as <b>2007-04-13</b>.</p> 
 <h2>SIZE</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1) provides also an additional <i>size</i> representation format. The following formats can be used anywhere, where a <i>size</i> value is obligatory.</p>
<p><i>octets</i></p> <p>The message size in octets, as specified in the IMAP4rev1 specification.</p> 

<p><i>size</i></p> <p>The message size in <b>B</b> (byte), <b>k</b> (kilobyte), <b>M</b> (megabyte), <b>G</b> (gigabyte) or <b>T</b> (terabyte). To match messages, bigger than 1 megabyte, you may specify for example: <b>larger 1M</b> or <b>larger 1024k</b>.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
