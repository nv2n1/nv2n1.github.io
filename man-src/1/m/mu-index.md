---
title: "mu-index(1)"
name: "mu-index"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-index/"
description: "mu-index – index e-mail messages stored in Maildirs"
---

<p>mu-index – index e-mail messages stored in Maildirs</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] index</code></pre><h2>DESCRIPTION</h2>
<p><b>mu index</b> is the <b>mu</b> command for scanning the messages in Maildir directories and storing the results in a Xapian database. The data can then be queried using <b>mu-find</b>(1).</p>

<p>Before you can run <b>mu index</b>, you must initialize <b>mu</b> and its database with <b>mu-init</b>(1).</p>

<p><b>mu index</b> understands Maildirs as defined by Daniel Bernstein for <b>qmail</b>(7). In addition, it understands recursive Maildirs (Maildirs within Maildirs), Maildir++. It also supports VFAT-based Maildirs which use &quot;<b>!&quot;</b> or &quot;<b>;&quot;</b> as the separators, instead of the standard &quot;<b>:&quot;</b>.</p>

<p>E-mail messages are only considered for indexing if they reside in a directory named either cur<b> or new</b>. The special (as per the Maildir-specification) directory tmp<b> is ignored, as are some cache directories for some other</b> <b>mail-clients. Other directories are scanned recursively.</b></p>

<p>Symbolic links are followed, and the directories can be spread over multiple filesystems; however, note that moving files around is much faster when they all reside on a single file-system. Be careful to avoid self-referential symlinks!</p>

<p>If there is a file called .noindex<b> in a directory, the contents of that</b> <b>directory and all of its subdirectories will be ignored. This can be useful to</b> <b>exclude certain directories from the indexing process, for example directories</b> <b>with spam-messages.</b></p>

<p>If there is a file called .noupdate<b> in a directory, the contents of that</b> <b>directory and all of its subdirectories will be ignored. This can be useful to</b> <b>speed up things you have some maildirs that never change.</b></p>

<p>.noupdate<b> does not affect already-indexed messages: you can still search for</b> <b>them. .noupdate</b> is ignored when you start indexing with an empty database (such as directly after <b>mu init</b>).</p>

<p>There also the option <b>--lazy-check</b> which can greatly speed up indexing; see below for details.</p>

<p>A first run of <b>mu index</b> may take a few minutes if you have a lot of mail (tens or hundreds of thousands of messages). Fortunately, such a full scan needs to be done only rarely; after that, it suffices to index just the changes, which goes much faster. See <b>PERFORMANCE (i,ii,iii)</b> below for more information.</p>

<p>The optional cleanup-phase of the indexing-process is the removal of messages from the database for which there is no longer a corresponding file in the Maildir. If you do not want this, you can use <b>-n</b>, <b>--nocleanup</b>.</p>

<p>When <b>mu index</b> catches one of the signals <b>SIGINT</b>, <b>SIGHUP</b> or <b>SIGTERM</b> (e.g., when you press <b>Ctrl-C</b> during the indexing process), it attempts to shutdown gracefully: save and commit data and close the database etc. If it receives another signal (e.g., when pressing Ctrl-C once more), <b>mu index</b> will terminate immediately.</p> <h2>INDEX OPTIONS</h2> <h3>--lazy-check</h3>
<p>In lazy-check mode, <b>mu</b> does not consider messages for which the time-stamp (<b>ctime</b>) of the directory in which they reside, has not changed since the previous time this directory was checked.</p>

<p>This is much faster than the non-lazy check, but won't update messages that have changed (rather than having been added or removed), since merely editing a message does not update the directory time-stamp. Of course, you can run <b>mu-index</b> occasionally without <b>--lazy-check</b>, to pick up such messages.</p>

<p>Furthermore, in lazy-check mode, files which have a <b>ctime</b> smaller than the time the previous indexing operation was completed, are ignored. This helps for the use-case where new messages can appear in big maildirs.</p> <h3>--nocleanup</h3>
<p>Disable the database cleanup that <b>mu</b> does by default after indexing.</p> <h3>--reindex</h3>
<p>Perform a complete reindexing of all the messages in the maildir.</p> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>ENCRYPTION</h2>
<p><b>mu index</b> does <i>not</i> decrypt messages, and only the metadata (such as headers) of encrypted messages makes it to the database. <b>mu view</b> and <b>mu4e</b> can decrypt messages, but those work with the message directly and the information is not added to the database.</p> <h2>PERFORMANCE</h2> <h3>indexing in ancient times (2009?)</h3>
<p>As a non-scientific benchmark, a simple test on the author's machine (a Thinkpad X61s laptop using Linux 2.6.35 and an ext3 file system) with no existing database, and a maildir with 27273 messages:</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
$ time mu index --quiet
66,65s user 6,05s system 27% cpu 4:24,20 total
</pre> <p>(about 103 messages per second)</p>

<p>A second run, which is the more typical use case when there is a database already, goes much faster:</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
$ time mu index --quiet
0,48s user 0,76s system 10% cpu 11,796 total
</pre> <p>(more than 56818 messages per second)</p>

<p>Note that each test flushes the caches first; a more common use case might be to run <b>mu index</b> when new mail has arrived; the cache may stay quite `warm' in that case:</p>
 <pre>$ time mu index --quiet
0,33s user 0,40s system 80% cpu 0,905 total
</pre> <p>which is more than 30000 messages per second.</p> <h3>indexing in 2012</h3>
<p>As per June 2012, we did the same non-scientific benchmark, this time with an Intel i5-2500 CPU @ 3.30GHz, an ext4 file system and a maildir with 22589 messages. We start without an existing database.</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
$ time mu index --quiet
27,79s user 2,17s system 48% cpu 1:01,47 total
</pre> <p>(about 813 messages per second)</p>

<p>A second run, which is the more typical use case when there is a database already, goes much faster:</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
$ time mu index --quiet
0,13s user 0,30s system 19% cpu 2,162 total
</pre> <p>(more than 173000 messages per second)</p> <h3>indexing in 2016</h3>
<p>As per July 2016, we did the same non-scientific benchmark, again with the Intel i5-2500 CPU @ 3.30GHz, an ext4 file system. This time, the maildir contains 72525 messages.</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
$ time mu index --quiet
40,34s user 2,56s system 64% cpu 1:06,17 total
</pre> <p>(about 1099 messages per second).</p> <h3>indexing in 2022</h3>
<p>A few years later and it is June 2022. There's a lot more happening during indexing, but indexing became multi-threaded and machines are faster; e.g. this is with an AMD Ryzen Threadripper 1950X (16 cores) @ 3.399GHz.</p>

<p>The instructions are a little different since we have a proper repeatable benchmark now. After building,</p>
 <pre>$ sudo sh -c 'sync &amp;&amp; echo 3 &gt; /proc/sys/vm/drop_caches'
% THREAD_NUM=4 build/lib/tests/bench-indexer -m perf
# random seed: R02Sf5c50e4851ec51adaf301e0e054bd52b
1..1
# Start of bench tests
# Start of indexer tests
indexed 5000 messages in 20 maildirs in 3763ms; 752 μs/message; 1328 messages/s (4 thread(s))
ok 1 /bench/indexer/4-cores
# End of indexer tests
# End of bench tests
</pre> 
<p>Things are again a little faster, even though the index does a lot more now (text-normalization, and pre-generating message-sexps). A faster machine helps, too!</p> <h3>recent releases</h3>
<p>Indexing the same 93000-message mail corpus with the last few releases:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">release</td> <td>time (sec)</td> <td>notes</td> </tr> <tr> <td style="text-align: right;">1.4</td> <td>160s</td> </tr> <tr> <td style="text-align: right;">1.6</td> <td>178s</td> </tr> <tr> <td style="text-align: right;">1.8</td> <td>97s</td> </tr> <tr> <td style="text-align: right;">1.10</td> <td>120s</td> <td>adds html indexing, sexp-caching</td> </tr> <tr> <td style="text-align: right;">1.11 (master)</td> <td>96s</td> <td>adds language-guessing, batch-size=50000</td> </tr>
</table>

<p>Quite some variation!</p>

<p>Over time new features / refactoring can change the timings quite a bit. At least for now, the latest code is both the fastest and the most feature-rich.</p> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b>mu</b>(1), <b>mu-init</b>(1), <b>mu-find</b>(1), <b>mu-cfind</b>(1)</p>
