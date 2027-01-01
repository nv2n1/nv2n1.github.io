---

title: "tv_grab_na_dd(1)"
name: "tv_grab_na_dd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_na_dd/"
description: "tv_grab_na_dd – Grab TV listings for North America using Schedules Direct http://www.schedulesdirect.org"
---

<p>tv_grab_na_dd – Grab TV listings for North America using Schedules Direct http://www.schedulesdirect.org</p> <h2>SYNOPSIS</h2>
<pre><code>    tv_grab_na_dd --help
    tv_grab_na_dd --version
    tv_grab_na_dd --capabilities
    tv_grab_na_dd --configure [--config-file FILE] [--dd-data FILE]
                              [--reprocess] [--auto-config add|ignore]
                              [--gui OPTION]
    tv_grab_na_dd --list-lineups [--config-file FILE] [--dd-data FILE]
                                 [--reprocess]
    tv_grab_na_dd [--config-file FILE] [--dd-data FILE]
                  [--reprocess] [--auto-config add|ignore]
                  [--days N] [--offset N] [--quiet] [--notrim]
                  [--old-chan-id] [--low-mem] [--output FILE]
                  [--list-channel] [--share SHAREDIR] [--list-times]
                  [--download-only] [--padd n] [--dropbadchar] [--agent NAME]</code></pre><h2>DESCRIPTION</h2>
<p>This script downloads TV listings using Schedules Direct's data service, converts it to XMLTV format, and outputs the results.</p>
<p>You must first register with Schedules Direct at: &lt;http://www.schedulesdirect.org&gt;</p>
<p>Schedules Direct is a non-profit organization whose mission is to provide low-cost television program guide data to end-users of Open Source and Freeware applications.</p>
<p>The raw data source is Schedules Direct's SD-DD service, which purchases Data from Gracenote (formerly known as Tribune Media Services).</p>
<p>While the service is not available for free, Schedules Direct strives to keep costs as low as possible.</p>
<p>First you must become a member at the &lt;http://www.schedulesdirect.org&gt; site.</p>
<p>Next, you use that website to add lineup(s) to your account.</p>
<p>Next, you execute &quot;tv_grab_na_dd --configure&quot; to set up the grabber.</p>
<p>Finally, you execute <b>tv_grab_na_dd</b> with no arguments and it will output listings in XML format to standard output. See below for other options.</p>
<p>Like many utilities, tv_grab_na_dd tries to exit with a &quot;0&quot; on success and something else on error.</p> <h2>Stand-alone options</h2>
<dl> 
<dt>--help</dt> 
<dd>Print a help message and exit.</dd> 
<dt>--version</dt> 
<dd>Show the version of the grabber.</dd> 
<dt>--capabilities</dt> 
<dd>Show which capabilities the grabber supports. For more information, see &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;</dd>
</dl> <h2>Mode selection (default is grab mode)</h2>
<dl> 
<dt>--configure</dt> 
<dd>Activates configure mode. If a config file already exists the values are used as defaults.</dd> 
<dt>--gui OPTION</dt> 
<dd>Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of Term::ProgressBar.</dd> 
<dt>--list-lineups</dt> 
<dd>Lists available lineups. Only requires username in the config file. Used by programs that automate the &quot;--configure&quot; process.</dd>
</dl> <h2>General Options</h2>
<dl> 
<dt>--config-file <i>file</i></dt> 
<dd>Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_na_dd.conf</b>. This is the file created during &quot;--configure&quot; mode.</dd> 
<dt>--dd-data <i>file</i></dt> 
<dd>Store raw Data Direct data to this file. (default is a temporary file)</dd> 
<dt>--reprocess</dt> 
<dd>Don't get data from Data Direct, but reprocess a file saved with --dd-data.</dd> 
<dt>--auto-config <i>add|ignore</i></dt> 
<dd>When used in --configure mode, updates the config file, removing old channels, and adding or ignoring new channels. Prompts are skipped if defaults are available in the current config file. <p>When used in grab mode, appends new channels to the config file.</p> </dd>
</dl> <h2>Grabber Mode options</h2>
<dl> 
<dt>--days <i>n</i></dt> 
<dd>Grab <i>n</i> days. The default is 7.</dd> 
<dt>--offset <i>n</i></dt> 
<dd>Start N days after the default.</dd> 
<dt>--quiet</dt> 
<dd>Suppress some messages normally written to standard error.</dd> 
<dt>--notrim</dt> 
<dd>Data Direct includes shows in progress at the start time. The default behavior is to filter these shows out so data can be cleanly split between days. This option turns off that filter so you get shows in progress a tthe start time.</dd> 
<dt>--old-chan-id</dt> 
<dd>Use a channel id similar to the one used by the old <b>tv_grab_na</b> grabber.</dd> 
<dt>--low-mem</dt> 
<dd>Omit all but the most basic program information. Reduces memory usage.</dd> 
<dt>--output <i>file</i></dt> 
<dd>Write xml to <i>file</i> rather than standard output.</dd> 
<dt>--list-channel</dt> 
<dd>Same as <b>--days</b> 0</dd> 
<dt>--share <i>SHAREDIR</i></dt> 
<dd>tv_grab_na_icons stores icons in <i>SHAREDIR</i>/icons. The share directory is set at install time, but there may be times when it needs to be specified. (for example: no write access to the default share directory)</dd> 
<dt>--list-times</dt> 
<dd>Report to STDERR the Schedules Direct blockedTime (not currently enforced) and suggestedTime values to assist automated processes with scheduling.</dd> 
<dt>--download-only</dt> 
<dd>Don't generate any output, just fetch the data. Personally I don't see the point, but it was requested and easy to add.</dd> 
<dt>--padd <i>n</i></dt> 
<dd>Add &lt;n&gt; spaces to the front of the start date. This is normally not needed, but can be helpful in working around a SD-DD problem when the request packet spans TCP packets. Recommended initial value is &quot;20&quot;. This is only needed if you get &quot;invalid start time&quot; messages. If this helps, please post results to the list.</dd> 
<dt>--dropbadchar</dt> 
<dd>DD data is supposed to be in UTF-8 format. Sometimes DD sends bad characters which cause a &quot;Bad XML from DD&quot; error. This option causes those bad characters to be deleted.</dd> 
<dt>--agent NAME</dt> 
<dd>appends NAME to the http agent string when fetching data. This is a polite way to tell Schedules Direct which application is being used. It helps developers know how many people are using their application and gives applications credit towards free accounts.</dd>
</dl> <h2>Automating configuration</h2>
<p>Sometimes applications want to call <b>tv_grab_na_dd</b> as a standalone application, but automate the configure process. The best way is to hook in to the XMLTV::Ask module, but if that's not available, here is a solution.</p>

<p>Step1. Application creates config file with username (and optionally password).</p><p>Step2. &quot;tv_grab_na_dd --dd-data lineups.xml --list-lineups&quot;</p>
<p>Step3. Application adds desired lineup to config file.</p>
<p>Step4. &quot;tv_grab_na_dd --dd-data lineups.xml --reprocess --auto-config add --list-channels&quot;</p>
<p>Step5. Application edits config file as needed, and deletes lineups.xml.</p> <h2>Grabber Timing</h2>
<p>Data Direct offers a &quot;suggested download time&quot; that can be retrieved with the &quot;--list-times&quot; option. Its use is encouraged.</p> <h2>Handling Multiple Linups</h2>
<p>tv_grab_na_dd only outputs a single lineup. If your Schedules Direct account has multiple lineups, they are all downloaded even though only one is output.</p>
<p>To process multiple lineups, use separate --config-file. Separate config files are also handy if you need different channel sets for a lineup (common with MythTV). To prevent re-downloading the data on subsequent passes, the &quot;--reprocess&quot; option is recommended.</p>
<p>Here's an example: (the = sign is optional, but helps readability)</p>

<pre> tv_grab_na_dd --config-file=lineup1.dat --output=lineup1.xml --dd-data=dd.xml
 tv_grab_na_dd --config-file=lineup2.dat --output=lineup2.xml --dd-data=dd.xml --reprocess
 tv_grab_na_dd --config-file=lineup3.dat --output=lineup3.xml --dd-data=dd.xml --reprocess
</pre>
<p>Each config file specifies the desired lineup and channel list.</p>
<p>If you want to merge the lineups into a single file, you can use tv_cat</p>

<pre> tv_cat lineup1.xml lineup2.xml lineup3.xml &gt;guide.xml
</pre> <h2>Adding icon links to listings</h2>
<p><b>tv_grab_na_dd</b> checks for channel icons in a directory <b><i>share</i></b><b></b>/<b>icons</b>. The <i>share</i> directory is usually set during the install. For windows exe users, it defaults to the location where <b>xmltv.exe</b> is. <b>tv_grab_na_icons</b> is available to download the icons.</p> <h2>Notes on channel lists</h2>
<p>Channel lists can be configured both at the Schedules Direct website and through the grabber. This is done to allow multiple config files with different channel lists as Schedules Direct only supports a single channel map per lineup.</p>
<p>Similarly, tv_grab_na_dd only supports a single channel mapping for a station. If multiple mappings are detected, only the first one is used and you are advised to adjust your Schedules Direct lineup.</p> <h2>Notes on episode numbers</h2>
<p>Three episode-num formats are supplied (when available)</p>
<dl> 
<dt>xmltv_ns</dt> 
<dd>always &quot;..a/b&quot; for part &quot;a&quot; of &quot;b&quot;. First two xmltv_ns fields always blank.</dd> 
<dt>dd_progid</dt> 
<dd>Gracenote generated &quot;a.b.c/d&quot; where &quot;a&quot; is a unique program id, &quot;b&quot; is a unique episode id, &quot;c/d&quot; is part &quot;c&quot; of &quot;d&quot; similar to xmltv_ns.</dd> 
<dt>onscreen</dt> 
<dd>Distributor-designated number corresponding to an episode of a specific show. Varies by distributor.</dd>
</dl> <h2>Notes on passwords</h2>
<p>If a password is stored in the config file, the config file should be properly protected. Instead of storing the password in the config file, it can be omitted, and will be prompted for.</p> <h2>Notes on lineup changes</h2>
<p>Data Direct currently adds a channel to your lineup automatically when it is available. When <b>tv_grab_na_dd</b> sees the new channel in the Schedules Direct lineup, it prints a message (and potentially adds or ignores it based on --auto-config).</p>
<p>If you are sensitive to bandwidth issues, I would set <b>--auto-config ignore</b> and periodically check your <b>--config-file</b> for ignored channels and remove from your Schedules Direct lineup.</p> <h2>Notes on previously-shown</h2>
<p>Previous releases of tv_grab_na_dd set XMLTV's &quot;date&quot; field for DD &quot;original-air-date&quot; field. The correct place for the data is &quot;previously-shown-&gt;start&quot; The OAD is in both places temporarily for compatibility reasons.</p>
<p>DD has dropped the &quot;repeat&quot; flag and replaced it with a &quot;new&quot; flag. Now we set &quot;previously-shown</p> <h2>Known issues</h2>
<p>none!</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>Author</h2>
<p>Author/Maintainer: Robert Eden, rmeden@yahoo.com</p> <h3>Contributors:</h3>
<p>Ed Avis, ed@membled.com</p><p>Don Huettl, drh@huettl.net</p>
<p>Matti Airas, mairas@iki.fi (I used tv_grab_fi as a template)</p>
<p>and of course everyone else I forgot to mention. :)</p>
