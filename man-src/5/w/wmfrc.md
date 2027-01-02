---
title: "wmfrc(5)"
name: "wmfrc"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wmfrc/"
description: "wmfrc – Configuration file for wmf."
---

<p>wmfrc – Configuration file for wmf.</p>
 <h2>DESCRIPTION</h2>
<p>Use the configuration file for all configurational features of wmf. Wmf is looking for .wmfrc as default if nothing else defined.</p>
 <h2>COMMANDS</h2>
<p>Available command line options are the following:</p>
<dl> 
<dt>AboutLink = &lt;Text&gt;</dt> 
<dd>If this link presents it will be placed to the index section.</dd> 
<dt>AuthorCaseSort = 0n|Off</dt> 
<dd>Sorting the author index case senitive</dd> 
<dt>AuthorEmailSort = 0n|Off</dt> 
<dd>Sorting the author index by email address.</dd> 
<dt>BodyHtmlConvert = 0n|Off</dt> 
<dd>Turning html convert of the mail-body on/off.</dd> 
<dt>BodyLinkEmail = 0n|Off</dt> 
<dd>Turning email detecting in the mail-body on/off.</dd> 
<dt>BodyLinkUrl = 0n|Off</dt> 
<dd>Turning url detecting in the mail-body on/off.</dd> 
<dt>BodyReplyChars = &lt;Text&gt;</dt> 
<dd>Defining characters who indicate the begin of reply text. As example &quot;&gt;&quot;.</dd> 
<dt>DayLimit = &lt;Number&gt;</dt> 
<dd>Mails older then &lt;Number&gt; days won't be listed in the indexes. 0 = no limit (default=0).</dd> 
<dt>DebugLevel = &lt;Number&gt;</dt> 
<dd>Debug level (Bit0=Functions Bit1=Information Bit2=Fileoperations)</dd> 
<dt>Directory = &lt;Text&gt;</dt> 
<dd>Where all the files write to (default ./)</dd> 
<dt>DocEndFile = &lt;Text&gt;</dt> 
<dd>Includefile for the end of the document</dd> 
<dt>DocStartFile = &lt;Text&gt;</dt> 
<dd>Includefile for the begin of the document</dd> 
<dt>Extension = &lt;Text&gt;</dt> 
<dd>Define the file extension (default=&quot;.html&quot;).</dd> 
<dt>FaceDirectory = &lt;Text&gt;</dt> 
<dd>Directory where to store the face files. Attention: This directory is RELATIVE to the html directory.</dd> 
<dt>FaceNoData = &lt;Text&gt;</dt> 
<dd>What to include, if there are no face datas.</dd> 
<dt>FaceSupport = 0n|Off</dt> 
<dd>Turn face support on/off.</dd> 
<dt>FilePermission = &lt;Number&gt;</dt> 
<dd>Set file permission after creation. Numeric mode only like chown (1)</dd> 
<dt>FolderName = &lt;Text&gt;</dt> 
<dd>Name of the mail folder.</dd> 
<dt>FrameNameIndex = &lt;Text&gt;</dt> 
<dd>Name of the frame where the index is.</dd> 
<dt>FrameNameText = &lt;Text&gt;</dt> 
<dd>Name of the frame where the mailtext is.</dd> 
<dt>FrameNameTitle = &lt;Text&gt;</dt> 
<dd>Name of the frame where the title is.</dd> 
<dt>FrameSupport = 0n|Off</dt> 
<dd>Turn frame support on/off.</dd> 
<dt>HtmlBodyStart = &lt;Text&gt;</dt> 
<dd>Replacement for &lt;BODY&gt;</dd> 
<dt>HtmlBodyEnd = &lt;Text&gt;</dt> 
<dd>Replacement for &lt;/BODY&gt;</dd> 
<dt>HtmlSeparator = &lt;Text&gt;</dt> 
<dd>Replacement for &lt;HR&gt;</dd> 
<dt>HtmlReplyStart = &lt;Text&gt;</dt> 
<dd>If you want display the reply text italic put a &lt;I&gt; here.</dd> 
<dt>HtmlReplyEnd = &lt;Text&gt;</dt> 
<dd>If you want display the reply text italic put a &lt;/I&gt; here.</dd> 
<dt>IndexAuthor = 0n|Off</dt> 
<dd>Turning indexing by author (author.html) on/off.</dd> 
<dt>IndexDate = 0n|Off</dt> 
<dd>Turning indexing by date (date.html) on/off.</dd> 
<dt>IndexSubject = 0n|Off</dt> 
<dd>Turning indexing by subject (subject.html) on/off.</dd> 
<dt>IndexThread = 0n|Off</dt> 
<dd>Turning indexing by thread (thread.html) on/off.</dd> 
<dt>LineSize = &lt;Number&gt;</dt> 
<dd>Lines greater then the defined limit will be breaked at the last space. If there wasn't any space the search continues to the next after the limit. If there isn't ANY space in the whole line, no breakes.</dd> 
<dt>MailboxFile = &lt;Text&gt;</dt> 
<dd>Name of the mailbox file, - is used for stdin.</dd> 
<dt>MailCommand = &lt;Text&gt;</dt> 
<dd>Mail-command (default MAILTO:)</dd> 
<dt>MessageCount = 0n|Off</dt> 
<dd>Print the amount of messages in the first page of every index file.</dd> 
<dt>NewSubjectThread = 0n|Off</dt> 
<dd>Make a new Thread if the Subject changes in a reply.</dd> 
<dt>PageSize = &lt;Number&gt;</dt> 
<dd>Lines / page index. 0 = only one page (default 0). Threads won't be brocken.</dd> 
<dt>SortOrder = NewFirst|NewLast</dt> 
<dd>Define sorting</dd> 
<dt>Statistics = 0n|Off</dt> 
<dd>Turn statistic on/off.</dd> 
<dt>SubjectCaseSort = 0n|Off</dt> 
<dd>Sorting the subject index case senitive</dd> 
<dt>ThreadCaseSort = 0n|Off</dt> 
<dd>Sorting the thread index case senitive</dd> 
<dt>WriteMode = &lt;Number&gt;</dt> 
<dd>Write-mode (0=indexing 1=overwrite 2=append 3=append no index). <b>Mode 0:</b> If you made changes manual or anything went wrong until indexing. <b>Mode 1:</b> If you want to start from scratch witch one big mbox file. <i>Warning: All files in the directory will be deleted !!!</i> <b>Mode 2:</b> If you want to extend an existing archive. <b>Mode 3:</b> Specialy made if you need to convert emails stored in single files. After converting all files you can call WMF again in Mode 0 for indexing.  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Norbert Kuemin &lt;norbert.kuemin@gmx.net&gt;</pre>
 <h2>FILES</h2>
<pre>~/.wmfrc</pre>
 <h2>SEE ALSO</h2>
<pre>wmf (1)</pre>
 <h2>NOTES</h2>
<pre>Thanks to all the people, who sent emails with bug-reports and suggestions.</pre>
 <h2>BUGS</h2>
<pre>There will always rest one bug (Murphys law). If you find it, so please
report it to Norbert.Kuemin@gmx.net</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright 1996, 1997 by Norbert Kuemin.
This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.
This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.
You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</pre>
