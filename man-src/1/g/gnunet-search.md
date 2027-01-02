---
title: "gnunet-search(1)"
name: "gnunet-search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-search/"
description: "gnunet-search – a command line interface to search for content on GNUnet"
---

<p><code>gnunet-search</code> – a command line interface to search for content on GNUnet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-search</code></td> <td>[<code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var>] [<code>-b</code> | <code>--bookmark-only</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-F</code> <var>FORMAT</var> | <code>--dir-printf=</code><var>FORMAT</var>] [<code>-f</code> <var>FORMAT</var> | <code>--printf=</code><var>FORMAT</var>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> <var>FORMAT</var> | <code>--iter-printf=</code><var>FORMAT</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-o</code> <var>FILENAME</var> | <code>--output=</code><var>FILENAME</var>] [<code>-n</code> | <code>--no-network</code>] [<code>-N</code> <var>VALUE</var> | <code>--results=</code><var>VALUE</var>] [<code>-s</code> | <code>--silent</code>] [<code>-t</code> <var>DELAY</var> | <code>--timeout=</code><var>DELAY</var>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>] ⟨KEYWORD⟩ ⟨+KEYWORD⟩ | ⟨<var>URI</var>⟩ ⟨<var>+URI</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Search for content on GNUnet. The keywords are case-sensitive. <code>gnunet-search</code> can be used both for a search in the global namespace as well as for searching a private subspace. The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var></dt> 
<dd>This option can be used to specify additional anonymity constraints. The default is 1. If set to 0, GNUnet will publish the file non-anonymously and in fact sign the advertisement for the file using your peer's private key. This will allow other users to download the file as fast as possible, including using non-anonymous methods (discovery via DHT and CADET transfer). If you set it to 1 (default), you use the standard anonymous routing algorithm (which does not explicitly leak your identity). However, a powerful adversary may still be able to perform traffic analysis (statistics) to over time discovery your identity. You can gain better privacy by specifying a higher level of anonymity (using values above 1). This tells FS that it must hide your own requests in equivalent-looking cover traffic. This should confound an adversaries traffic analysis, increasing the time and effort it would take to discover your identity. However, it also can significantly reduce performance, as your requests will be delayed until sufficient cover traffic is available. The specific numeric value (for anonymity levels above 1) is simple: Given an anonymity level L (above 1), each request FS makes on your behalf must be hidden in L-1 equivalent requests of cover traffic (traffic your peer routes for others) in the same time-period. The time-period is twice the average delay by which GNUnet artificially delays traffic. Note that regardless of the anonymity level you choose, peers that cache content in the network always use anonymity level 1.</dd> 
<dt><code>-b</code> | <code>--bookmark-only</code></dt> 
<dd>Do not search, print only the URI that points to the search with the given keywords.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var> (default: ~/.config/gnunet.conf).</dd> 
<dt><code>-F</code> <var>FORMAT</var> | <code>--dir-printf=</code><var>FORMAT</var></dt> 
<dd>Write the search results for directories according to <var>FORMAT</var>. The directives supported here are identical to those supported in the <code>--printf</code> argument (please refer to it for more information). If missing, <code>--dir-printf</code> defaults to <code>--printf</code>. If <code>--printf</code> is missing too <code>--dir-printf</code> defaults to ‘<code>#%n:\ngnunet-download -o &quot;%f&quot; -R %u\n\n</code>’.</dd> 
<dt><code>-f</code> <var>FORMAT</var> | <code>--printf=</code><var>FORMAT</var></dt> 
<dd>Write the search results according to <var>FORMAT</var>, in which ‘<code>\</code>’ and ‘<code>%</code>’ directives are interpreted as follows: <dl> 
<dt><code>\\</code></dt> 
<dd>a literal backslash (‘<code>\</code>’)</dd> 
<dt><code>\a</code></dt> 
<dd>an alarm bell</dd> 
<dt><code>\b</code></dt> 
<dd>a backspace</dd> 
<dt><code>\e</code></dt> 
<dd>an escape</dd> 
<dt><code>\f</code></dt> 
<dd>a form feed</dd> 
<dt><code>\n</code></dt> 
<dd>a newline</dd> 
<dt><code>\r</code></dt> 
<dd>a carriage return</dd> 
<dt><code>\t</code></dt> 
<dd>a horizontal tab</dd> 
<dt><code>\v</code></dt> 
<dd>a vertical tab</dd> 
<dt><code>\0</code></dt> 
<dd>an ASCII NUL.</dd> 
<dt><code>\N...</code></dt> 
<dd>the character whose ASCII code is N..., expressed in octal digits</dd> 
<dt><code>\xX...</code></dt> 
<dd>the character whose ASCII code is X..., expressed in hexadecimal digits</dd> </dl> <p><b>Note:</b> The ‘<code>\</code>’ character followed by any other character not listed above is treated as an ordinary character, so both characters are printed.</p> <dl> 
<dt><code>%%</code></dt> 
<dd>a percent sign</dd> 
<dt><code>%a</code></dt> 
<dd>the complete list of all the printable metadata properties available, displayed according to the <code>--iter-printf</code> argument; this specifier optionally supports metatype filtering via hash sign (e.g. ‘<code>%2#a</code>’ prints all embedded file names, if present - see libextractor's metatypes for the complete list of numerical identifiers)</dd> 
<dt><code>%f</code></dt> 
<dd>the file's name</dd> 
<dt><code>%j</code></dt> 
<dd>the first printable metadata property available, displayed according to the <code>--iter-printf</code> argument; this specifier optionally supports metatype filtering via hash sign (e.g. ‘<code>%5#j</code>’ prints a book title, if present); see libextractor's metatypes for the complete list of numerical identifiers)</dd> 
<dt><code>%l</code></dt> 
<dd>the file name's length</dd> 
<dt><code>%m</code></dt> 
<dd>the file's mime type</dd> 
<dt><code>%n</code></dt> 
<dd>the search result number</dd> 
<dt><code>%s</code></dt> 
<dd>the file's size in bytes</dd> 
<dt><code>%u</code></dt> 
<dd>the file's URI</dd> </dl> <p><b>Note:</b> The ‘<code>%</code>’ character followed by any other character not listed above is treated as an ordinary character, so both characters are printed.</p> <p>If missing, <code>--printf</code> defaults to ‘<code>#%n:\ngnunet-download -o &quot;%f&quot; %u\n\n</code>’.</p> </dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-i</code> <var>FORMAT</var> | <code>--iter-printf=</code><var>FORMAT</var></dt> 
<dd>When the ‘<code>%a</code>’ or ‘<code>%j</code>’ format specifiers appear in <code>--printf</code> or <code>--dir-printf</code>, list each metadata property according to <var>FORMAT</var>, in which the ‘<code>\</code>’ directives are interpreted as in <code>--printf</code> and <code>--dir-printf</code>, while the ‘<code>%</code>’ directives are interpreted as follows: <dl> 
<dt><code>%%</code></dt> 
<dd>a percent sign</dd> 
<dt><code>%p</code></dt> 
<dd>the property's content</dd> 
<dt><code>%l</code></dt> 
<dd>the property content's length in bytes</dd> 
<dt><code>%i</code></dt> 
<dd>the property type's unique identifier</dd> 
<dt><code>%n</code></dt> 
<dd>the property number</dd> 
<dt><code>%t</code></dt> 
<dd>the property type (available only if compiled with libextractor)</dd> 
<dt><code>%w</code></dt> 
<dd>the name of the plugin that provided the information</dd> </dl> <p><b>Note:</b> The ‘<code>%</code>’ character followed by any other character not listed above is treated as an ordinary character, so both characters are printed.</p> <p>If missing, <code>--iter-printf</code> defaults to ‘<code> %t: %p\n</code>’ or ‘<code> MetaType #%i: %p\n</code>’, depending on whether the program was compiled with libextractor or not.</p> </dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for <var>LOGLEVEL</var> are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Write logs to <var>FILENAME</var>.</dd> 
<dt><code>-o</code> <var>FILENAME</var> | <code>--output=</code><var>FILENAME</var></dt> 
<dd>Writes a GNUnet directory containing all of the search results to <var>FILENAME</var> (e.g. ‘<code>gnunet-search --output=commons.gnd commons</code>’).</dd> 
<dt><code>-n</code> | <code>--no-network</code></dt> 
<dd>Only search locally, do not forward requests to other peers.</dd> 
<dt><code>-N</code> <var>VALUE</var> | <code>--results=</code><var>VALUE</var></dt> 
<dd>Automatically terminate the search after receiving <var>VALUE</var> results.</dd> 
<dt><code>-s</code> | <code>--silent</code></dt> 
<dd>Enable silent mode and do not print any result (the <code>--output</code> argument is required).</dd> 
<dt><code>-t</code> <var>DELAY</var> | <code>--timeout=</code><var>DELAY</var></dt> 
<dd>Automatically timeout search after <var>DELAY</var>. The value given must be a number followed by a space and a time unit, for example &quot;500 ms&quot;. Note that the quotes are required on the shell. Without a unit it defaults to microseconds (1000000 = 1 second). If 0 or omitted the search runs until gnunet-search is aborted with CTRL-C.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>print the version number</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>append ‘<code>%a\n</code>’ to the default <code>--printf</code> and <code>--dir-printf</code> arguments – ignored when these are provided by the user</dd>
</dl>
<p>It is possible to run <code>gnunet-search</code> with an URI instead of a keyword. The URI can have the format for a namespace search or for a keyword search. For a namespace search, the format is</p>

<p><code>gnunet://fs/sks/NAMESPACE/IDENTIFIER</code></p>
<p>For a keyword search, use</p>

<p><code>gnunet://fs/ksk/KEYWORD[+KEYWORD]*</code></p>
<p>If the format does not correspond to a GNUnet URI, GNUnet will automatically assume that keywords are supplied directly.</p>
<p>If multiple keywords are passed, <code>gnunet-search</code> will look for content matching any of the keywords. The ‘<code>+</code>’ prefix makes a keyword mandatory.</p> <h2>FILES</h2>
<p>~/.config/gnunet.conf GNUnet configuration file; specifies the default value for the timeout</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>

<p><code>$ gnunet-search 'Das Kapital'</code></p>
<p>searches for content matching the keyword “Das Kapital”</p>
<p>Example 2:</p>

<p><code>$ gnunet-search Das Kapital</code></p>
<p>searches for content matching either keyword “Das” or keyword “Kapital”</p>
<p>Example 3:</p>

<p><code>$ gnunet-search +Das +Kapital</code></p>
<p>searches for content matching both mandatory keywords “Das” and “Kapital”</p>
<p>Search results are printed by <code>gnunet-search</code> like this:</p>
<p> <br/> gnunet-download -o &quot;COPYING&quot; gnunet://fs/chk/HASH1.HASH2.SIZE</p>
<p> <br/> Description: The GNU General Public License <br/> Mime-type: text/plain <br/> ...</p>
<p>The first line contains the command to run to download the file. The suggested filename in the example is ‘<code>COPYING</code>’. The GNUnet URI consists of the key and query hash of the file and finally the size of the file. If the <code>--verbose</code> option was provided, after the command to download the file, GNUnet will print metadata about the file as advertised in the search result. The metadata here is the description (“The GNU General Public License”) and the mime-type (“text-plain”). See the options for gnunet-publish(1) on how to supply metadata by hand.</p>
<p>The <code>--printf</code> (<code>-f</code>), <code>--dir-printf</code> (<code>-F</code>) and <code>--iter-printf</code> (<code>-i</code>) arguments offer powerful tools for manipulating the output printed. For instance,</p>
<p>Example 4:</p>
<p> <br/> $ gnunet-search -f '%f (%s bytes)\n' commons</p>
<p>will print a simple list of the results that match the “commons” keyword, with only the file name and the size printed, without any URI. Or, for instance,</p>
<p>Example 5:</p>
<p> <br/> #!/bin/sh <br/> { <br/> printf '&lt;list&gt;' <br/> gnunet-search -f ' <br/> &lt;file uri=&quot;%u&quot;&gt; <br/> &lt;filename len=&quot;%l&quot;&gt;%f&lt;/filename&gt; <br/> &lt;size&gt;%s&lt;/size&gt; <br/> &lt;mimetype&gt;%m&lt;/mimetype&gt; <br/> &lt;result_id&gt;%n&lt;/result_id&gt; <br/> &lt;metadata&gt;%a <br/> &lt;/metadata&gt; <br/> &lt;/file&gt;' \ <br/> -i ' <br/> &lt;property tid=&quot;%i&quot; type=&quot;%t&quot;&gt; <br/> &lt;content len=&quot;%l&quot;&gt;%p&lt;/content&gt; <br/> &lt;property_id&gt;%n&lt;/property_id&gt; <br/> &lt;provided_by&gt;%w&lt;/provided_by&gt; <br/> &lt;/property&gt;' \ <br/> -t '2 s' commons <br/> printf '\n&lt;/list&gt;\n' <br/> } &gt; commons.xml</p>
<p>will run for two seconds and then create a file named commons.xml, containing the search results that match the “commons” keyword in XML format.</p> <h2>SEE ALSO</h2>
<p>gnunet-download(1), gnunet-fs-gtk(1), gnunet-publish(1), gnunet.conf(5)</p>
<p>The full documentation for GNUnet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet packages are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
