---

title: "mairix(1)"
name: "mairix"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mairix/"
description: "mairix – index and search mail folders"
---

<p>mairix – index and search mail folders</p> <h2>SYNOPSIS</h2>
<h3>Indexing</h3><p>mairix [ -v|--verbose ] [ -p|--purge ] [ -f|--rcfile mairixrc ] [ -F|--fast-index ] [ --force-hash-key-new-database hash ]</p><h3>Searching</h3><p>mairix [ -v|--verbose ] [ -f|--rcfile mairixrc ] [ -r|--raw-output ] [ -x|--excerpt-output ] [ -H|--force-hardlinks ] [ -o|--mfolder mfolder ] [ -a|--augment ] [ -t|--threads ] search-patterns</p><h3>Other</h3><p>mairix [ -h|--help ]</p><p>mairix [ -V|--version ]</p><p>mairix [ -d|--dump ]</p><h2>DESCRIPTION</h2>
<p><i>mairix</i> indexes and searches a collection of email messages. The folders containing the messages for indexing are defined in the configuration file. The indexing stage produces a database file. The database file provides rapid access to details of the indexed messages during searching operations. A search normally produces a folder (so-called <b>mfolder</b>) containing the matched messages. However, a raw mode (<b>-r</b>) exists which just lists the matched messages instead.</p>
<p>It can operate with the following folder types</p>
<ul> <li>maildir</li> <li>MH (compatible with the MH folder formats used by xmh, sylpheed, claws-mail, nnml (Gnus) and evolution)</li> <li>mbox (including mboxes that have been compressed with gzip or bzip2)</li> <li>IMAP: remote folders on an IMAP server</li>
</ul>
<p>If maildir or MH source folders are used, and a search outputs its matches to an mfolder in maildir or MH format, symbolic links are used to reference the original messages inside the mfolder. However, if mbox folders are involved, copies of messages are made instead. If IMAP folders are used for both source results, IMAP server-side copies of messages are made. With IMAP source folders and any other type of results folder, messages are downloaded from the IMAP server to be written to the results folder. With an IMAP results folder and any other type of source folders, messages are uploaded to the IMAP server to be appended to the results folder.</p> <h2>OPTIONS</h2>
<p><b>mairix</b> decides whether indexing or searching is required by looking for the presence of any <i>search-patterns</i> on the command line.</p>
 <h3>Special modes</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage summary and exit  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show program version and exit  </dd> 
<dt><b>-d</b></dt> 
<dd>Dump the database's contents in human-readable form to stdout.  </dd>
</dl> <h3>General options</h3>
<dl> 
<dt><b>-f </b><i>mairixrc</i></dt> 
<dd></dd> 
<dt><b>--rcfile </b><i>mairixrc</i></dt> 
<dd>Specify an alternative configuration file to use. The default configuration file is <i>~/.mairixrc</i>.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Make the output more verbose  </dd> 
<dt><b>-Q, --no-integrity-checks</b></dt> 
<dd>Normally <i>mairix</i> will do some internal integrity tests on the database. The <b>-Q</b> option removes these checks, making <i>mairix</i> run faster, but it will be less likely to detect internal problems if any bugs creep in. <p>The <i>nochecks</i> directive in the rc file has the same effect.</p>  </dd> 
<dt><b>--unlock</b></dt> 
<dd><i>mairix</i> locks its database file during any indexing or searching operation to prevent multiple indexing runs interfering with each other, or an indexing run interfering with search runs. The <b>--unlock</b> option removes the lockfile before doing the requested indexing or searching operation. This is a convenient way of cleaning up a stale lockfile if an earlier run crashed for some reason or was aborted.  </dd>
</dl> <h3>Indexing options</h3>
<dl> 
<dt><b>-p, --purge</b></dt> 
<dd>Cause stale (dead) messages to be purged from the database during an indexing run. (Normally, stale messages are left in the database because of the additional cost of compacting away the storage that they take up.)  </dd> 
<dt><b>-F, --fast-index</b></dt> 
<dd>When processing maildir and MH folders, <i>mairix</i> normally compares the mtime and size of each message against the values stored in the database. If they have changed, the message will be rescanned. This check requires each message file to be stat'ed. For large numbers of messages in these folder types, this can be a sizeable overhead. <p>This option tells <i>mairix</i> to assume that when a message currently on-disc has a name matching one already in the database, it should assume the message is unchanged.</p> <p>A later indexing run without using this option will fix up any rescans that were missed due to its use.</p>  </dd> 
<dt><b>--force-hash-key-new-database </b><i>hash</i></dt> 
<dd>This option should only be used for debugging. <br/> If a new database is created, <i>hash</i> is used as hash key, instead of a random hash.  </dd>
</dl> <h3>Search options</h3>
<dl> 
<dt><b>-a, --augment</b></dt> 
<dd>Append newly matches messages to the current mfolder instead of creating the mfolder from scratch.  </dd> 
<dt><b>-t, --threads</b></dt> 
<dd>As well as returning the matched messages, also return every message in the same thread as one of the real matches.  </dd> 
<dt><b>-r, --raw-output</b></dt> 
<dd>Instead of creating an mfolder containing the matched messages, just show their paths on stdout.  </dd> 
<dt><b>-x, --excerpt-output</b></dt> 
<dd>Instead of creating an mfolder containing the matched messages, display an excerpt from their headers on stdout. The excerpt shows To, Cc, From, Subject and Date. With IMAP source folders, this requires downloading each matched message from the IMAP server.  </dd> 
<dt><b>-H, --force-hardlinks</b></dt> 
<dd>Instead of creating symbolic links, force the use of hardlinks. This helps mailers such as alpine to realize that there are new mails in the search folder.  </dd> 
<dt><b>-o </b><i>mfolder</i></dt> 
<dd></dd> 
<dt><b>--mfolder </b><i>mfolder</i></dt> 
<dd>Specify a temporary alternative path for the mfolder to use, overriding the <i>mfolder</i> directive in the rc file. <p><b>mairix</b> will refuse to output search results into any folder that appears to be amongst those that are indexed. This is to prevent accidental deletion of emails.</p>  </dd>
</dl> <h3>Search patterns</h3>
<dl> 
<dt><b>t:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the To: header.  </dd> 
<dt><b>c:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the Cc: header.  </dd> 
<dt><b>f:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the From: header.  </dd> 
<dt><b>s:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the Subject: header.  </dd> 
<dt><b>m:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the Message-ID: header.  </dd> 
<dt><b>b:</b><i>word</i></dt> 
<dd>Match <i>word</i> in the message body. <p><b>Message body</b> is taken to mean any body part of type text/plain or text/html. For text/html, text within meta tags is ignored. In particular, the URLs inside &lt;A HREF=&quot;...&quot;&gt; tags are not currently indexed. Non-text attachments are ignored. If there's an attachment of type message/rfc822, this is parsed and the match is performed on this sub-message too. If a hit occurs, the enclosing message is treated as having a hit.</p>  </dd> 
<dt><b>d:</b><i>[start-datespec]</i><b>-</b><i>[end-datespec]</i></dt> 
<dd>Match messages with Date: headers lying in the specific range.  </dd> 
<dt><b>z:</b><i>[low-size]</i><b>-</b><i>[high-size]</i></dt> 
<dd>Match messages whose size lies in the specified range. If the <i>low-size</i> argument is omitted it defaults to zero. If the <i>high-size</i> argument is omitted it defaults to infinite size. <p>For example, to match messages between 10kilobytes and 20kilobytes in size, the following search term can be used:</p> </dd>
</dl>
 <pre>mairix z:10k-20k</pre> 
<dl> 
 
<dd> <p>The suffix 'k' on a number means multiply by 1024, and the suffix 'M' on a number means multiply by 1024*1024.</p>  </dd>
</dl>
<dl> 
<dt><b>n:</b><i>word</i></dt> 
<dd>Match <i>word</i> occurring as the name of an attachment in the message. Since attachment names are usually long, this option would usually be used in the substring form. So</dd>
</dl>
 <pre>mairix n:mairix=</pre> 
<dl> 
 
<dd> <p>would match all messages which have attachments whose names contain the substring <i>mairix</i>.</p> <p>The attachment name is determined from the name=xxx or filename=xxx qualifiers on the Content-Type: and Content-Disposition: headers respectively.</p>  </dd>
</dl>
<dl> 
<dt><b>F:</b><i>flags</i></dt> 
<dd>Match messages with particular flag settings. The available flags are 's' meaning seen, 'r' meaning replied, and 'f' meaning flagged. The flags are case-insensitive. A flag letter may be prefixed by a '-' to negate its sense. Thus  </dd>
</dl>
 <pre>mairix F:-s d:1w-</pre> 
<dl> 
 
<dd> <p>would match any unread message less than a week old, and</p>  </dd>
</dl>
 <pre>mairix F:f-r d:-1m</pre> 
<dl> 
 
<dd> <p>would match any flagged message older than a month which you haven't replied to yet.</p> <p>Note that the flag characters and their meanings agree with those used as the suffix letters on message filenames in maildir folders.</p>  </dd>
</dl> <h3>Searching for a match amongst more than one part of a message</h3>
<p>Multiple body parts may be grouped together, if a match in any of them is sought. Common examples follow.</p>

<dl> 
<dt><b>tc:</b><i>word</i></dt> 
<dd>Match <i>word</i> in either the To: or Cc: headers (or both).  </dd> 
<dt><b>bs:</b><i>word</i></dt> 
<dd>Match <i>word</i> in either the Subject: header or the message body (or both).  </dd>
</dl>
<p>The <b>a:</b> search pattern is an abbreviation for <b>tcf:</b>; i.e. match the word in the To:, Cc: or From: headers. (&quot;a&quot; stands for &quot;address&quot; in this case.)</p>
 <h3>Match words</h3>
<p>The <i>word</i> argument to the search strings can take various forms.</p>

<dl> 
<dt><i>~word</i></dt> 
<dd>Match messages <b>not</b> containing the word.  </dd> 
<dt><i>word1,word2</i></dt> 
<dd>This matches if both the words are matched in the specified message part.  </dd> 
<dt><i>word1/word2</i></dt> 
<dd>This matches if either of the words are matched in the specified message part.  </dd> 
<dt><i>substring=</i></dt> 
<dd>Match any word containing <i>substring</i> as a substring  </dd> 
<dt><i>substring=N</i></dt> 
<dd>Match any word containing <i>substring</i>, allowing up to <i>N</i> errors in the match. For example, if <i>N</i> is 1, a single error is allowed, where an error can be</dd>
</dl>
<ul> <li>a missing letter</li> <li>an extra letter</li> <li>a different letter.  </li>
</ul>
<dl> 
<dt><i>^substring=</i></dt> 
<dd>Match any word containing <i>substring</i> as a substring, with the requirement that <i>substring</i> occurs at the beginning of the matched word.  </dd>
</dl> <h3>Precedence matters</h3>
<p>The binding order of the constructions is:</p>

<dl> 
<dt>1.</dt> 
<dd>Individual command line arguments define separate conditions which are AND-ed together  </dd> 
<dt>2.</dt> 
<dd>Within a single argument, the letters before the colon define which message parts the expression applies to. If there is no colon, the expression applies to all the headers listed earlier and the body.  </dd> 
<dt>3.</dt> 
<dd>After the colon, slashes delineate separate disjuncts, which are OR-ed together.  </dd> 
<dt>4.</dt> 
<dd>Each disjunct may contain separate conjuncts, which are separated by commas. These conditions are AND-ed together.  </dd> 
<dt>5.</dt> 
<dd>Each conjunct may start with a tilde to negate it, and may be followed by a slash to indicate a substring match, optionally followed by an integer to define the maximum number of errors allowed.  </dd>
</dl> <h3>Date specification</h3>
<p>This section describes the syntax used for specifying dates when searching using the `d:' option.</p>
<p>Dates are specified as a range. The start and end of the range can both be specified. Alternatively, if the start is omitted, it is treated as being the beginning of time. If the end is omitted, it is treated as the current time.</p>
<p>There are 4 basic formats:</p>
<dl> 
<dt><b>d:</b><i>start-end</i></dt> 
<dd>Specify both start and end explicitly</dd> 
<dt><b>d:</b><i>start-</i></dt> 
<dd>Specify start, end is the current time</dd> 
<dt><b>d:</b><i>-end</i></dt> 
<dd>Specify end, start is 'a long time ago' (i.e. early enough to include any message).</dd> 
<dt><b>d:</b><i>period</i></dt> 
<dd>Specify start and end implicitly, as the start and end of the period given.  </dd>
</dl>
<p>The start and end can be specified either absolute or relative. A relative endpoint is given as a number followed by a single letter defining the scaling:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>letter </b></td> <td style="border-right-style: solid;"><b> short for </b></td> <td style="border-right-style: solid;"><b> example </b></td> <td><b> meaning</b></td> </tr> <tr> <td style="border-right-style: solid;">d </td> <td style="border-right-style: solid;"> days </td> <td style="border-right-style: solid;"> 3d </td> <td> 3 days</td> </tr> <tr> <td style="border-right-style: solid;">w </td> <td style="border-right-style: solid;"> weeks </td> <td style="border-right-style: solid;"> 2w </td> <td> 2 weeks (14 days)</td> </tr> <tr> <td style="border-right-style: solid;">m </td> <td style="border-right-style: solid;"> months </td> <td style="border-right-style: solid;"> 5m </td> <td> 5 months (150 days)</td> </tr> <tr> <td style="border-right-style: solid;">y </td> <td style="border-right-style: solid;"> years </td> <td style="border-right-style: solid;"> 4y </td> <td> 4 years (4*365 days)</td> </tr>
</table>

<p>Months are always treated as 30 days, and years as 365 days, for this purpose.</p>
<p>Absolute times can be specified in many forms. Some forms have different meanings when they define a start date from that when they define an end date. Where a single expression specifies both the start and end (i.e. where the argument to d: doesn't contain a `-'), it will usually have different interpretations in the two cases.</p>
<p>In the examples below, suppose the current date is Sunday May 18th, 2003 (when I started to write this material.)</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;">Example </td> <td style="border-right-style: solid;"> Start date </td> <td style="border-right-style: solid;"> End date </td> <td> Notes</td> </tr> <tr> <td style="border-right-style: solid;">d:20030301-20030425 </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> 25th April, 2003</td> </tr> <tr> <td style="border-right-style: solid;">d:030301-030425 </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> April 25th, 2003 </td> <td> century assumed</td> </tr> <tr> <td style="border-right-style: solid;">d:mar1-apr25 </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> April 25th, 2003</td> </tr> <tr> <td style="border-right-style: solid;">d:Mar1-Apr25 </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> April 25th, 2003 </td> <td> case insensitive</td> </tr> <tr> <td style="border-right-style: solid;">d:MAR1-APR25 </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> April 25th, 2003 </td> <td> case insensitive</td> </tr> <tr> <td style="border-right-style: solid;">d:1mar-25apr </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> April 25th, 2003 </td> <td> date and month in either order</td> </tr> <tr> <td style="border-right-style: solid;">d:2002 </td> <td style="border-right-style: solid;"> January 1st, 2002 </td> <td style="border-right-style: solid;"> December 31st, 2002 </td> <td> whole year</td> </tr> <tr> <td style="border-right-style: solid;">d:mar </td> <td style="border-right-style: solid;"> March 1st, 2003 </td> <td style="border-right-style: solid;"> March 31st, 2003 </td> <td> most recent March</td> </tr> <tr> <td style="border-right-style: solid;">d:oct </td> <td style="border-right-style: solid;"> October 1st, 2002 </td> <td style="border-right-style: solid;"> October 31st, 2002 </td> <td> most recent October</td> </tr> <tr> <td style="border-right-style: solid;">d:21oct-mar </td> <td style="border-right-style: solid;"> October 21st, 2002 </td> <td style="border-right-style: solid;"> March 31st, 2003 </td> <td> start before end</td> </tr> <tr> <td style="border-right-style: solid;">d:21apr-mar </td> <td style="border-right-style: solid;"> April 21st, 2002 </td> <td style="border-right-style: solid;"> March 31st, 2003 </td> <td> start before end</td> </tr> <tr> <td style="border-right-style: solid;">d:21apr- </td> <td style="border-right-style: solid;"> April 21st, 2003 </td> <td style="border-right-style: solid;"> May 18th, 2003 </td> <td> end omitted</td> </tr> <tr> <td style="border-right-style: solid;">d:-21apr </td> <td style="border-right-style: solid;"> January 1st, 1900 </td> <td style="border-right-style: solid;"> April 21st, 2003 </td> <td> start omitted</td> </tr> <tr> <td style="border-right-style: solid;">d:6w-2w </td> <td style="border-right-style: solid;"> April 6th, 2003 </td> <td style="border-right-style: solid;"> May 4th, 2003 </td> <td> both dates relative</td> </tr> <tr> <td style="border-right-style: solid;">d:21apr-1w </td> <td style="border-right-style: solid;"> April 21st, 2003 </td> <td style="border-right-style: solid;"> May 11th, 2003 </td> <td> one date relative</td> </tr> <tr> <td style="border-right-style: solid;">d:21apr-2y </td> <td style="border-right-style: solid;"> April 21st, 2001 </td> <td style="border-right-style: solid;"> May 11th, 2001 </td> <td> start before end</td> </tr> <tr> <td style="border-right-style: solid;">d:99-11 </td> <td style="border-right-style: solid;"> January 1st, 1999 </td> <td style="border-right-style: solid;"> May 11th, 2003 </td> <td>2 digits are a day of the month if possible, otherwise a year</td> </tr> <tr> <td style="border-right-style: solid;">d:99oct-1oct </td> <td style="border-right-style: solid;"> October 1st, 1999 </td> <td style="border-right-style: solid;"> October 1st, 2002 </td> <td>end before now, single digit is a day of the month</td> </tr> <tr> <td style="border-right-style: solid;">d:99oct-01oct </td> <td style="border-right-style: solid;"> October 1st, 1999 </td> <td style="border-right-style: solid;"> October 31st, 2001 </td> <td>2 digits starting with zero treated as a year</td> </tr> <tr> <td style="border-right-style: solid;">d:oct99-oct1 </td> <td style="border-right-style: solid;"> October 1st, 1999 </td> <td style="border-right-style: solid;"> October 1st, 2002 </td> <td>day and month in either order</td> </tr> <tr> <td style="border-right-style: solid;">d:oct99-oct01 </td> <td style="border-right-style: solid;"> October 1st, 1999 </td> <td style="border-right-style: solid;"> October 31st, 2001 </td> <td>year and month in either order</td> </tr>
</table>

<p>The principles in the table work as follows.</p>
<ul> <li>When the expression defines a period of more than a day (i.e. if a month or year is specified), the earliest day in the period is taken when the start date is defined, and the last day in the period if the end of the range is being defined.</li> <li>The end date is always taken to be on or before the current date.</li> <li>The start date is always taken to be on or before the end date.  </li>
</ul> <h2>SETTING UP THE MATCH FOLDER</h2>
<p>If the match folder does not exist when running in search mode, it is automatically created. For 'mformat=maildir' (the default), this should be all you need to do. If you use 'mformat=mh', you may have to run some commands before your mailer will recognize the folder. e.g. for mutt, you could do</p>
 <pre>mkdir -p /home/richard/Mail/mfolder
touch /home/richard/Mail/mfolder/.mh_sequences</pre> 
<p>which seems to work. Alternatively, within mutt, you could set MBOX_TYPE to 'mh' and save a message to '+mfolder' to have mutt set up the structure for you in advance.</p>
<p>If you use Sylpheed, the best way seems to be to create the new folder from within Sylpheed before letting mairix write into it.</p>
 <h2>EXAMPLES</h2>
<p>Suppose my email address is &lt;richard@doesnt.exist&gt;.</p>
<p>Either of the following will match all messages newer than 3 months from me with the word 'chrony' in the subject line:</p>
 <pre>mairix d:3m- f:richard+doesnt+exist s:chrony
mairix d:3m- f:richard@doesnt.exist s:chrony</pre> 
<p>Suppose I don't mind a few spurious matches on the address, I want a wider date range, and I suspect that some messages I replied to might have had the subject keyword spelt wrongly (let's allow up to 2 errors):</p>
 <pre>mairix d:6m- f:richard s:chrony=2</pre>  <h2>NOTES</h2>
<p><b>mairix</b> works exclusively in terms of <i>words</i>. The index that's built in indexing mode contains a table of which words occur in which messages. Hence, the search capability is based on finding messages that contain particular words. <b>mairix</b> defines a word as any string of alphanumeric characters + underscore. Any whitespace, punctuation, hyphens etc are treated as word boundaries.</p>
<p><b>mairix</b> has special handling for the To:, Cc: and From: headers. Besides the normal word scan, these headers are scanned a second time, where the characters '@', '-' and '.' are also treated as word characters. This allows most (if not all) email addresses to appear in the database as single words. So if you have a mail from wibble@foobar.zzz, it will match on both these searches</p>

 <pre>mairix f:foobar
mairix f:wibble@foobar.zzz</pre> 
<p>It should be clear by now that the searching cannot be used to find messages matching general regular expressions. This has never been much of a limitation. Most searches are for particular keywords that were in the messages, or details of the recipients, or the approximate date.</p>
<p>It's also worth pointing out that there is no 'locality' information stored, so you can't search for messages that have one words 'close' to some other word. For every message and every word, there is a simple yes/no condition stored - whether the message contains the word in a particular header or in the body. So far this has proved to be adequate. <b>mairix</b> has a similar feel to using an Internet search engine.</p>
 <h2>FILES</h2>
<p><i>~/.mairixrc</i></p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2006 Richard P. Curnow &lt;rc@rc0.org.uk&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-mairixrc/">mairixrc</a>(5)</p> <h2>BUGS</h2>
<p>We need a plugin scheme to allow more types of attachment to be scanned and indexed.</p>
