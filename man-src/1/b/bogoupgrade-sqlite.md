---
title: "bogoupgrade-sqlite(1)"
name: "bogoupgrade-sqlite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bogoupgrade-sqlite/"
description: "bogoupgrade – upgrades bogofilter database to current version"
---

<p>bogoupgrade – upgrades bogofilter database to current version</p> <h2>SYNOPSIS</h2>
<pre><code>bogoupgrade [-h] -d directory [-i input file] [-o output file] [-b path to bogoutil]</code></pre><h2>DESCRIPTION</h2>
<p><b>bogoupgrade</b> is a command to upgrade bogofilter's databases from an old format to the current format. Since the format of the database changes once in a while, the utility is designed to make the upgrade easy.</p> <h2>OPTIONS</h2>
<p>The <b>-h</b> option prints the help message and exits.</p>
<p>The <b>-d</b> specifies the directory with the wordlists for converting. This option is used when converting from multiple, separate wordlists (spamlist.db and goodlist.db - containing spam and ham tokens, respectively) to a combined wordlist (wordlist.db) which contains both spam and ham tokens.</p>
<p>The <b>-i</b> specifies the input file to be converted. It should be a text file containing message counts, and possibly data. If there is no data in the text file, there should be a Berkeley DB file in the same directory as the text file which contains the data.</p>
<p>The <b>-o</b> specifies the output Berkeley DB file.</p>
<p>The <b>-b</b> gives the path to the <b>bogoutil</b> command. It defaults to 'bogoutil', in the hopes that your shell will find it.</p> <h2>UPGRADING</h2>
<p>Follow these instructions to upgrade bogofilter's databases to the latest version.</p>

<p>1.Stop all instances of bogofilter. While the upgrade tools lock the database files, the upgrade may take a long time if you have a busy site. Don't forget to stop cron jobs or daemons that fetch and process mail and could fire off bogofilter.</p>

<p>2.Backup your data. Let's assume that you said:</p> <pre>$ <b>mv ~/.bogofilter ~/.bogofilter.safe</b>
$ <b>mkdir ~/.bogofilter</b></pre> 
<p>3.If your bogofilter version is less than 0.7, say:</p> <pre>$ <b>bogoupgrade -i ~/.bogofilter.safe/goodlist -o ~/.bogofilter/goodlist.db</b>
$ <b>bogoupgrade -i ~/.bogofilter.safe/badlist -o ~/.bogofilter/spamlist.db</b></pre> <p>If your bogofilter version is 0.7 or greater, say:</p>
 <pre>$ <b>bogoupgrade -i ~/.bogofilter.safe/hamlist.count -o ~/.bogofilter/goodlist.db</b>
$ <b>bogoupgrade -i ~/.bogofilter.safe/spamlist.count -o ~/.bogofilter/spamlist.db</b></pre> 
<p>4.Current versions of bogofilter use a combined wordlist that holds both spam and non-spam tokens. It is named wordlist.db. If you're updating from a version older than 0.14.0 that has separate wordlists (named goodlist.db and spamlist.db), use:</p> <pre>$ <b>bogoupgrade -d ~/.bogofilter.safe</b></pre> 
<p>5.Done. Restart any stopped daemons, cron tasks, etc.</p> <h2>AUTHOR</h2>
<p><b>bogoupgrade</b> was written by Gyepi Sam &lt;gyepi@praxis-sw.com&gt; and David Relson &lt;relson@osagesoftware.com&gt;.</p>
<p>For updates, see <b>the bogofilter project page</b>[1].</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1), <a href="/docs/linux/man/1-bogolexer/">bogolexer</a>(1), <a href="/docs/linux/man/1-bogotune/">bogotune</a>(1), <a href="/docs/linux/man/1-bogoutil/">bogoutil</a>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the bogofilter project page</dd>
</dl>
<p>http://bogofilter.sourceforge.net/</p>
