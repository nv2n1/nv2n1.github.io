---

title: "mboxgrep(1)"
name: "mboxgrep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mboxgrep/"
description: "mboxgrep – displays email messages matching a pattern"
---

<p>mboxgrep – displays email messages matching a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>mboxgrep [OPTIONS] PATTERN [MAILBOX]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page refers to <b>mboxgrep</b> version <b>0.7.13</b>.</p>
<p><b>mboxgrep</b> scans a <i>MAILBOX</i> and displays messages matching <i>PATTERN.</i></p>
<p>If a mailbox name is omitted, or a single dash (-) is given instead, it reads from standard input. It can read mbox folders or output from another <b>mboxgrep</b> process from standard input.</p>
<p><b>mboxgrep</b> understands POSIX regular expressions, as well as Perl compatible regular expressions (if enabled at compile time). <i>MAILBOX</i> can be either a:</p>
<dl> 
<dt>•</dt> 
<dd>mbox folder (either plain or compressed)</dd> 
<dt>•</dt> 
<dd>MH folder</dd> 
<dt>•</dt> 
<dd>Gnus nnmh or nnml folder</dd> 
<dt>•</dt> 
<dd>qmail-style maildir folder</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display a help screen and exit.</dd> 
<dt>-V, --version</dt> 
<dd>Display version and copyright information and exit.</dd> 
<dt>-r, --recursive</dt> 
<dd>Descend into directories recursively.</dd> 
<dt>-E, --extended-regexp</dt> 
<dd>PATTERN is an extended regular expression. This is default.</dd> 
<dt>-G, --basic-regexp </dt> 
<dd>PATTERN is a basic regular expression.</dd> 
<dt>-P, --perl-regexp</dt> 
<dd>PATTERN is a Perl regular expression. Works only if enabled at compile time.</dd> 
<dt>-e, --regexp=PATTERN</dt> 
<dd>Use PATTERN as a regular expression.</dd> 
<dt>-i, --ignore-case</dt> 
<dd>Ignore case distinctions.</dd> 
<dt>-v, --invert-match</dt> 
<dd>Select messages which don't match PATTERN.</dd> 
<dt>-H, --headers</dt> 
<dd>Match PATTERN against message headers.</dd> 
<dt>-B, --body</dt> 
<dd>Match PATTERN against message body.</dd> 
<dt>-l, --file-lock=METHOD</dt> 
<dd>Select file locking METHOD. METHOD is `fcntl', `flock', or `none'.</dd> 
<dt>-nl, --no-file-lock</dt> 
<dd>Do not lock files. This option is meaningful only if a mbox folder (see below) is scanned.</dd> 
<dt>-c, --count</dt> 
<dd>Suppress normal output and print a count of matching messages.</dd> 
<dt>-o, --output=MAILBOX</dt> 
<dd>Suppress normal output and write messages to destination MAILBOX instead.</dd> 
<dt>-p, --pipe=COMMAND</dt> 
<dd>Pipe each found message to COMMAND</dd> 
<dt>-d, --delete</dt> 
<dd>Suppress normal output and delete selected messages instead. Use with caution.</dd> 
<dt>-nd, --no-duplicates</dt> 
<dd>Ignore duplicate messages.</dd> 
<dt>-m, --mailbox-format=TYPE</dt> 
<dd>Select input and output mailbox TYPE. TYPE can be either `mbox' (default), `zmbox' (gzip compressed mbox), `bz2mbox' (bzip2 compressed mbox), `mh', `nnml', `nnmh' or `maildir'.</dd> 
<dt>-s, --no-messages</dt> 
<dd>Suppress most error messages.</dd> 
<dt>--debug</dt> 
<dd>Print messages useful for debugging.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Search $MAIL for messages from Dirty Harry:</dd>
</dl>
<p>mboxgrep '^From:.*callahan@sanfranciscopolice\.org' $MAIL</p>
<dl> 
<dt>•</dt> 
<dd>Re-mail to George messages that mention his name:</dd>
</dl>
<p>mboxgrep --pipe=&quot;/usr/lib/sendmail george&quot; --ignore-case george ~/Mail/*</p>
<dl> 
<dt>•</dt> 
<dd>Display all messages contained in folder ~/Mail/incoming, except those that appear to originate from AOL:</dd>
</dl>
<p>mboxgrep -v 'Received:.*aol\.com' ~/Mail/incoming</p>
<dl> 
<dt>•</dt> 
<dd>Do a case-insensitive scan of ~/Mail/incoming for messages with subject ``Weekly News'' and write them to folder ~/Mail/archive:</dd>
</dl>
<p>mboxgrep -o ~/Mail/archive -H -i '^Subject: Weekly News' ~/Mail/incoming</p>
<dl> 
<dt>•</dt> 
<dd>Count all messages stored in folder spam, ignoring duplicates:</dd>
</dl>
<p>mboxgrep -nd -c . spam</p> <h2>BUGS</h2>
<p>Report them to address below.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/1-perlre/">perlre</a>(1), <a href="/docs/linux/man/5-mbox/">mbox</a>(5), RFC 2822, RFC 4155</p> <h2>DEDICATION</h2>
<p>Mboxgrep is dedicated in loving memory of Vicky, my cat who died of tumor on Sep 12, 2002.</p>
<p>You haven't been long with us, but you gave us a lot of joy and all your big heart that stopped ticking too early. I will never forget you. Sleep well, little friend.</p> <h2>HOMEPAGE</h2>
<p>https://www.mboxgrep.org/</p> <h2>GIT</h2>
<p>https://git.datatipp.se/dspiljar/mboxgrep</p>
<p>https://github.com/dspiljar/mboxgrep</p> <h2>AUTHOR</h2>
<p>Daniel Spiljar &lt;dspiljar@datatipp.se&gt;</p>
