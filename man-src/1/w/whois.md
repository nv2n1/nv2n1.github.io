---

title: "whois(1)"
name: "whois"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whois/"
description: "whois – client for the whois directory service"
---

<p>whois – client for the whois directory service</p> <h2>SYNOPSIS</h2>
<p>whois [ { -h | --host } HOST ] [ { -p | --port } PORT ] [ -abBcdGHIKlLmMrRx ] [ -g SOURCE:FIRST-LAST ] [ -i ATTR[,ATTR]... ] [ -s SOURCE[,SOURCE]... ] [ -T TYPE[,TYPE]... ] [ --verbose ] [ --no-recursion ] OBJECT</p><p>whois -q KEYWORD</p><p>whois -t TYPE</p><p>whois -v TYPE</p><p>whois --help</p><p>whois --version</p><h2>DESCRIPTION</h2>
<p><b>whois</b> searches for an object in a <i>RFC 3912</i> database.</p>
<p>This version of the whois client tries to guess the right server to ask for the specified object. If no guess can be made it will connect to <i>whois.networksolutions.com</i> for NIC handles or <i>whois.arin.net</i> for IPv4 addresses and network names.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd><i>HOST</i>, <b>--host=</b><i>HOST</i> Connect to <i>HOST</i>.</dd> 
<dt><b>-H</b></dt> 
<dd>Do not display the legal disclaimers that some registries like to show you.</dd> 
<dt><b>-p</b></dt> 
<dd><i>PORT</i>, <b>--port=</b><i>PORT</i> Connect to <i>PORT</i>.</dd> 
<dt><b>-I</b></dt> 
<dd>First query <i>whois.iana.org</i> and then follow its referral to the whois server authoritative for that request. This works for IP addresses, AS numbers and domains. <b>BEWARE</b>: this implies that the IANA server will receive your complete query.</dd> 
<dt><b>--no-recursion</b></dt> 
<dd>Disable recursion from registry to registrar servers.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>--help</b></dt> 
<dd>Display online help.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the program version.</dd>
</dl>
<p>Other options are flags understood by <i>whois.ripe.net</i> and some other RIPE-like servers:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Also search all the mirrored databases.</dd> 
<dt><b>-b</b></dt> 
<dd>Return brief IP address ranges with abuse contact.</dd> 
<dt><b>-B</b></dt> 
<dd>Disable objects filtering. (Show the e-mail addresses.)</dd> 
<dt><b>-c</b></dt> 
<dd>Return the smallest IP address range with a reference to an irt object.</dd> 
<dt><b>-d</b></dt> 
<dd>Return the reverse DNS delegation object too.</dd> 
<dt><b>-g</b></dt> 
<dd><i>SOURCE:FIRST-LAST</i> Search updates from <i>SOURCE</i> database between <i>FIRST</i> and <i>LAST</i> update serial number. It is useful to obtain Near Real Time Mirroring stream.</dd> 
<dt><b>-G</b></dt> 
<dd>Disable grouping of associated objects.</dd> 
<dt><b>-i</b></dt> 
<dd><i>ATTR</i>[,<i>ATTR</i>]... Inverse-search objects having associated attributes. <i>ATTR</i> is the attribute name, while the positional <i>OBJECT</i> argument is the attribute value.</dd> 
<dt><b>-K</b></dt> 
<dd>Return primary key attributes only. An exception is the <i>members</i> attribute of <i>set</i> objects, which is always returned. Another exception are all attributes of the objects <i>organisation</i>, <i>person</i> and <i>role</i>, that are never returned.</dd> 
<dt><b>-l</b></dt> 
<dd>Return the one level less specific object.</dd> 
<dt><b>-L</b></dt> 
<dd>Return all levels of less specific objects.</dd> 
<dt><b>-m</b></dt> 
<dd>Return all one level more specific objects.</dd> 
<dt><b>-M</b></dt> 
<dd>Return all levels of more specific objects.</dd> 
<dt><b>-q</b></dt> 
<dd><i>KEYWORD</i> Return information about the server. <i>KEYWORD</i> can be <i>version</i> for the server version, <i>sources</i> for the list of database sources or <i>types</i> for the list of supported object types.</dd> 
<dt><b>-r</b></dt> 
<dd>Disable recursive lookups for contact information.</dd> 
<dt><b>-R</b></dt> 
<dd>Disable following referrals and force showing the object from the local copy in the server.</dd> 
<dt><b>-s</b></dt> 
<dd><i>SOURCE</i>[,<i>SOURCE</i>]... Request the server to search for objects mirrored from <i>SOURCE</i>. Sources are delimited by comma, and the order is significant. Use the <i>-q sources</i> parameter to obtain a list of valid sources.</dd> 
<dt><b>-t</b></dt> 
<dd><i>TYPE</i> Return the template for a object of <i>TYPE</i>.</dd> 
<dt><b>-T</b></dt> 
<dd><i>TYPE</i>[,<i>TYPE</i>]... Restrict the search to objects of <i>TYPE</i>. Multiple types are separated by a comma.</dd> 
<dt><b>-v</b></dt> 
<dd><i>TYPE</i> Return the verbose template for a object of <i>TYPE</i>.</dd> 
<dt><b>-x</b></dt> 
<dd>Search for only exact match on network address prefix.</dd>
</dl> <h2>NOTES</h2>
<p>When querying the Verisign gTLDs (e.g. .com, .net...) thin registry servers for a domain, the program will automatically prepend the <i>domain</i> keyword to only show domain records. The <i>nameserver</i> or <i>registrar</i> keywords must be used to show other kinds of records.</p>
<p>When querying <i>whois.arin.net</i> for IPv4 or IPv6 networks, the CIDR netmask length will be automatically removed from the query string.</p>
<p>When querying <i>whois.nic.ad.jp</i> for AS numbers, the program will automatically convert the request in the appropriate format, inserting a space after the string <i>AS</i>.</p>
<p>When querying <i>whois.denic.de</i> for domain names and no other flags have been specified, the program will automatically add the flag <i>-T dn</i>.</p>
<p>When querying <i>whois.dk-hostmaster.dk</i> for domain names and no other flags have been specified, the program will automatically add the flag <i>--show-handles</i>.</p>
<p>RIPE-specific command line options are ignored when querying non-RIPE servers. This may or may not be the behaviour intended by the user. When using non-standard query parameters then the command line options which are not to be interpreted by the client must follow the <i>--</i> separator (which marks the beginning of the query string).</p>
<p>If the <i>/etc/whois.conf</i> configuration file exists, it will be consulted to find a server before applying the normal rules. Each line of the file should contain a regular expression to be matched against the query text and the whois server to use, separated by white space. IDN domains must use the ACE format.</p>
<p>The whois protocol does not specify an encoding for characters which cannot be represented by ASCII and implementations vary wildly. If the program knows that a specific server uses a certain encoding, if needed it will transcode the server output to the encoding specified by the current system locale.</p>
<p>Command line arguments will always be interpreted accordingly to the current system locale and converted to the IDN ASCII Compatible Encoding.</p> <h2>FILES</h2>
<p>/etc/whois.conf</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>LANG</dt> 
<dd>When querying <i>whois.nic.ad.jp</i> and <i>whois.jprs.jp</i> English text is requested unless the <i>LANG</i> or <i>LC_MESSAGES</i> environment variables specify a Japanese locale.</dd> 
<dt>WHOIS_OPTIONS</dt> 
<dd>A list of options which will be evaluated before the ones specified on the command line.</dd> 
<dt>WHOIS_SERVER</dt> 
<dd>This server will be queried if the program cannot guess where some kind of objects are located. If the variable does not exist then <i>whois.arin.net</i> will be queried.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>whois.conf</i>(5).</p>
<p><i>RFC 3912</i>: WHOIS Protocol Specification.</p>
<p><i>RIPE Database Query Reference Manual</i>: &lt;<i>https://www.ripe.net/data-tools/support/documentation/ripe-database-query-reference-manual</i>&gt;</p> <h2>BUGS</h2>
<p>The program may have buffer overflows in the command line parser: be sure to not pass untrusted data to it. It should be rewritten to use a dynamic strings library.</p> <h2>HISTORY</h2>
<p>This program closely tracks the user interface of the whois client developed at RIPE by Ambrose Magee and others on the base of the original BSD client.</p> <h2>AUTHOR</h2>
<p><b>Whois</b> and this man page were written by Marco d'Itri &lt;<i>md@linux.it</i>&gt; and are licensed under the terms of the GNU General Public License, version 2 or later.</p>
