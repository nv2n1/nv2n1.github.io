---

title: "amulecmd(1)"
name: "amulecmd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amulecmd/"
description: "amulecmd – Console-based program to control aMule"
---

<p>amulecmd – Console-based program to control aMule</p> <h2>SYNOPSIS</h2>
<p>amulecmd [-h &lt;host&gt;] [-p &lt;port&gt;] [-P &lt;password&gt;] [-f &lt;path&gt;] [-q] [-v] [-l &lt;lang&gt;] { [-w] | [-c &lt;command&gt;] }</p><p>amulecmd [--create-config-from=&lt;path&gt;]</p><p>amulecmd [--version]</p><p>amulecmd [--help]</p><h2>DESCRIPTION</h2>
<p><b>amulecmd</b> is a console-based client to control aMule.</p>
<dl> 
<dt><b>[ -h</b> <i>&lt;host&gt;</i>, <b>--host</b>=<i>&lt;host&gt;</i> <b>]</b></dt> 
<dd>Host where aMule is running (default: <i>127.0.0.1</i>). <i>&lt;host&gt;</i> might be an IP address or a DNS name</dd> 
<dt><b>[ -p</b> <i>&lt;port&gt;</i>, <b>--port</b>=<i>&lt;port&gt;</i> <b>]</b></dt> 
<dd>aMule's port for External Connections, as set in Preferences-&gt;Remote Controls (default: <i>4712</i>)</dd> 
<dt><b>[ -P</b> <i>&lt;password&gt;</i>, <b>--password</b>=<i>&lt;password&gt;</i> <b>]</b></dt> 
<dd>External Connections password.</dd> 
<dt><b>[ -f</b> <i>&lt;path&gt;</i>, <b>--config-file</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Use the given configuration file. Default configuration file is <i>~/.aMule/remote.conf</i></dd> 
<dt><b>[ -q, <b>--quiet ]</b></b></dt> 
<dd>Do not print any output to stdout.</dd> 
<dt><b>[ -v, <b>--verbose ]</b></b></dt> 
<dd>Be verbose - show also debug messages.</dd> 
<dt><b>[ -l</b> <i>&lt;lang&gt;</i>, <b>--locale</b>=<i>&lt;lang&gt;</i> <b>]</b></dt> 
<dd>Sets program locale (language). See the <b>NOTES</b> section for the description of the <i>&lt;lang&gt;</i> parameter.</dd> 
<dt><b>[ -w, <b>--write-config ]</b></b></dt> 
<dd>Write command line options to config file and exit</dd> 
<dt><b>[ -c</b> <i>&lt;command&gt;</i>, <b>--command</b>=<i>&lt;command&gt;</i> <b>]</b></dt> 
<dd>Execute <i>&lt;command&gt;</i> as if it was entered at amulecmd's prompt and exit.</dd> 
<dt><b>[ --create-config-from</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Create config file based upon <i>&lt;path&gt;</i>, which must point to a valid aMule config file, and then exit.</dd> 
<dt><b>[ --force-zlib ]</b></dt> 
<dd>Force ZLIB compression on the External Connection link regardless of the dialed-IP locality. Useful when the server side is reachable over a VPN tunnel that resolves to a LAN IP and the heuristic would otherwise skip compression.</dd> 
<dt><b>[ --version ]</b></dt> 
<dd>Displays the current version number.</dd> 
<dt><b>[ --help ]</b></dt> 
<dd>Prints a short usage description.</dd>
</dl> <h2>COMMANDS</h2>
<p>All commands are case insensitive.</p> <h3>Add <i>&lt;eD2k-link&gt;</i> | <i>&lt;magnet-link&gt;</i></h3>
<p>Adds an eD2k-link or a magnet-link to the core.</p>
<p>The eD2k link to be added can be:</p> <ul> <li>a file link (ed2k://|file|...), it will be added to the download queue;</li> <li>a server link (ed2k://|server|...), it will be added to the server list;</li> <li>a serverlist link, in which case all servers in the list will be added to the server list.</li>
</ul> <p>The magnet link must contain the eD2k hash and file length.</p> <h3>Cancel <i>&lt;hash&gt;</i> | <i>&lt;number&gt;</i></h3>
<p>Cancels the download specified by <i>&lt;hash&gt;</i> or <i>&lt;number&gt;</i>. To get the value use <b>show</b>.</p> <h3>Connect [ <i>kad</i> | <i>ed2k</i> | <i>&lt;ip|name&gt;</i> ]</h3>
<p>Connect to the network.</p>
<p>This will connect to all networks that are enabled in Preferences.</p>
<p>With the optional parameter you can specify which network to connect to. Giving a server address in the form of IP:Port (where IP is either a dotted decimal IPv4 address or a resolvable DNS name) aMule will connect to that server only.</p> <h3>Disconnect [ <i>ed2k</i> | <i>kad</i> ]</h3>
<p>Disconnect from all networks you are connected to, or just disconnect from the specified network.</p> <h3>Download <i>&lt;number&gt;</i></h3>
<p>Start downloading a file.</p>
<p>The <i>&lt;number&gt;</i> of a file from the last search has to be given. Example: `download 12' will start to download the file with the number 12 of the previous search.</p> <h3>Exit</h3>
<p>Disconnect from amule/amuled and quit amulecmd.</p> <h3>Get <i>&lt;what&gt;</i></h3>
<p>Get and display a preference value.</p>
<p>Available values for <i>&lt;what&gt;</i>:</p> <dl> 
<dt>BwLimits</dt> 
<dd>Get bandwidth limits.</dd> 
<dt>IPFilter</dt> 
<dd>Get IPFilter preferences.</dd>
</dl> <h3>Help [ <i>&lt;command&gt;</i> ]</h3>
<p>Prints a short usage description. If called without parameter, it shows a list of available commands. If called with <i>&lt;command&gt;</i>, it shows a short description of the given command.</p> <h3>Pause <i>&lt;hash&gt;</i> | <i>&lt;number&gt;</i></h3>
<p>Pauses the download specified by <i>&lt;hash&gt;</i> or <i>&lt;number&gt;</i>. To get the value use <b>show</b>.</p> <h3>Priority <i>&lt;priority&gt;</i> <i>&lt;hash&gt;</i> | <i>&lt;number&gt;</i></h3>
<p>Set priority of a download specified by <i>&lt;hash&gt;</i> or <i>&lt;number&gt;</i>.</p>
<p>Available values for <i>&lt;priority&gt;</i>:</p> <dl> 
<dt>Auto</dt> 
<dd>Automatic priority.</dd> 
<dt>High</dt> 
<dd>High priority.</dd> 
<dt>Low</dt> 
<dd>Low priority.</dd> 
<dt>Normal</dt> 
<dd>Normal priority.</dd>
</dl> <h3>Progress</h3>
<p>Shows the progress of an on-going search.</p> <h3>Quit</h3>
<p>A synonym of the <b>exit</b> command.</p> <h3>Reload <i>&lt;what&gt;</i></h3>
<p>Reloads a given object.</p>
<p>Available values for <i>&lt;what&gt;</i>:</p> <dl> 
<dt>Shared</dt> 
<dd>Reload shared files list.</dd> 
<dt>IPFilter</dt> 
<dd>Reload IP filter tables.</dd>
</dl> <h3>Reset</h3>
<p>Reset the log.</p> <h3>Results</h3>
<p>Shows you the results of the last search.</p> <h3>Resume <i>&lt;hash&gt;</i> | <i>&lt;number&gt;</i></h3>
<p>Resumes the download specified by <i>&lt;hash&gt;</i> or <i>&lt;number&gt;</i>. To get the value use <b>show</b>.</p> <h3>Search <i>&lt;type&gt;</i> [<i>&lt;filters&gt;</i>] <i>&lt;keyword&gt;</i></h3>
<p>Makes a search for the given <i>&lt;keyword&gt;</i>. A search type and a keyword to search is mandatory to do this. Example: `search kad amule' performs a kad search for `amule'.</p>
<p>Available search types:</p> <dl> 
<dt>Global</dt> 
<dd>Performs a global search.</dd> 
<dt>Kad</dt> 
<dd>Performs a search on the Kademlia network.</dd> 
<dt>Local</dt> 
<dd>Performs a local search.</dd>
</dl> <p>Optional filters can be placed before, after, or interleaved with the search keyword(s):</p> <dl> 
<dt><b>--type</b> <i>&lt;Audio|Video|Image|Doc|Pro|Arc|Iso&gt;</i></dt> 
<dd>Restrict results to the given file type.</dd> 
<dt><b>--extension</b> <i>&lt;ext&gt;</i> (alias: <b>--ext</b>)</dt> 
<dd>Restrict results to a specific file extension (e.g. <i>iso</i>, <i>mp3</i>).</dd> 
<dt><b>--avail</b> <i>&lt;N&gt;</i> (alias: <b>--availability</b>)</dt> 
<dd>Minimum number of sources a result must report.</dd> 
<dt><b>--min-size</b> <i>&lt;N[KMG]&gt;</i></dt> 
<dd>Smallest file size to return. Suffixes use binary multipliers (K = 1024, M = K×1024, G = M×1024); no suffix means bytes.</dd> 
<dt><b>--max-size</b> <i>&lt;N[KMG]&gt;</i></dt> 
<dd>Largest file size to return. Same suffixes as <b>--min-size</b>.</dd>
</dl> <p>Example: `search global linux iso --type Iso --min-size 100M' returns results for “linux iso” of file-type Iso at least 100 MiB.</p> <h3>Set <i>&lt;what&gt;</i></h3>
<p>Sets a given preferences value.</p>
<p>Available values for <i>&lt;what&gt;</i>:</p> <dl> 
<dt>BwLimits</dt> 
<dd>Set bandwidth limits.</dd> 
<dt>IPFilter</dt> 
<dd>Set IPFilter preferences.</dd>
</dl> <h3>Show <i>&lt;what&gt;</i></h3>
<p>Shows upload/download queue, servers list or shared files list.</p>
<p>Available values for <i>&lt;what&gt;</i>:</p> <dl> 
<dt>DL</dt> 
<dd>Show download queue.</dd> 
<dt>Log</dt> 
<dd>Show log.</dd> 
<dt>Servers</dt> 
<dd>Show servers list.</dd> 
<dt>Shared</dt> 
<dd>Show shared files list.</dd> 
<dt>UL</dt> 
<dd>Show upload queue.</dd>
</dl> <h3>Shutdown</h3>
<p>Shutdown the remote running core (amule/amuled). This will also shut down the text client, since it is unusable without a running core.</p> <h3>Statistics [ <i>&lt;number&gt;</i> ]</h3>
<p>Show statistics tree.</p>
<p>The optional <i>&lt;number&gt;</i> in the range of 0-255 can be passed as argument to this command, which tells how many entries of the client version subtree should be shown. Passing 0, or omitting it means `unlimited'.</p>
<p>Example: `statistics 5' will show only the top 5 versions for each client type.</p> <h3>Status</h3>
<p>Show connection status, current up/download speeds, etc.</p> <h2>NOTES</h2> <h3>Paths</h3>
<p>For all options which take a <i>&lt;path&gt;</i> value, if the <i>path</i> contains no directory part (i.e. just a plain filename), then it is considered to be under the aMule configuration directory, <i>~/.aMule</i>.</p> <h3>Languages</h3>
<p>The <i>&lt;lang&gt;</i> parameter for the <b>-l</b> option has the following form: <i>lang</i>[<b>_</b><i>LANG</i>][<b>.</b><i>encoding</i>][<b>@</b><i>modifier</i>] where <i>lang</i> is the primary language, <i>LANG</i> is a sublanguage/territory, <i>encoding</i> is the character set to use and <i>modifier</i> allows the user to select a specific instance of localization data within a single category.</p>
<p>For example, the following strings are valid:</p>
<p>de
<br/>
de_DE
<br/>
de_DE.iso88591
<br/>
de_DE@euro
<br/>
de_DE.iso88591@euro</p>
<p>Though all the above strings are accepted as valid language definitions, <i>encoding</i> and <i>modifier</i> are yet unused.</p>
<p>In addition to the format above, you can also specify full language names in English - so <b>-l german</b> is also valid and is equal to <b>-l de_DE</b>.</p>
<p>When no locale is defined, either on command-line or in config file, system default language will be used.</p> <h2>FILES</h2>
<p>~/.aMule/remote.conf</p> <h2>EXAMPLE</h2>
<p>Typically amulecmd will be first run as:</p>
<p><b>amulecmd</b> <b>-h</b> <i>hostname</i> <b>-p</b> <i>ECport</i> <b>-P</b> <i>ECpassword</i> <b>-w</b></p>
<p>or</p>
<p><b>amulecmd</b> <b>--create-config-from</b>=<i>/home/username/.aMule/amule.conf</i></p>
<p>These will save settings to <i>$HOME/.aMule/remote.conf</i>, and later you only need to type:</p>
<p><b>amulecmd</b></p>
<p>Of course, you don't have to follow this example.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs either on our forum (<i>https://github.com/amule-org/amule/discussions</i>), or in our bugtracker (<i>https://github.com/amule-org/amule/issues</i>). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.</p> <h2>COPYRIGHT</h2>
<p>aMule and all of its related utilities are distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amule/">amule</a>(1), <b><a href="/docs/linux/man/1-amuled/">amuled</a></b>(1)</b></p> <h2>AUTHOR</h2>
<p>This manpage was written by Vollstrecker &lt;amule@vollstreckernet.de&gt;</p>
