---

title: "sa-awl(1)"
name: "sa-awl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sa-awl/"
description: "sa-awl – examine and manipulate SpamAssassin's auto-welcomelist db"
---

<p>sa-awl – examine and manipulate SpamAssassin's auto-welcomelist db</p> <h2>SYNOPSIS</h2>
<pre><code>sa-awl [--clean] [--dry-run] [--min n] [dbfile]</code></pre><h2>DESCRIPTION</h2>
<p>Check or clean a SpamAssassin auto-welcomelist (AWL) database file.</p>
<p>The name of the file is specified after any options, as &quot;dbfile&quot;. The default is &quot;$HOME/.spamassassin/auto-welcomelist&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--clean</dt> 
<dd>Clean out infrequently-used AWL entries. The &quot;--min&quot; switch can be used to select the threshold at which entries are kept or deleted.</dd> 
<dt>--dry-run</dt> 
<dd>When specified with th &quot;--clean&quot; option it displays the infrequently-used AWL entries that will be deleted. The &quot;--min&quot; switch can be used to select the threshold at which entries are kept or deleted.</dd> 
<dt>--min n</dt> 
<dd>Select the threshold at which entries are kept or deleted when &quot;--clean&quot; is used. The default is 2, so entries that have only been seen once are deleted.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output looks like this:</p>

<pre>     AVG  (TOTSCORE/COUNT)  --  EMAIL|ip=IPBASE
</pre>
<p>For example:</p>

<pre>     0.0         (0.0/7)  --  dawson@example.com|ip=208.192
    21.8        (43.7/2)  --  mcdaniel_2s2000@example.com|ip=200.106
</pre>
<p>&quot;AVG&quot; is the average score; &quot;TOTSCORE&quot; is the total score of all mails seen so far; &quot;COUNT&quot; is the number of messages seen from that sender; &quot;EMAIL&quot; is the sender's email address, and &quot;IPBASE&quot; is the <b>AWL base IP address</b>.</p>
<p><b>AWL base IP address</b> is a way to identify the sender's IP address they frequently send from, in an approximate way, but remaining hard for spammers to spoof. The algorithm is as follows:</p>

<pre>  - take the last Received header that contains a public IP address -- namely
    one which is not in private, unrouted IP space.
  - chop off the last two octets, assuming that the user may be in an ISP's
    dynamic address pool.
</pre>
