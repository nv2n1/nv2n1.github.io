---
title: "deb-changelog(5)"
name: "deb-changelog"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-changelog/"
description: "deb-changelog – dpkg source packages' changelog file format"
---

<p>deb-changelog – dpkg source packages' changelog file format</p> <h2>SYNOPSIS</h2>
<pre><code>debian/changelog</code></pre><h2>DESCRIPTION</h2>
<p>Changes in the packaged version of a project are explained in the changelog file <i>debian/changelog</i>. This includes modifications made in the source package compared to the upstream one as well as other changes and updates to the package.</p>
<p>The format of the <i>debian/changelog</i> allows the package building tools to discover which version of the package is being built and find out other release-specific information.</p>
<p>That format is a series of entries like this:</p>
<p> <br/> <i>package</i> (<i>version</i>) <i>distributions</i>; <i>metadata</i> <br/> [optional blank line(s), stripped] <br/> * <i>change-details</i> <br/> <i>more-change-details</i> <br/> [blank line(s), included in <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1) output] <br/> * <i>even-more-change-details</i> <br/> [optional blank line(s), stripped] <br/> -- <i>maintainer-name</i> &lt;<i>email-address</i>&gt; <i>date</i></p>
<p><i>package</i> and <i>version</i> are the source package name and version number. <i>version</i> is delimited by parenthesis U+00028 ‘<b>(</b>’ and U+0029 ‘<b>)</b>’.</p>
<p><i>distributions</i> lists one or more space-separated distributions where this version should be installed when it is uploaded; it is copied to the <b>Distribution</b> field in the <i>.changes</i> file. <i>distributions</i> must be terminated by a semicolon (U+003B ‘<b>;</b>’).</p>
<p><i>metadata</i> lists zero or more comma-separated <i>keyword</i>=<i>value</i> items. Each keyword can contain only minus and case insensitive alphanumeric characters, as they need to be mapped to <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) field names. The only <i>keyword</i>s currently supported by <b>dpkg</b> are:</p>
<dl> 
<dt><b>urgency</b></dt> 
<dd>Its value is used for the <b>Urgency</b> field in the <i>.changes</i> file for the upload.</dd> 
<dt><b>binary-only</b></dt> 
<dd>With a <b>yes</b> value, it is used to denote that this changelog entry is for a binary-only non-maintainer upload (an automatic binary rebuild with the only change being the changelog entry).</dd>
</dl>
<p>The change details may in fact be any series of lines starting with at least two spaces (U+0020 <b>SPACE</b>), but conventionally each change starts with an asterisk and a separating space and continuation lines are indented so as to bring them in line with the start of the text above. Blank lines may be used here to separate groups of changes, if desired.</p>
<p>If this upload resolves bugs recorded in the distribution bug tracking system, they may be automatically closed on the inclusion of this package into the distribution archive by including the string:</p>

<p><b>Closes: #</b><i>nnnnn</i></p>
<p>in the change details, where <b>#</b><i>nnnnn</i> is the bug number. The exact Perl regular expression is:</p>

<p><b>/closes:\s*(?:bug)?\#?\s?\d+(?:,\s*(?:bug)?\#?\s?\d+)*/i</b></p>
<p>That is, the string should consist of the word <b>closes:</b> followed by a comma-separated list of bug numbers. Bug numbers may be preceded by the word <b>bug</b> and/or a <b>#</b> sign, as in &quot;Closes: 42, bug#43, #44, bug 45&quot;. The words <b>closes:</b> and <b>bug</b> are not case sensitive. The list of bug numbers may span multiple lines.</p>
<p>This information is conveyed via the <b>Closes</b> field in the <i>.changes</i> file. Where, depending on the archive maintenance software, all the bug numbers listed might get automatically closed.</p>
<p>The maintainer name and email address used in the changelog should be the details of the person who prepared this release of the package. They are <b>not</b> necessarily those of the uploader or usual package maintainer. The information here will be copied to the <b>Changed-By</b> field in the <i>.changes</i> file, and then later might be used to send an acknowledgment when the upload has been installed in the distribution archive.</p>
<p>The <i>date</i> has the following format (compatible and with the same semantics of RFC2822 and RFC5322, or what «date -R» generates):</p>

<p><i>day-of-week</i><b>,</b> <i>dd</i> <i>month</i> <i>yyyy</i> <i>hh</i><b>:</b><i>mm</i><b>:</b><i>ss</i> <b>+</b><i>zzzz</i></p>
<p>where:</p>
<dl> 
<dt><i>day-of-week</i></dt> 
<dd>Is one of: <b>Mon</b>, <b>Tue</b>, <b>Wed</b>, <b>Thu</b>, <b>Fri</b>, <b>Sat</b>, <b>Sun</b>.</dd> 
<dt><i>dd</i></dt> 
<dd>Is a one- or two-digit day of the month (<b>01</b>-<b>31</b>), where the leading zero is optional, but conventionally does not get omitted.</dd> 
<dt><i>month</i></dt> 
<dd>Is one of: <b>Jan</b>, <b>Feb</b>, <b>Mar</b>, <b>Apr</b>, <b>May</b>, <b>Jun</b>, <b>Jul</b>, <b>Aug</b>, <b>Sep</b>, <b>Oct</b>, <b>Nov</b>, <b>Dec</b>.</dd> 
<dt><i>yyyy</i></dt> 
<dd>Is the four-digit year (e.g. 2010).</dd> 
<dt><i>hh</i></dt> 
<dd>Is the two-digit hour (<b>00</b>-<b>23</b>).</dd> 
<dt><i>mm</i></dt> 
<dd>Is the two-digit minutes (<b>00</b>-<b>59</b>).</dd> 
<dt><i>ss</i></dt> 
<dd>Is the two-digit seconds (<b>00</b>-<b>60</b>).</dd> 
<dt>[<b>+-</b>]<i>zzzz</i></dt> 
<dd>Is the time zone offset from Coordinated Universal Time (UTC). ‘<b>+</b>’ indicates that the time is ahead of (i.e., east of) UTC and ‘<b>-</b>’ indicates that the time is behind (i.e., west of) UTC. The first two digits indicate the hour difference from UTC and the last two digits indicate the number of additional minutes difference from UTC. The last two digits must be in the range <b>00</b>-<b>59</b>.</dd>
</dl>
<p>The first “title” line with the package name must start at the left hand margin. The “trailer” line with the maintainer and date details must be preceded by exactly one space (U+0020 <b>SPACE</b>). The maintainer details and the date must be separated by exactly two spaces (U+0020 <b>SPACE</b>). Each part of the <i>date</i> can be separated by one or more spaces (U+0020 <b>SPACE</b>), except after the comma where it can be separated by zero or more spaces (U+0020 <b>SPACE</b>).</p>
<p>Any line that consists entirely (i.e., no leading whitespace) of <b>#</b> or <b>/* */</b> style comments or RCS keywords should be ignored.</p>
<p>Vim modelines or Emacs local variables, and ancient changelog entries with other formats at the end of the file should be accepted and preserved on output, but their contents might be otherwise ignored and parsing stopped at that point.</p>
<p>The entire changelog must be encoded in UTF-8.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/changelog</i></dt> 

</dl> <h2>EXAMPLES</h2>
<pre> dpkg (1.17.18) unstable; urgency=low
  [ Guillem Jover ]
  * Handle empty minimum versions when initializing dependency versions,
    as the code is mapping the minimum version 0 to '' to avoid outputting
    useless versions. Regression introduced in dpkg 1.17.17. Closes: #764929
  [ Updated programs translations ]
  * Catalan (Guillem Jover).
  [ Updated dselect translations ]
  * Catalan (Guillem Jover).
  * German (Sven Joachim).
  -- Guillem Jover &lt;guillem@debian.org&gt;  Sun, 12 Oct 2014 15:47:44 +0200
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5), <b><a href="/docs/linux/man/5-deb-changes/">deb-changes</a></b>(5), <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7), <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1).</p>
