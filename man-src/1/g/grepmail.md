---

title: "grepmail(1)"
name: "grepmail"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepmail/"
description: "grepmail – search mailboxes for mail matching a regular expression"
---

<p>grepmail – search mailboxes for mail matching a regular expression</p> <h2>SYNOPSIS</h2>
<pre><code>  grepmail [--help|--version] [-abBDFhHilLmrRuvVw] [-C &lt;cache-file&gt;]
    [-j &lt;status&gt;] [-s &lt;sizespec&gt;] [-d &lt;date-specification&gt;]
    [-X &lt;signature-pattern&gt;] [-Y &lt;header-pattern&gt;]
    [[-e] &lt;pattern&gt;|-E &lt;expr&gt;|-f &lt;pattern-file&gt;] &lt;files...&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>grepmail</i> looks for mail messages containing a pattern, and prints the resulting messages on standard out.</p><p>By default <i>grepmail</i> looks in both header and body for the specified pattern.</p>
<p>When redirected to a file, the result is another mailbox, which can, in turn, be handled by standard User Agents, such as <i>elm</i>, or even used as input for another instance of <i>grepmail</i>.</p>
<p>At least one of <b>-E</b>, <b>-e</b>, <b>-d</b>, <b>-s</b>, or <b>-u</b> must be specified. The pattern is optional if <b>-d</b>, <b>-s</b>, and/or <b>-u</b> is used. The <b>-e</b> flag is optional if there is no file whose name is the pattern. The <b>-E</b> option can be used to specify complex search expressions involving logical operators. (See below.)</p>
<p>If a mailbox can not be found, grepmail first searches the directory specified by the MAILDIR environment variable (if one is defined), then searches the $HOME/mail, $HOME/Mail, and $HOME/Mailbox directories.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<p>Many of the options and arguments are analogous to those of grep.</p>
<dl> 
<dt><b>pattern</b></dt> 
<dd>The pattern to search for in the mail message. May be any Perl regular expression, but should be quoted on the command line to protect against globbing (shell expansion). To search for more than one pattern, use the form &quot;(pattern1|pattern2|...)&quot;. <p>Note that complex pattern features such as &quot;(?&gt;...)&quot; require that you use a version of perl which supports them. You can use the pattern &quot;()&quot; to indicate that you do not want to match anything. This is useful if you want to initialize the cache without printing any output.</p> </dd> 
<dt><b>mailbox</b></dt> 
<dd>Mailboxes must be traditional, UNIX &quot;/bin/mail&quot; mailbox format. The mailboxes may be compressed by gzip, bzip2, lzip or xz, in which case the associated compression tool must be installed on the system, as well as a recent version of the Mail::Mbox::MessageParser Perl module that supports the format. <p>If no mailbox is specified, takes input from stdin, which can be compressed or not. grepmail's behavior is undefined when ASCII and binary data is piped together as input.</p> </dd> 
<dt><b>-a</b></dt> 
<dd>Use arrival date instead of sent date.</dd> 
<dt><b>-b</b></dt> 
<dd>Asserts that the pattern must match in the body of the email.</dd> 
<dt><b>-B</b></dt> 
<dd>Print the body but with only minimal ('From ', 'From:', 'Subject:', 'Date:') headers. This flag can be used with -H, in which case it will print only short headers and no email bodies.</dd> 
<dt><b>-C</b></dt> 
<dd>Specifies the location of the cache file. The default is $HOME/.grepmail-cache.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable debug mode, which prints diagnostic messages.</dd> 
<dt><b>-d</b></dt> 
<dd>Date specifications must be of the form of: <br/> - a date like &quot;today&quot;, &quot;yesterday&quot;, &quot;5/18/93&quot;, &quot;5 days ago&quot;, &quot;5 weeks ago&quot;, <br/> - OR &quot;before&quot;, &quot;after&quot;, or &quot;since&quot;, followed by a date as defined above, <br/> - OR &quot;between &lt;date&gt; and &lt;date&gt;&quot;, where &lt;date&gt; is defined as above. <p>Simple date expressions will first be parsed by Date::Parse. If this fails, grepmail will attempt to parse the date with Date::Manip, if the module is installed on the system. Use an empty pattern (i.e. <b>-d &quot;&quot;</b>) to find emails without a &quot;Date: ...&quot; line in the header.</p> <p>Date specifications without times are interpreted as having a time of midnight of that day (which is the morning), except for &quot;after&quot; and &quot;since&quot; specifications, which are interpreted as midnight of the following day. For example, &quot;between today and tomorrow&quot; is the same as simply &quot;today&quot;, and returns emails whose date has the current day. (&quot;now&quot; is interpreted as &quot;today&quot;.) The date specification &quot;after July 5th&quot; will return emails whose date is midnight July 6th or later.</p> </dd> 
<dt><b>-E</b></dt> 
<dd>Specify a complex search expression using logical operators. The current syntax allows the user to specify search expressions using Perl syntax. Three values can be used: $email (the entire email message), $email_header (just the header), or $email_body (just the body). A search is specified in the form &quot;$email =~ /pattern/&quot;, and multiple searches can be combined using &quot;&amp;&amp;&quot; and &quot;||&quot; for &quot;and&quot; and &quot;or&quot;. <p>For example, the expression</p>  <pre>  $email_header =~ /^From: .*\@coppit.org/ &amp;&amp; $email =~ /grepmail/i
    </pre> <p>will find all emails which originate from coppit.org (you must escape the &quot;@&quot; sign with a backslash), and which contain the keyword &quot;grepmail&quot; anywhere in the message, in any capitalization.</p> <p><b>-E</b> is incompatible with <b>-b</b>, <b>-h</b>, and <b>-e</b>. <b>-i</b>, <b>-M</b>, <b>-S</b>, and <b>-Y</b> have not yet been implemented.</p> <p>NOTE: The syntax of search expressions may change in the future. In particular, support for size, date, and other constraints may be added. The syntax may also be simplified in order to make expression formation easier to use (and perhaps at the expense of reduced functionality).</p> </dd> 
<dt><b>-e</b></dt> 
<dd>Explicitly specify the search pattern. This is useful for specifying patterns that begin with &quot;-&quot;, which would otherwise be interpreted as a flag.</dd> 
<dt><b>-f</b></dt> 
<dd>Obtain patterns from FILE, one per line. The empty file contains zero patterns, and therefore matches nothing.</dd> 
<dt><b>-F</b></dt> 
<dd>Force grepmail to process all files and streams as though they were mailboxes. (i.e. Skip checks for non-mailbox ASCII files or binary files that don't look like they are compressed using known schemes.)</dd> 
<dt><b>-h</b></dt> 
<dd>Asserts that the pattern must match in the header of the email.</dd> 
<dt><b>-H</b></dt> 
<dd>Print the header but not body of matching emails.</dd> 
<dt><b>-i</b></dt> 
<dd>Make the search case-insensitive (by analogy to <i>grep -i</i>).</dd> 
<dt><b>-j</b></dt> 
<dd>Asserts that the email &quot;Status:&quot; header must contain the given flags. Order and case are not important, so use <i>-j AR</i> or <i>-j ra</i> to search for emails which have been read and answered.</dd> 
<dt><b>-l</b></dt> 
<dd>Output the names of files having an email matching the expression, (by analogy to <i>grep -l</i>).</dd> 
<dt><b>-L</b></dt> 
<dd>Follow symbolic links. (Implies <i>-R</i>)</dd> 
<dt><b>-M</b></dt> 
<dd>Causes grepmail to ignore non-text MIME attachments. This removes false positives resulting from binaries encoded as ASCII attachments.</dd> 
<dt><b>-m</b></dt> 
<dd>Append &quot;X-Mailfolder: &lt;folder&gt;&quot; to all email headers, indicating which folder contained the matched email.</dd> 
<dt><b>-n</b></dt> 
<dd>Prefix each line with line number information. If multiple files are specified, the filename will precede the line number. NOTE: When used in conjunction with <b>-m</b>, the X-Mailfolder header has the same line number as the next (blank) line.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Suppress the output of warning messages about non-mailbox files, directories, etc.</dd> 
<dt><b>-r</b></dt> 
<dd>Generate a report of the names of the files containing emails matching the expression, along with a count of the number of matching emails.</dd> 
<dt><b>-R</b></dt> 
<dd>Causes grepmail to recurse any directories encountered.</dd> 
<dt><b>-s</b></dt> 
<dd>Return emails which match the size (in bytes) specified with this flag. Note that this size includes the length of the header. <p>Size constraints must be of the form of: <br/> - 12345: match size of exactly 12345 <br/> - &lt;12345, &lt;=12345, &gt;12345, &gt;=12345: match size less than, less than or equal, <br/> greater than, or greater than or equal to 12345 <br/> - 10000-12345: match size between 10000 and 12345 inclusive</p> </dd> 
<dt><b>-S</b></dt> 
<dd>Ignore signatures. The signature consists of everything after a line consisting of &quot;-- &quot;.</dd> 
<dt><b>-u</b></dt> 
<dd>Output only unique emails, by analogy to <i>sort -u</i>. Grepmail determines email uniqueness by the Message-ID header.</dd> 
<dt><b>-v</b></dt> 
<dd>Invert the sense of the search, by analogy to <i>grep -v</i>. This results in the set of emails printed being the complement of those that would be printed without the <b>-v</b> switch.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Search for only those lines which contain the pattern as part of a word group. That is, the start of the pattern must match the start of a word, and the end of the pattern must match the end of a word. (Note that the start and end need not be for the <i>same</i> word.) <p>If you are familiar with Perl regular expressions, this flag simply puts a &quot;\b&quot; before and after the search pattern.</p> </dd> 
<dt><b>-X</b></dt> 
<dd>Specify a regular expression for the signature separator. By default this pattern is '^-- $'.</dd> 
<dt><b>-Y</b></dt> 
<dd>Specify a pattern which indicates specific headers to be searched. The search will automatically treat headers which span multiple lines as one long line. This flag implies <b>-h</b>. <p>In the style of procmail, special strings in the pattern will be expanded as follows:</p> </dd>
</dl> 
<p>If the regular expression contains &quot;^TO:&quot; it will be substituted by</p>
<pre>  ^((Original-)?(Resent-)?(To|Cc|Bcc)|(X-Envelope|Apparently(-Resent)?)-To):
</pre>
<p>which should match all headers with destination addresses.</p>
<p>If the regular expression contains &quot;^FROM_DAEMON:&quot; it will be substituted by</p>

<pre>  (^(Mailing-List:|Precedence:.*(junk|bulk|list)|To: Multiple recipients of |(((Resent-)?(From|Sender)|X-Envelope-From):|&gt;?From )([^&gt;]*[^(.%@a-z0-9])?(Post(ma?(st(e?r)?|n)|office)|(send)?Mail(er)?|daemon|m(mdf|ajordomo)|n?uucp|LIST(SERV|proc)|NETSERV|o(wner|ps)|r(e(quest|sponse)|oot)|b(ounce|bs\.smtp)|echo|mirror|s(erv(ices?|er)|mtp(error)?|ystem)|A(dmin(istrator)?|MMGR|utoanswer))(([^).!:a-z0-9][-_a-z0-9]*)?[%@&gt;\t ][^&lt;)]*(\(.*\).*)?)?
</pre>
<p>which should catch mails coming from most daemons.</p>
<p>If the regular expression contains &quot;^FROM_MAILER:&quot; it will be substituted by</p>

<pre>  (^(((Resent-)?(From|Sender)|X-Envelope-From):|&gt;?From)([^&gt;]*[^(.%@a-z0-9])?(Post(ma(st(er)?|n)|office)|(send)?Mail(er)?|daemon|mmdf|n?uucp|ops|r(esponse|oot)|(bbs\.)?smtp(error)?|s(erv(ices?|er)|ystem)|A(dmin(istrator)?|MMGR))(([^).!:a-z0-9][-_a-z0-9]*)?[%@&gt;\t][^&lt;)]*(\(.*\).*)?)?$([^&gt;]|$))
</pre>
<p>(a stripped down version of &quot;^FROM_DAEMON:&quot;), which should catch mails coming from most mailer-daemons.</p>
<p>So, to search for all emails to or from &quot;Andy&quot;:</p>

<pre>  grepmail -Y '(^TO:|^From:)' Andy mailbox
</pre> 
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message summarizing the usage.</dd> 
<dt><b>--</b></dt> 
<dd>All arguments following <i>--</i> are treated as mail folders.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Count the number of emails. (&quot;.&quot; matches every email.)</p>

<pre>  grepmail -r . sent-mail
</pre>
<p>Get all email between 2000 and 3000 bytes about books</p>

<pre>  grepmail books -s 2000-3000 sent-mail
</pre>
<p>Get all email that you mailed yesterday</p>

<pre>  grepmail -d yesterday sent-mail
</pre>
<p>Get all email that you mailed before the first thursday in June 1998 that pertains to research (requires Date::Manip):</p>

<pre>  grepmail research -d &quot;before 1st thursday in June 1998&quot; sent-mail
</pre>
<p>Get all email that you mailed before the first of June 1998 that pertains to research:</p>

<pre>  grepmail research -d &quot;before 6/1/98&quot; sent-mail
</pre>
<p>Get all email you received since 8/20/98 that wasn't about research or your job, ignoring case:</p>

<pre>  grepmail -iv &quot;(research|job)&quot; -d &quot;since 8/20/98&quot; saved-mail
</pre>
<p>Get all email about mime but not about Netscape. Constrain the search to match the body, since most headers contain the text &quot;mime&quot;:</p>

<pre>  grepmail -b mime saved-mail | grepmail Netscape -v
</pre>
<p>Print a list of all mailboxes containing a message from Rodney. Constrain the search to the headers, since quoted emails may match the pattern:</p>

<pre>  grepmail -hl &quot;^From.*Rodney&quot; saved-mail*
</pre>
<p>Find all emails with the text &quot;Pilot&quot; in both the header and the body:</p>

<pre>  grepmail -hb &quot;Pilot&quot; saved-mail*
</pre>
<p>Print a count of the number of messages about grepmail in all saved-mail mailboxes:</p>

<pre>  grepmail -br grepmail saved-mail*
</pre>
<p>Remove any duplicates from a mailbox:</p>

<pre>  grepmail -u saved-mail
</pre>
<p>Convert a Gnus mailbox to mbox format:</p>

<pre>  grepmail . gnus-mailbox-dir/* &gt; mbox
</pre>
<p>Search for all emails to or from an address (taking into account wrapped headers and different header names):</p>

<pre>  grepmail -Y '(^TO:|^From:)' my@email.address saved-mail
</pre>
<p>Find all emails from postmasters:</p>

<pre>  grepmail -Y '^FROM_MAILER:' . saved-mail
</pre> <h2>FILES</h2>
<p>grepmail will <i>not</i> create temporary files while decompressing compressed archives. The last version to do this was 3.5. While the new design uses more memory, the code is much simpler, and there is less chance that email can be read by malicious third parties. Memory usage is determined by the size of the largest email message in the mailbox.</p> <h2>ENVIRONMENT</h2>
<p>The MAILDIR environment variable can be used to specify the default mail directory. This directory will be searched if the specified mailbox can not be found directly.</p>
<p>The HOME environment variable is also used to find mailboxes if they can not be found directly. It is also used to store grepmail state information such as its cache file.</p> <h2>BUGS AND LIMITATIONS</h2>
<dl> 
<dt>Patterns containing &quot;$&quot; may cause problems</dt> 
<dd>Currently I look for &quot;$&quot; followed by a non-word character and replace it with the line ending for the current file (either &quot;\n&quot; or &quot;\r\n&quot;). This may cause problems with complex patterns specified with -E, but I'm not aware of any.</dd> 
<dt>Mails without bodies cause problems</dt> 
<dd>According to RFC 822, mail messages need not have message bodies. I've found and removed one bug related to this. I'm not sure if there are others.</dd> 
<dt>Complex single-point dates not parsed correctly</dt> 
<dd>If you specify a point date like &quot;September 1, 2004&quot;, grepmail creates a date range that includes the entire day of September 1, 2004. If you specify a complex point date such as &quot;today&quot;, &quot;1st Monday in July&quot;, or &quot;9/1/2004 at 0:00&quot; grepmail may parse the time incorrectly. <p>The reason for this problem is that Date::Manip, as of version 5.42, forces default values for parsed dates and times. This means that grepmail has a hard time determining whether the user supplied certain time/date fields. (e.g. Did Date::Manip provide a default time of 0:00, or did the user specify it?) grepmail tries to work around this problem, but the workaround is inherently incomplete in some rare cases.</p> </dd> 
<dt>File names that look like flags cause problems.</dt> 
<dd>In some special circumstances, grepmail will be confused by files whose names look like flags. In such cases, use the <b>-e</b> flag to specify the search pattern.</dd>
</dl> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License (GPL) Version 2. See the file LICENSE in the distribution for details.</p> <h2>AUTHOR</h2>
<p>David Coppit &lt;david@coppit.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>elm</b>(1), <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>printmail</b>(1), <b>Mail::Internet</b>(3), <b><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></b>(5). Crocker, D. H., Standard for the Format of Arpa Internet Text Messages, RFC 822.</p>
