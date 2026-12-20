---
title: "apropos(1)"
name: "apropos"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apropos/"
description: "apropos – search the manual page names and descriptions"
---

<p>apropos – search the manual page names and descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>apropos [-dalv?V] [-e|-w|-r]
    [-s list] [-m system[,...]] [-M
    path] [-L locale] [-C file]
    keyword ...</code></pre><h2>DESCRIPTION</h2>
<p>Each manual page has a short description available within it. <b>apropos</b> searches the descriptions for instances of <i>keyword</i>.</p>
<p><i>keyword</i> is usually a regular expression, as if (<b>-r</b>) was used, or may contain wildcards (<b>-w</b>), or match the exact keyword (<b>-e</b>). Using these options, it may be necessary to quote the <i>keyword</i> or escape (\) the special characters to stop the shell from interpreting them.</p>
<p>The standard matching rules allow matches to be made against the page name and word boundaries in the description.</p>
<p>The database searched by <b>apropos</b> is updated by the <b>mandb</b> program. Depending on your installation, this may be run by a periodic cron job, or may need to be run manually after new manual pages have been installed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose warning messages.</dd> 
<dt><b>-r</b>, <b>--regex</b></dt> 
<dd>Interpret each keyword as a regular expression. This is the default behaviour. Each keyword will be matched against the page names and the descriptions independently. It can match any part of either. The match is not limited to word boundaries.</dd> 
<dt><b>-w</b>, <b>--wildcard</b></dt> 
<dd>Interpret each keyword as a pattern containing shell style wildcards. Each keyword will be matched against the page names and the descriptions independently. If <b>--exact</b> is also used, a match will only be found if an expanded keyword matches an entire description or page name. Otherwise the keyword is also allowed to match on word boundaries in the description.</dd> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>Each keyword will be exactly matched against the page names and the descriptions.</dd> 
<dt><b>-a</b>, <b>--and</b></dt> 
<dd>Only display items that match all the supplied keywords. The default is to display items that match any keyword.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Do not trim output to the terminal width. Normally, output will be truncated to the terminal width to avoid ugly results from poorly-written <b>NAME</b> sections.</dd> 
<dt><b>-s</b> <i>list</i>, <b>--sections=</b><i>list</i>, <b>--section=</b><i>list</i></dt> 
<dd>Search only the given manual sections. <i>list</i> is a colon- or comma-separated list of sections. If an entry in <i>list</i> is a simple section, for example &quot;3&quot;, then the displayed list of descriptions will include pages in sections &quot;3&quot;, &quot;3perl&quot;, &quot;3x&quot;, and so on; while if an entry in <i>list</i> has an extension, for example &quot;3perl&quot;, then the list will only include pages in that exact part of the manual section.</dd> 
<dt><b>-m</b> <i>system</i>[,...], <b>--systems=</b><i>system</i>[,...]</dt> 
<dd>If this system has access to other operating systems' manual page descriptions, they can be searched using this option. To search NewOS's manual page descriptions, use the option <b>-m</b> <b>NewOS</b>. <p>The <i>system</i> specified can be a combination of comma-delimited operating system names. To include a search of the native operating system's <b>whatis</b> descriptions, include the system name <b>man</b> in the argument string. This option will override the $<b>SYSTEM</b> environment variable.</p> </dd> 
<dt><b>-M </b><i>path</i><b>, <b>--manpath=</b></b><i><b>path</b></i></dt> 
<dd>Specify an alternate set of colon-delimited manual page hierarchies to search. By default, <b>apropos</b> uses the $<b>MANPATH</b> environment variable, unless it is empty or unset, in which case it will determine an appropriate manpath based on your $<b>PATH</b> environment variable. This option overrides the contents of $<b>MANPATH</b>.</dd> 
<dt><b>-L </b><i>locale</i><b>, <b>--locale=</b></b><i><b>locale</b></i></dt> 
<dd><b>apropos</b> will normally determine your current locale by a call to the C function <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) which interrogates various environment variables, possibly including $<b>LC_MESSAGES</b> and $<b>LANG</b>. To temporarily override the determined value, use this option to supply a <i>locale</i> string directly to <b>apropos</b>. Note that it will not take effect until the search for pages actually begins. Output such as the help message will always be displayed in the initially determined locale.</dd> 
<dt><b>-C </b><i>file</i><b>, <b>--config-file=</b></b><i><b>file</b></i></dt> 
<dd>Use this user configuration file rather than the default of <i>~/.manpath</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Usage, syntax or configuration file error.</dd> 
<dt><b>2</b></dt> 
<dd>Operational error.</dd> 
<dt><b>16</b></dt> 
<dd>Nothing was found that matched the criteria specified.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SYSTEM</b></dt> 
<dd>If $<b>SYSTEM</b> is set, it will have the same effect as if it had been specified as the argument to the <b>-m</b> option.</dd> 
<dt><b>MANPATH</b></dt> 
<dd>If $<b>MANPATH</b> is set, its value is interpreted as the colon-delimited manual page hierarchy search path to use. <p>See the <b>SEARCH PATH</b> section of <b><a href="/docs/linux/man/5-manpath/">manpath</a></b>(5) for the default behaviour and details of how this environment variable is handled.</p> </dd> 
<dt><b>MANWIDTH</b></dt> 
<dd>If $<b>MANWIDTH</b> is set, its value is used as the terminal width (see the <b>--long</b> option). If it is not set, the terminal width will be calculated using the value of $<b>COLUMNS</b>, and <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) if available, or falling back to 80 characters if all else fails.</dd> 
<dt><b>POSIXLY_CORRECT</b></dt> 
<dd>If $<b>POSIXLY_CORRECT</b> is set, even to a null value, the default <b>apropos</b> search will be as an extended regex (<b>-r</b>). Nowadays, this is the default behaviour anyway.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/man/index.(bt|db|dir|pag)</i></dt> 
<dd>A traditional global <i>index</i> database cache.</dd> 
<dt><i>/var/cache/man/index.(bt|db|dir|pag)</i></dt> 
<dd>An FHS compliant global <i>index</i> database cache.</dd> 
<dt><i>/usr/share/man/.../whatis</i></dt> 
<dd>A traditional <b>whatis</b> text database.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-whatis/">whatis</a></b>(1), <b><a href="/docs/linux/man/8-mandb/">mandb</a></b>(8)</p> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
