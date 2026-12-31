---

title: "htfuzzy(1)"
name: "htfuzzy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htfuzzy/"
description: "htfuzzy – fuzzy command-line search utility for the ht://Dig search engine"
---

<p>htfuzzy – fuzzy command-line search utility for the ht://Dig search engine</p> <h2>SYNOPSIS</h2>
<pre><code>htfuzzy [-c configfile] [-v] algorithm [options]</code></pre><h2>DESCRIPTION</h2>
<p>Description to follow here</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c <i>configfile</i></b></dt> 
<dd>Use the specified <i>configfile</i> instead of the default.</dd> 
<dt><b>-v</b></dt> 
<dd><i>Verbose mode</i> Use this to get more verbose output while running htfuzzy. More than one <i>v</i> can be specified (ie. <i>-vv</i> , <i>-vvv</i> <br/> etc ). Specifying more than two v's is probably only useful for debugging purposes.</dd>
</dl> <h2>Supported Algorithms</h2>
<dl> 
<dt>Different algorithms are supported for searching:</dt> 
<dd><i>soundex</i> Creates a slightly modified soundex key database. Differences with the standard soundex algorithm are: Keys are 6 digits and the first letter is also encoded. 	 <i>metaphone</i> Creates a metaphone key database. This algorithm is more specific to English, but will get fewer &quot;weird&quot; matches than the soundex algorithm. <p><i>accents</i> (No description of the algorithm at the moment)</p> <p><i>endings</i> Creates two databases which can be used to match common word endings. The creation of these databases requires a list of affix rules and a dictionary which uses those affix rules. The format of the affix rules and dictionary files are the ones used by the ispell program. Included with the distribution are the affix rules for English and a fairly small English dictionary. Other languages can be supported by getting the appropriate affix rules and dictionaries. These are available for many languages; check the ispell distribution for more details.</p> <p><i>synonyms</i> Creates a database of synonyms for words. It reads a text database of synonyms and creates a database that htsearch can then use. Each line of the text database consists of words where the first word will have the other words on that line as synonyms.</p>  </dd>
</dl> <h2>Notes on searching</h2>
<dl> 
<dt>Please consult specialised literature to find out how the different algorithms work or simply try another</dt> 
<dd>search strategy you do not get the intended search results.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/htdig/htdig.conf</b></dt> 
<dd>The default configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please refer to the HTML pages (in the htdig-doc package) <b>/usr/share/doc/htdig-doc/html/index.html</b> and the manual pages <i>htdigconfig(8)</i> , <i><a href="/docs/linux/man/1-htmerge/">htmerge</a>(1)</i> , <i><a href="/docs/linux/man/1-htnotify/">htnotify</a>(1)</i> , <i><a href="/docs/linux/man/1-htsearch/">htsearch</a>(1)</i> and <i><a href="/docs/linux/man/1-rundig/">rundig</a>(1)</i> for a detailed description of ht://Dig and its commands.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Robert Ribnitz. It is based on documentation of ht://Dig, and on earlier manpages provided by Christian Schwarz and Stijn de Bekker.</p>
