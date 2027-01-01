---
title: "pftobyfrom(1)"
name: "pftobyfrom"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pftobyfrom/"
description: "pftobyfrom – List \"to\" addresses by \"from\" whom in Postfix log file"
---

<p>pftobyfrom – List &quot;to&quot; addresses by &quot;from&quot; whom in Postfix log file</p>
<p>Copyright (C) 2007-2025 by James S. Seymour, Release 1.3</p> <h2>SYNOPSIS pftobyfrom -[bhrRv] &lt;sender&gt; [mailfile]</h2>
<pre>    If no file(s) specified, reads from stdin.  Output is to stdout.
</pre> <h2>DESCRIPTION</h2>
<pre>    pftobyfrom parses Postfix log files to generate a list of &quot;to&quot; addresses,
    based on a specified &quot;from&quot; address or address fragment.
</pre> <h2>OPTIONS</h2>
<pre>    -b Include bounces
    -h Emit help message and exit
    -r Include rejects
    -R Hard rejects only
    -v Emit version and exit
</pre> <h2>RETURN VALUE</h2>
<pre>    pftobyfrom doesn't return anything of interest to the shell.
</pre> <h2>ERRORS</h2>
<pre>    Error messages are emitted to stderr.
</pre> <h2>EXAMPLES</h2>
<pre>    pftobyfrom example.com /var/log/maillog
    Generates a list of all the recipients of email from any senders
    in &quot;example.com&quot;
    As a convenience, pftobyfrom tries to intelligently determine how to
    handle regexp meta-characters.  If it's passed a search expression
    that does NOT contain meta-character escapes (&quot;\&quot;), it will assume
    that &quot;.&quot; and &quot;+&quot; are literals, and will escape them for you.  In the
    example above, the &quot;.&quot; in the FQDN part of the search term would've
    been automatically escaped for the user.  Likewise:
        pftobyfrom username+foo@example.com /var/log/maillog
    would have the &quot;+&quot; and &quot;.&quot; escaped.  If you wanted to find all
    plussed senders for &quot;username,&quot; you'd have to do:
        pftobyfrom 'username\+.+@example\.com' /var/log/maillog
</pre> <h2>SEE ALSO</h2>
<pre>    pflogsumm, pffrombyto
</pre> <h2>NOTES</h2>
<pre>    All search terms and searched fields are lower-cased.
    The pftobyfrom Home Page is at:
        http://jimsun.LinxNet.com/postfix_contrib.html
</pre> <h2>REQUIREMENTS</h2>
<pre>    Perl
</pre> <h2>LICENSE</h2>
<pre>    This program is free software; you can redistribute it and/or
    modify it under the terms of the GNU General Public License
    as published by the Free Software Foundation; either version 2
    of the License, or (at your option) any later version.
    
    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    
    You may have received a copy of the GNU General Public License
    along with this program; if not, write to the Free Software
    Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA  02111-1307,
    USA.
    
    An on-line copy of the GNU General Public License can be found
    http://www.fsf.org/copyleft/gpl.html.
</pre>
