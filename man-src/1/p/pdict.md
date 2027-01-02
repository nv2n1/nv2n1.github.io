---
title: "pdict(1)"
name: "pdict"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdict/"
description: "pdict – a perl client for accessing network dictionary servers"
---

<p>pdict – a perl client for accessing network dictionary servers</p> <h2>SYNOPSIS</h2>
<pre><code>pdict [OPTIONS] word</code></pre><h2>DESCRIPTION</h2>
<p><b>pdict</b> is a client for the Dictionary server protocol (DICT), which is used to query natural language dictionaries hosted on a remote machine. When used in the most simple way,</p>

<pre>    % pdict word
</pre>
<p><b>pdict</b> will look for definitions of <i>word</i> in the dictionaries hosted at <b>dict.org</b>. If no definitions are found, then dict will look for words which are similar, and list them:</p>

<pre>    % pdict bonana
      no definition for &quot;bonana&quot; - perhaps you meant:
        banana, bonanza, Banana, Bonanza, Bonasa
</pre>
<p>This feature is only available if the remote DICT server supports the <i>soundex</i> or <i>Levenshtein</i> matching strategies. You can use the <b>-stats</b> switch to find out for yourself.</p>
<p>You can specify the hostname of the DICT server using the <b>-h</b> option:</p>

<pre>    % pdict -h dict.org dictionary
</pre>
<p>A DICT server can support a number of databases; you can use the <b>-d</b> option to specify a particular database. For example, you can look up computer-related terms in the Free On-line Dictionary Of Computing (FOLDOC) using:</p>

<pre>    % pdict -h dict.org -d foldoc byte
</pre>
<p>To find out what databases (dictionaries) are available on a server, use the <b>-dbs</b> option:</p>

<pre>    % pdict -dbs
</pre>
<p>There are many dictionaries hosted on other servers around the net; a list of some of them can be found at</p>

<pre>    http://www.dict.org/links.html
</pre> <h3>MATCHING</h3>
<p>Instead of requesting word definitions, you can use pdict to request a list of words which match a pattern. For example, to look for four-letter words starting in 'b' and ending in 'p', you would use:</p>

<pre>    % pdict -match -strategy re '^b..p$'
</pre>
<p>The <b>-match</b> option says you want a list of matching words rather than a definition. The <b>-strategy re</b> says to use POSIX regular expressions when matching the pattern <b>^b..p$</b>.</p>
<p>Most DICT servers support a number of matching strategies; you can get a list of the strategies provided by a server using the <b>-strats</b> switch:</p>

<pre>    % pdict -h dict.org -strats
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <i>server</i> or <b>-host</b> <i>server</i></dt> 
<dd>The hostname for the DICT server. If one isn't specified then defaults to <b>dict.org</b>.</dd> 
<dt><b>-p</b> <i>port</i> or <b>-port</b> <i>port</i></dt> 
<dd>Specify the port for connections (default is 2628, from RFC 2229).</dd> 
<dt><b>-d</b> <i>dbname</i> or <b>-database</b> <i>dbname</i></dt> 
<dd>The name of a specific database (dictionary) to query.</dd> 
<dt><b>-m</b> or <b>-match</b></dt> 
<dd>Look for words which match the pattern (using the specified strategy).</dd> 
<dt><b>-i</b> <i>dbname</i> or <b>-info</b> <i>dbname</i></dt> 
<dd>Request information on the specified database. Typically results in a couple of pages of text.</dd> 
<dt><b>-c</b> <i>string</i> or <b>-client</b> <i>string</i></dt> 
<dd>Specify the CLIENT identification string sent to the DICT server.</dd> 
<dt><b>-D</b> or <b>-dbs</b></dt> 
<dd>List the available databases (dictionaries) on the DICT server.</dd> 
<dt><b>-s</b> <i>strategy</i> or <b>-strategy</b> <i>strategy</i></dt> 
<dd>Specify a matching strategy. Used in combination with <b>-match</b>.</dd> 
<dt><b>-S</b> or <b>-strats</b></dt> 
<dd>List the matching strategies (used in -strategy) supported by the DICT server.</dd> 
<dt><b>-I</b> or <b>-serverinfo</b></dt> 
<dd>Request information on the selected DICT server.</dd> 
<dt><b>-help</b></dt> 
<dd>Display a short help message including command-line options.</dd> 
<dt><b>-doc</b></dt> 
<dd>Display the full documentation for <b>pdict</b>.</dd> 
<dt><b>-version</b></dt> 
<dd>Display the version of <b>pdict</b></dd> 
<dt><b>-verbose</b></dt> 
<dd>Display verbose information as <b>pdict</b> runs.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display debugging information as <b>pdict</b> runs. Useful mainly for developers.</dd>
</dl> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<ul> <li><b>pdict</b> doesn't know how to handle firewalls.</li> <li>The authentication aspects of RFC 2229 aren't currently supported.</li> <li>Display of list results (eg from <b>-strats</b> and <b>-dbs</b>) could be better.</li> <li><b>pdict</b> isn't very smart at handling combinations of options.</li> <li>Currently no support for a configuration file - will add one soon.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>www.dict.org</dt> 
<dd>The DICT home page, with all sorts of useful information. There are a number of other DICT clients available.</dd> 
<dt>dict</dt> 
<dd>The C dict client written by Rik Faith; the options are pretty much lifted from Rik's client.</dd> 
<dt>RFC 2229</dt> 
<dd>The document which defines the DICT network protocol. <p>http://www.cis.ohio-state.edu/htbin/rfc/rfc2229.html</p> </dd> 
<dt>Net::Dict</dt> 
<dd>The perl module which implements the client API for RFC 2229.</dd>
</dl> <h2>VERSION</h2>
<p>$Revision: 1.2 $</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Neil Bowers. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
