---
title: "lbdb-fetchaddr(1)"
name: "lbdb-fetchaddr"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lbdb-fetchaddr/"
description: "lbdb-fetchaddr – grab addresses from mails and append them to lbdb database"
---

<p>lbdb-fetchaddr – grab addresses from mails and append them to lbdb database</p> <h2>SYNOPSIS</h2>
<pre><code>lbdb-fetchaddr [-d dateformat] [-x headerfieldlist] [-c charset] [-a] [-f databasefile]
lbdb-fetchaddr [-v|-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>lbdb-fetchaddr</b> is a shell script which reads a mail on stdin. It extracts the contents of some header fields (default: `<b>From:</b>', `<b>To:</b>', `<b>Cc:</b>', `<b>Resent-From:</b>', and `<b>Resent-To:</b>') from the mail header (only addresses with a real name) and appends them to the database file, which defaults to <i>$XDG_DATA_HOME/lbdb/m_inmail.db</i> or <i>$HOME/.lbdb/m_inmail.utf-8</i> if the latter already exists (backward compatibility).</p>
<p>For performance issues <b>lbdb-fetchaddr</b> appends new addresses to this file without removing duplicates. To get rid of duplicates, the program <b>lbdb-munge</b> exists, which is run by <b>m_inmail</b> if needed and removes duplicates.</p>
<p>To use this program, put the following lines into your <i>$HOME/.procmailrc:</i></p>
<pre>     :0hc
     | lbdb-fetchaddr</pre>
<p><b>lbdb-fetchaddr</b> writes the actual date to the third column of the database by using <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). It uses &quot;%Y-%m-%d %H:%M&quot; as the default date format (e.g. &quot;1999-04-29 14:33&quot;). You can change this by using the <b>-d</b> option to select a different date format string as parameter of lbdb-fetchaddr command like</p>
<pre>     :0hc
     | lbdb-fetchaddr -d &quot;%y-%m-%d&quot;</pre><p>which results in e.g. &quot;99-04-29&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print version number of lbdb-fetchaddr.</dd> 
<dt><b>-h</b></dt> 
<dd>Print short help of lbdb-fetchaddr.</dd> 
<dt><b>-d</b><i> dateformat</i></dt> 
<dd>Use the given date format using <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) syntax.</dd> 
<dt><b>-x</b><i> headerfields</i></dt> 
<dd>A colon separated list of header fields, which should be searched for mail addresses. If this option isn't given, we fall back to `<b>from:to:cc:resent-from:resent-to</b>'.</dd> 
<dt><b>-c</b><i> charset</i></dt> 
<dd>The charset which will be used to write the database. This should be the charset which the application expects (normally the one from your current locale). If this option isn't given, we fall back to `<b>utf-8</b>'.</dd> 
<dt><b>-a</b></dt> 
<dd>Also grab addresses without a real name. Use the local part of the mail address as real name.</dd> 
<dt><b>-f</b><i> databasefile</i></dt> 
<dd>Use the given file for storing the grabbed addresses instead of using the <i>$XDG_DATA_HOME/lbdb/m_inmail.db</i> resp. <i>$HOME/.lbdb/m_inmail.utf-8</i> default.</dd>
</dl> <h2>FILES</h2>
<p><i>$XDG_DATA_HOME/lbdb/m_inmail.db</i> <br/> <i>$HOME/.lbdb/m_inmail.utf-8</i> (old version before using $XDG_DATA_HOME) <br/> <i>$HOME/.lbdb/m_inmail.list</i> (old version used for ISO-8859-15 encoded addresses) <br/> <i>/usr/libexec/lbdb/fetchaddr</i> <br/> <i>/usr/libexec/lbdb/m_inmail</i></p> <h2>SEE ALSO</h2>
<p><b>lbdbq</b>(1), <b>lbdb_dotlock</b>(1), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></b>(5), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3).</p> <h2>CREDITS</h2>
<p>Most of the really interesting code of this program (namely, the RFC 822 address parser used by lbdb-fetchaddr) was stolen from Michael Elkins' mutt mail user agent. Additional credits go to Brandon Long for putting the query functionality into mutt.</p> <h2>AUTHOR</h2>
<p>The lbdb package was written by Thomas Roessler &lt;roessler@guug.de&gt; and is now maintained and extended by Roland Rosenfeld &lt;roland@spinnaker.de&gt;.</p>
