---
title: "expn(1)"
name: "expn"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expn/"
description: "expn – recursively expand mail aliases"
---

<p>#!/usr/bin/perl</p> <h2>NAME</h2>
<p>expn - recursively expand mail aliases</p> <h2>SYNOPSIS</h2>
<pre><code>expn [-a] [-v] [-w] [-d] [-1] user[@hostname] [user[@hostname]]...</code></pre><h2>DESCRIPTION</h2>
<p><b>expn</b> will use the SMTP <b>expn</b> and <b>vrfy</b> commands to expand mail aliases. It will first look up the addresses you provide on the command line. If those expand into addresses on other systems, it will connect to the other systems and expand again. It will keep doing this until no further expansion is possible.</p> <h2>OPTIONS</h2>
<p>The default output of <b>expn</b> can contain many lines which are not valid email addresses. With the <i>-aa</i> flag, only expansions that result in legal addresses are used. Since many mailing lists have an illegal address or two, the single <i>-a</i>, address, flag specifies that a few illegal addresses can be mixed into the results. More <i>-a</i> flags vary the ratio. Read the source to track down the formula. With the <i>-a</i> option, you should be able to construct a new mailing list out of an existing one.</p>
<p>If you wish to limit the number of levels deep that <b>expn</b> will recurse as it traces addresses, use the <i>-1</i> option. For each <i>-1</i> another level will be traversed. So, <i>-111</i> will traverse no more than three levels deep.</p>
<p>The normal mode of operation for <b>expn</b> is to do all of its work silently. The following options make it more verbose. It is not necessary to make it verbose to see what it is doing because as it works, it changes its <b>argv</b>[0] variable to reflect its current activity. To see how it is expanding things, the <i>-v</i>, verbose, flag will cause <b>expn</b> to show each address before and after translation as it works. The <i>-w</i>, watch, flag will cause <b>expn</b> to show you its conversations with the mail daemons. Finally, the <i>-d</i>, debug, flag will expose many of the inner workings so that it is possible to eliminate bugs.</p> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>FILES</h2>
<p><b>/tmp/expn$$</b> <b>temporary file used as input to</b> <b>nslookup</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5), <b>sendmail</b>(8), <b>nslookup</b>(8), RFC 823, and RFC 1123.</p> <h2>BUGS</h2>
<p>Not all mail daemons will implement <b>expn</b> or <b>vrfy</b>. It is not possible to verify addresses that are served by such daemons.</p>
<p>When attempting to connect to a system to verify an address, <b>expn</b> only tries one IP address. Most mail daemons will try harder.</p>
<p>It is assumed that you are running domain names and that the <b>nslookup</b>(8) program is available. If not, <b>expn</b> will not be able to verify many addresses. It will also pause for a long time unless you change the code where it says <i>$have_nslookup = 1</i> to read <i>$have_nslookup =</i> <i>0</i>.</p>
<p>Lastly, <b>expn</b> does not handle every valid address. If you have an example, please submit a bug report.</p> <h2>CREDITS</h2>
<p>In 1986 or so, Jon Broome wrote a program of the same name that did about the same thing. It has since suffered bit rot and Jon Broome has dropped off the face of the earth! (Jon, if you are out there, drop me a line)</p> <h2>AVAILABILITY</h2>
<p>The latest version of <b>expn</b> is available through anonymous ftp at <i>ftp://ftp.idiom.com/pub/muir-programs/expn</i>.</p> <h2>AUTHOR</h2>
<p><i>David Muir Sharnoff    &lt;muir@idiom.com&gt;</i></p>
