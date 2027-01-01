---
title: "makedat.maildrop(1)"
name: "makedat-maildrop"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedat-maildrop/"
description: "makedat – create GDBM/DB files for maildrop"
---

<p>makedat – create GDBM/DB files for maildrop</p> <h2>SYNOPSIS</h2>
<pre><code>makedat {-src=textfile} {-tmp=tmpfile} {-file=gdbmfile} [-cidr] [-hup=hupfile]</code></pre><h2>DESCRIPTION</h2>
<p>The gdbm family of functions in <b>maildrop</b> provides access to GDBM/DB databases - simple database files. The gdbm family of functions provide a way of quickly storing and looking up key/data pairs.</p>
<p>You can use any program to create GDBM/DB database files. <b>makedat</b> is a quick utility to create GDBM or DB files from plain text files.</p>
<p>The system administrator selects whether <b>maildrop</b> uses GDBM or DB database files and whether <b>makedat</b> creates GDBM or DB database files as well.</p>
<p>The <b>makedat</b> command may not be available to you. GDBM/DB support in <b>maildrop</b> is optional, and the system administrator may choose not to install GDBM/DB support and the <b>makedat</b> command.</p>
<p>To see whether GDBM or DB support is being used, run the command &quot;<b>maildrop -v</b>&quot;.</p>
<p>The <i>textfile</i> argument to <b>makedat</b> is a plain text file containing key/value pairs. Each line in the text file contains a key value, followed by a tab and a data value. The data value may be omitted, which defaults to &quot;1&quot;. For example, the following three lines:</p>
 <pre>example.com
domain.com&lt;tab&gt;ok
foo.domain.com&lt;tab&gt;bad</pre> <p>Three key/value pairs are created: example.com, value &quot;1&quot;; domain.com, value &quot;ok&quot;, and &quot;foo.domain.com&quot;, value &quot;bad&quot;.</p>
<p>Empty lines in <i>textfile</i>, and lines starting with the # character, are ignored.</p>
<p><i>textfile</i> can be &quot;-&quot;, in which case standard input is used.</p>
<p><i>gdbmfile</i> is the GDBM/DB file to create. If this file exists, its existing contents are replaced.</p>
<p><i>tmpfile</i> is a name of a temporary file in the same directory as <i>gdbmfile</i>. <i>tmpfile</i> is used by <b>makedat</b> to create the GDBM file, then <i>tmpfile</i> is renamed to <i>gdbmfile</i>.</p>
<p>This approach foregoes any need for locking in order to be able to dynamically update GDBM/DB files used by <b>maildrop</b>'s gdbm functions. However, <b>makedat</b> does not use any locks on <i>tmpfile</i>, so multiple instances of <b>makedat</b> using the same <i>tmpfile</i> are prohibited.</p>
<p>The <b>-cidr</b> flag specifies that the key is an IP netblock in CIDR notation. This flag requires the Net::CIDR Perl module to be installed separately. Download Net::CIDR from <b>http://www.cpan.org</b>.</p>
<p>If the file named by the <b>-hup</b> parameter exists and contains a numerical PID, <b>makedat</b> reads the PID and sends a SIGHUP to that process.</p> <h2>READING SUBDIRECTORIES</h2>
<p>The <b>-src</b> parameter can specify a directory instead of a text file. This has the effect of concatenating all files in that directory (subject to the following checks) and then using the result as the <i>textfile</i>. The following checks are made:</p>

<p>•Files whose names contain a tilde, “~” are skipped over.</p>

<p>•Files whose names end with the following suffixes result in an error message: “.rpmsave”, “.rpmnew”, and “.dpkg-<i>suffix</i>”. These files are backup files created by package manager when updating to a newer version of the package and contain the old or the new version of a configuration file whose settings may be new or obsolete.</p><p>The contents of the file whose name does not have the suffix should be checked against the backup. The backup file should be deleted after making any needed manual changes to the configuration file.</p> 
<p>•Files whose names end with the “.dist” suffix is also treated as a configuration file backup or template, but with the following exception: the “.dist” file gets ignored and automatically skipped over, without any error message, if the suffix-less file exists and its modification time is more recent than the “.dist” file's modification time.</p><p>Otherwise an error message gets reported. Resolving the error message is done by either copying the “.dist” file or editing and saving the file without the suffix (resulting in a newer timestamp).</p> <h2>BUGS</h2>
<p>There are historical reasons why database functions in maildrop are called gdbm functions. The initial implementation used GDBM functions exclusively. The ability to use the DB library instead of the GDBM library has been added later.</p> <h2>EXAMPLE</h2> <pre>makedat blacklist /etc/mail/blacklist.tmp /etc/mail/blacklist.dat</pre> <p>Takes blacklist, and creates /etc/mail/blacklist.dat, using /etc/mail/blacklist.tmp as a temporary file.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[1], <b></b><b>maildropgdbm</b>(5)[2].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>maildropgdbm</b>(5)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropgdbm.html</p>
