---
title: "catman(8)"
name: "catman"
section: "8"
letter: "c"
url: "/docs/linux/man/8-catman/"
description: "catman – create or update the pre-formatted manual pages"
---

<p>catman – create or update the pre-formatted manual pages</p> <h2>SYNOPSIS</h2>
<pre><code>catman [-d?V] [-M path] [-C
    file] [section] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>catman</b> is used to create an up to date set of pre-formatted manual pages known as cat pages. Cat pages are generally much faster to display than the original manual pages, but require extra storage space. The decision to support cat pages is that of the local administrator, who must provide suitable directories to contain them.</p>
<p>The options available to <b>catman</b> are the manual page hierarchies and sections to pre-format. The default hierarchies are those specified as system hierarchies in the man-db configuration file, and the default sections are either the colon-delimited contents of the environment variable $<b>MANSECT</b> or the standard set compiled into <b>man</b> if $<b>MANSECT</b> is undefined. Supplying <b>catman</b> with a set of whitespace-delimited section names will override both of the above.</p>
<p><b>catman</b> makes use of the <b>index</b> database cache associated with each hierarchy to determine which files need to be formatted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-M </b><i>path</i><b>, <b>--manpath=</b></b><i><b>path</b></i></dt> 
<dd>Specify an alternate colon-delimited manual page hierarchy search path. By default, this is all paths indicated as system hierarchies in the man-db configuration file.</dd> 
<dt><b>-C </b><i>file</i><b>, <b>--config-file=</b></b><i><b>file</b></i></dt> 
<dd>Use this user configuration file rather than the default of <i>~/.manpath</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MANSECT</b></dt> 
<dd>If $<b>MANSECT</b> is set, its value is a colon-delimited list of sections and it is used to determine which manual sections to search and in what order. The default is &quot;1 n l 8 3 0 2 3type 3posix 3pm 3perl 3am 5 4 9 6 7&quot;, unless overridden by the <b>SECTION</b> directive in <i>/etc/manpath.config</i>.</dd> 
<dt><b>MANPATH</b></dt> 
<dd>If $<b>MANPATH</b> is set, its value is interpreted as the colon-delimited manual page hierarchy search path to use. <p>See the <b>SEARCH PATH</b> section of <b><a href="/docs/linux/man/5-manpath/">manpath</a></b>(5) for the default behaviour and details of how this environment variable is handled.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/manpath.config</i></dt> 
<dd>man-db configuration file.</dd> 
<dt><i>/usr/man/index.(bt|db|dir|pag)</i></dt> 
<dd>A traditional global <i>index</i> database cache.</dd> 
<dt><i>/var/catman/index.(bt|db|dir|pag)</i></dt> 
<dd>An alternate or FSSTND compliant global <i>index</i> database cache.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/5-manpath/">manpath</a></b>(5), <b><a href="/docs/linux/man/8-mandb/">mandb</a></b>(8)</p> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
