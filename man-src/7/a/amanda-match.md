---
title: "amanda-match(7)"
name: "amanda-match"
section: "7"
letter: "a"
url: "/docs/linux/man/7-amanda-match/"
description: "amanda-match – Common Amanda Match Expression"
---

<p>amanda-match – Common Amanda Match Expression</p> <h2>DESCRIPTION</h2>
<p>Several Amanda commands allow the user to specify dumps using &quot;match expressions&quot;. This manual page describes the syntax of these expressions.</p>
<p>In some places, only certain match expressions are allowed. However, several commands take a dump specification (&quot;dumpspec&quot;) consisting of a sequence of several expressions intended to match particular dumps in the catalog. Other applications take a DLE specification which indicates a set of DLEs to be operated on. These formats are described below.</p>
<p>An expression can be disabled be preceding it with the '=' character, in that case, an exact match is used.</p>
<p>Many program have an '--exact-match' argument that disable expression and exact match are used.</p> <h2>HOST &amp; DISK EXPRESSIONS</h2>
<p>The hosts and disks match by word. Each word is a glob expression, and words are separated by the character '.' for host expressions and '/' for disk expressions. You can anchor the expression on the left with a '^' or on the right with a '$'. The matcher is case insensitive for hosts but case sensitive for disks. A match succeeds if all words in the expression match contiguous words in the host or disk.</p>
<p>If the disk is a UNC (&quot;\\windows\share&quot;) then all '\' are converted to '/' before the match. Using '\' is complicated because of the extra quoting required by the shell and amanda. It's easier to use '/' because it requires less quoting (&quot;//windows/share&quot;)</p>
<p>The special characters follow. Note that the shell interprets some of these characters, so when used on the command line, they must be escaped appropriately for the shell.</p>
<p>dot (.)</p>
<p>word separator for a host</p>
<p>/</p>
<p>word separator for a disk</p>
<p>\</p>
<p>word separator for a UNC disk</p>
<p>^</p>
<p>anchor at left of word</p>
<p>$</p>
<p>anchor at right of word</p>
<p>?</p>
<p>match exactly one character except the separator</p>
<p>*</p>
<p>match zero or more characters except the separator</p>
<p>**</p>
<p>match zero or more characters including the separator</p>
<p>[...]</p>
<p>match exactly one of the characters enclosed by the brackets.</p>
<p>[!...]</p>
<p>match exactly one character that is not enclosed by the brackets.</p> <h3>Examples</h3>
<p>hosta</p>
<p>Will match hosta, foo.hosta.org, and hoSTA.dOMAIna.ORG but not hostb.</p>
<p>host</p>
<p>Will match host but not hosta.</p>
<p>host?</p>
<p>Will match hosta and hostb, but not host or hostabc.</p>
<p>ho*na</p>
<p>Will match hoina but not ho.aina.org.</p>
<p>ho**na</p>
<p>Will match hoina and ho.aina.org.</p>
<p>^hosta</p>
<p>Will match hosta but not foo.hosta.org.</p>
<p>sda*</p>
<p>Will match /dev/sda1 and /dev/sda12.</p>
<p>/opt</p>
<p>Will match the disk opt but not the host opt.</p>
<p>(note dots:) .opt.</p>
<p>Will match the host opt but not the disk opt.</p>
<p>/</p>
<p>Will match the disk / but no other disk.</p>
<p>/usr</p>
<p>Will match the disks /usr and /usr/local.</p>
<p>/usr$</p>
<p>Will match the disks /usr but not /usr/local.</p>
<p>share</p>
<p>Will match the disks \\windows1\share and \\windows2\share.</p>
<p>share*</p>
<p>Will match the disks \\windows\share1 and \\windows\share2.</p>
<p>//windows/share</p>
<p>Will match the disk \\windows\share.</p> <h2>DATESTAMP EXPRESSIONS</h2>
<p>A datestamp expression is either a prefix of the datestamp, or a range expression (separated by '-') matching several prefixes. A leading ^ is removed, while arailing $ will force an exact match.</p> <h3>Examples</h3>
<p>20001212-14</p>
<p>match all dates beginning with 20001212, 20001213 or 20001214</p>
<p>20001212-4</p>
<p>same as previous</p>
<p>20001212-24</p>
<p>match all dates between 20001212 and 20001224</p>
<p>2000121</p>
<p>match all dates that start with 2000121 (20001210-20001219)</p>
<p>2</p>
<p>match all dates that start with 2 (20000101-29991231)</p>
<p>2000-10</p>
<p>match all dates between 20000101-20101231</p>
<p>200010$</p>
<p>match only 200010</p> <h2>LEVEL EXPRESSIONS</h2>
<p>Level expressions are either prefix matches e.g., &quot;1&quot;, which matches &quot;1&quot;, &quot;10&quot;, and &quot;123&quot;, absolute matches e.g., &quot;3$&quot; which only matches &quot;3&quot;, or a range e.g., &quot;3-5&quot; which only matches levels 3, 4, and 5.</p> <h2>DUMP SPECIFICATIONS</h2>
<p>A dump specification is used to select one or more dumps from the catalog. It consists of a sequence of match expressions in the order host, disk, datestamp, and level. Note that some commands do not take a level argument, out of historical accident. Note, too, that the datestamp expression matches the time that the dump was made on the Amanda client, rather than the date it was moved to tape.</p> <h3>Examples</h3>
<p>amtool MyConfig ^vpdesktop$</p>
<p>all dumps of host &quot;vpdesktop&quot;</p>
<p>amtool MyConfig '*' /var/stage</p>
<p>All dumps of /var/stage on any host</p>
<p>amtool MyConfig www1 /var/www '*' www2 /var/www '*'</p>
<p>All dumps of /var/www on www1 and www2 (assuming amtool does not require a level argument)</p> <h2>DLE SPECIFICATIONS</h2>
<p>A DLE specification is used to select one or more DLEs. It consists of a sequence of match expressions. The first must be a host, and subsequent expressions will be experimentally matched against both hosts and disks in the <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5), preferring hosts. This dynamic matching process can lead to odd behavior in extreme cases (e.g., where a disk and a host have the same name), but for most uses does exactly what is expected.</p> <h3>Examples</h3>
<p>amtool MyConfig vpdesktop /home/anderson</p>
<p>/home/anderson on host vpdesktop</p>
<p>amtool MyConfig '*' ^/etc '*' ^/var</p>
<p>All DLEs matching ^/var or ^/etc on any host</p>
<p>amtool MyConfig web1 www web2 www</p>
<p>If no host matches &quot;www&quot;, all DLEs matching www on hosts web1 and web2. If a host matches &quot;www&quot;, then all DLEs on hosts www, web1, and web2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8), <b><a href="/docs/linux/man/8-amvault/">amvault</a></b>(8), <b><a href="/docs/linux/man/8-amflush/">amflush</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
