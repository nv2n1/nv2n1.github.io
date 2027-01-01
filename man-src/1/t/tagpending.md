---
title: "tagpending(1)"
name: "tagpending"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tagpending/"
description: "tagpending – tags bugs that are to be closed in the latest changelog as pending"
---

<p>tagpending – tags bugs that are to be closed in the latest changelog as pending</p> <h2>SYNOPSIS</h2>
<pre><code>tagpending [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>tagpending</b> parses debian/changelog to determine which bugs would be closed if the package were uploaded. Each bug is then marked as pending, using <b>bts</b>(1) if it is not already so.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--noact</b></dt> 
<dd>Check whether any bugs require tagging, but do not actually do so.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Do not output any messages.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>List each bug checked and tagged in turn.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Do not query the BTS, but (re)tag all bugs closed in the changelog.</dd> 
<dt><b>--comments</b></dt> 
<dd>Include the changelog header line and the entries relating to the tagged bugs as comments in the generated mail. This is the default. <p>Note that when used in combination with <b>--to</b>, the header line output will always be that of the most recent version.</p> </dd> 
<dt><b>--no-comments</b></dt> 
<dd>Do not include changelog entries in the generated mail.</dd> 
<dt><b>-c</b>, <b>--confirm</b></dt> 
<dd>Tag bugs as both confirmed and pending.</dd> 
<dt><b>-t</b>, <b>--to</b> <i>version</i></dt> 
<dd>Parse changelogs for all versions strictly greater than <i>version</i>. <p>Equivalent to <b>dpkg-parsechangelog</b>'s <b>-v</b> option.</p> </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Display the message which would be sent to the BTS and, except when <b>--noact</b> was used, prompt for confirmation before sending it.</dd> 
<dt><b>-w</b>, <b>--wnpp</b></dt> 
<dd>For each bug that does not appear to belong to the current package, check whether it is filed against wnpp. If so, tag it. This allows e.g. ITAs and ITPs closed in an upload to be tagged.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bts</b>(1) and <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>This program is Copyright 2008 by Adam D. Barratt &lt;adam@adam-barratt.org.uk&gt;.</p>
<p>The shell script tagpending, on which this program is based, is Copyright 2004 by Joshua Kwan &lt;joshk@triplehelix.org&gt; with changes copyright 2004-7 by their respective authors.</p>
<p>This program is licensed under the terms of the GPL, either version 2 of the License, or (at your option) any later version.</p>
