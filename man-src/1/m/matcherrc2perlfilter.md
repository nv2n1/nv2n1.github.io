---
title: "matcherrc2perlfilter(1)"
name: "matcherrc2perlfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matcherrc2perlfilter/"
description: "matcherrc2perlfilter – convert matcherrc rules to Perl"
---

<p>matcherrc2perlfilter – convert matcherrc rules to Perl</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>matcherrc2perlfilter</b>.</p>
<p>This manual page was written for the Debian™ distribution because the original program does not have a manual page.</p>
<p>This script converts matcherrc filtering rules (default rules format) into perl_filter rules for usage with the <b>claws-mail-perl-filter</b> plugin of the <i>Claws Mail</i> mailer.</p> <h2>USAGE</h2>
<p>matcherrc2perlfilter</p>
<p>No arguments required. Conversion is done for current user only.</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.claws-mail/matcherrc</i></dt> 
<dd>Input file where standard filtering rules lie.</dd> 
<dt><i>~/.claws-mail/perl_filter</i></dt> 
<dd>Output file written by this script. Converted rules are appended if the file already exists, so be careful when running the script more than once.</dd>
</dl> <h2>CAVEATS</h2>
<p>This conversion script doesn't produce nice Perl code and is just intended to get you started. If you choose to use the Perl plugin, consider rewriting your rules.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-claws-mail/">claws-mail</a></b>(1), <b>claws-mail-perl-filter</b>(7).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Holger Berndt &lt;berndth@gmx.de&gt;</dt> 
<dd>Wrote the <b>matcherrc2perlfilter</b> script.</dd> 
<dt>Ricardo Mones &lt;mones@debian.org&gt;</dt> 
<dd>Wrote this manpage for the Debian system.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2020 Ricardo Mones</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
