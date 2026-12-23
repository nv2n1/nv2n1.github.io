---

title: "ispell-wrapper(1)"
name: "ispell-wrapper"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ispell-wrapper/"
description: "ispell-wrapper – smart wrapper for ispell"
---

<p>ispell-wrapper – smart wrapper for ispell</p> <h2>SYNOPSIS</h2>
<pre><code> ispell-wrapper [--emacs=name] [--language=regexp] [--dry-run] [ispell options] file
   Options (all long only options):
    --emacs=name           Set the language to use by emacs dict name
    --language=regexp      Set the language to use by name
    --dry-run              Only show what would have done</code></pre><h2>DESCRIPTION</h2>
<p><b>ispell-wrapper</b> is a wrapper script for ispell intended to be used in a Debian system in conjunction with the infrastructure introduced by the dictionaries-common package. Option --dry-run will show the string to be run without doing anything else.</p>
<p>It automatically sets the <b>-d</b>, <b>-w</b>, and <b>-T</b> options to ispell as a function of the chosen language. Of course, this only works for dictionary packages that comply with the above mentioned Policy.</p>
<p>Here is how the language is defined (in order of priority):</p>
<dl> 
<dt>1)</dt> 
<dd>By matching the emacs dict name given in --emacs option to the name of one of the emacs dicts names provided by installed languages in the system. This match must be exact (although is case insensitive). Note that this will override any value given in the --language option.</dd> 
<dt>2)</dt> 
<dd>By matching the regexp given in option --language to the list of installed languages in the system.</dd> 
<dt>3)</dt> 
<dd>By matching the regexp stored in the environment variable ISPELLDEFAULT to the list of installed languages in the system.</dd> 
<dt>4)</dt> 
<dd>By using the value stored in the user-specific file ~/.ispell-default (use <b><a href="/docs/linux/man/1-select-default-iwrap/">select-default-iwrap</a></b>(1) to set it).</dd> 
<dt>5)</dt> 
<dd>By using the value stored in the site-wide file /etc/dictionaries-common/ispell-default (use <b><a href="/docs/linux/man/8-select-default-ispell/">select-default-ispell</a></b>(8) as superuser to set it).</dd>
</dl>
<p>Note: regexp matches are case-insensitive and the ISO-8859-1 special characters are transformed into their ASCII equivalents. German ess-zet is equivalent to the character &quot;s&quot; and the ae ligature to the character &quot;e&quot;.</p> <h2>EXAMPLE</h2>
<p>Let us say that the following dictionaries are installed in the system (as appearing in the Debconf question at installation time):</p>

<pre>    castellano (Spanish TeX mode)
    castellano8 (Spanish 8 bit)
    português (European Portuguese)
    português brasileiro (Brazilian Portuguese)
</pre>
<p>Choosing the regexp (either in the --language option or in the environment variable ISPELLDEFAULT) to be &quot;span&quot; will yield an error, since two languages will match (&quot;castellano&quot; and &quot;castellano8&quot;). However, if the regexp is &quot;span.*8&quot;, the language &quot;castellano8 (Spanish 8 bit)&quot; will be chosen.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ISPELLDEFAULT</dt> 
<dd>Regexp that matches the name of the default language to use, if no --language option is given.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.ispell-default</dt> 
<dd>Contains the name of the language to use, if no --language option is given or if the ISPELLDEFAULT environment variable is not set. This is an user-specific choice.</dd> 
<dt>/etc/dictionaries-common/ispell-default</dt> 
<dd>Name of the language to use when everything above is not set. This is a system-wide setting.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-select-default-ispell/">select-default-ispell</a></b>(8), <b><a href="/docs/linux/man/1-select-default-iwrap/">select-default-iwrap</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere</p>
