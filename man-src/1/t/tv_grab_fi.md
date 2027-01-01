---

title: "tv_grab_fi(1)"
name: "tv_grab_fi"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_fi/"
description: "tv_grab_fi – Grab TV listings for Finland"
---

<p>tv_grab_fi – Grab TV listings for Finland</p> <h2>SYNOPSIS</h2>
<p>tv_grab_fi [--cache &lt;FILE&gt;] [--config-file &lt;FILE&gt;] [--days &lt;N&gt;] [--gui [&lt;OPTION&gt;]] [--no-randomize] [--offset &lt;N&gt;] [--output &lt;FILE&gt;] [--quiet]</p><p>tv_grab_fi --capabilities</p><p>tv_grab_fi --configure [--cache &lt;FILE&gt;] [--config-file &lt;FILE&gt;] [--gui [&lt;OPTION&gt;]] [--quiet]</p><p>tv_grab_fi --description</p><p>tv_grab_fi --help|-h|-?</p><p>tv_grab_fi --list-channels [--cache &lt;FILE&gt;] [--gui [&lt;OPTION&gt;]] [--quiet]</p><p>tv_grab_fi --version</p><h2>DESCRIPTION</h2>
<p>Grab TV listings for several channels available in Finland. The data comes from various sources, e.g. www.telkku.com. The grabber relies on parsing HTML, so it might stop working when the web page layout is changed.</p>
<p>You need to run &quot;tv_grab_fi --configure&quot; first to create the channel configuration for your setup. Subsequently runs of &quot;tv_grab_fi&quot; will grab the latest data, process them and produce XML data on the standard output.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>NONE</b></dt> 
<dd>Grab mode.</dd> 
<dt><b>--capabilities</b></dt> 
<dd>Show the capabilities this grabber supports. See also &lt;http://wiki.xmltv.org/index.php/XmltvCapabilities&gt;.</dd> 
<dt><b>--configure</b></dt> 
<dd>Generate the configuration file by asking the users which channels to grab.</dd> 
<dt><b>--description</b></dt> 
<dd>Print the description for this grabber.</dd> 
<dt><b>--help|-h|-?</b></dt> 
<dd>Show this help page.</dd> 
<dt><b>--list-channels</b></dt> 
<dd>Fetch all available channels from the various sources and write them to the standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of this grabber.</dd>
</dl> <h2>GENERIC OPTIONS</h2>
<dl> 
<dt><b>--cache </b><b><i>FILE</i></b></dt> 
<dd>File name to cache the fetched HTML data in. This speeds up subsequent runs using the same data.</dd> 
<dt><b>--gui [OPTION]</b></dt> 
<dd>Enable the graphical user interface. If you don't specify <b>OPTION</b> then XMLTV will automatically choose the best available GUI. Allowed values are:</dd>
</dl> <dl> 
<dt><b>Term</b></dt> 
<dd>Terminal output with a progress bar</dd> 
<dt><b>TermNoProgressBar</b></dt> 
<dd>Terminal output without progress bar</dd> 
<dt><b>Tk</b></dt> 
<dd>Tk-based GUI</dd>
</dl> 
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Suppress any progress messages to the standard output.</dd>
</dl> <h2>CONFIGURE MODE OPTIONS</h2>
<dl> 
<dt><b>--config-file </b><b><i>FILE</i></b></dt> 
<dd>File name to write the configuration to. <p>Default is <i>$HOME</i><i>/.xmltv/tv_grab_fi.conf</i>.</p> </dd>
</dl> <h2>GRAB MODE OPTIONS</h2>
<dl> 
<dt><b>--config-file </b><b><i>FILE</i></b></dt> 
<dd>File name to read the configuration from. <p>Default is <i>$HOME</i><i>/.xmltv/tv_grab_fi.conf</i>.</p> </dd> 
<dt><b>--days </b><b>&quot;N&quot;</b></dt> 
<dd>Grab &quot;N&quot; days of TV data. <p>Default is 14 days.</p> </dd> 
<dt><b>--no-randomize</b></dt> 
<dd>Grab TV data in deterministic order, i.e. first fetch channel 1, days 1 to N, then channel 2, and so on. <p>Default is to use a random access pattern. If you only grab TV data from one source then the randomizing is a no-op.</p> </dd> 
<dt><b>--offset </b><b>&quot;N&quot;</b></dt> 
<dd>Grab TV data starting at &quot;N&quot; days in the future. <p>Default is 0, i.e. today.</p> </dd> 
<dt><b>--output </b><b><i>FILE</i></b></dt> 
<dd>Write the XML data to <i>FILE</i> instead of the standard output.</dd>
</dl> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>The configuration file is line oriented, each line can contain one command. Empty lines and everything after the &quot;#&quot; comment character is ignored. Supported commands are:</p>
<dl> 
<dt><b>channel ID NAME</b></dt> 
<dd>Grab information for this channel. &quot;ID&quot; depends on the source, &quot;NAME&quot; is ignored and forwarded as is to the XMLTV output file. This information can be automatically generated using the grabber in the configuration mode.</dd> 
<dt><b>series description NAME</b></dt> 
<dd>If a programme title matches &quot;NAME&quot; then the first sentence of the description, i.e. everything up to the first period (&quot;.&quot;), question mark (&quot;?&quot;) or exclamation mark (&quot;!&quot;), is removed from the description and is used as the name of the episode.</dd> 
<dt><b>series title NAME</b></dt> 
<dd>If a programme title contains a colon (&quot;:&quot;) then the grabber checks if the left-hand side of the colon matches &quot;NAME&quot;. If it does then the left-hand side is used as programme title and the right-hand side as the name of the episode.</dd> 
<dt><b>title map &quot;FROM&quot; 'TO'</b></dt> 
<dd>If the programme title starts with the string &quot;FROM&quot; then replace this part with the string &quot;TO&quot;. The strings must be enclosed in single quotes (&quot;'&quot;) or double quotes (&quot;&quot;&quot;). The title mapping occurs before the &quot;series&quot; command processing.</dd> 
<dt><b>title strip parental level</b></dt> 
<dd>At the beginning of 2012 some programme descriptions started to include parental levels at the end of the title, e.g. &quot;(S)&quot;. With this command all parental levels will be removed from the titles automatically. This removal occurs before the title mapping.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xmltv.</p> <h2>AUTHORS</h2> <h3>Current</h3>
<dl> 
<dt>Stefan Becker &quot;chemobejk at gmail dot com&quot;</dt> 
 
<dt>Ville Ahonen &quot;ville dot ahonen at iki dot fi&quot;</dt> 

</dl> <h3>Retired</h3>
<dl> 
<dt>Matti Airas</dt> 

</dl> <h2>BUGS</h2>
<p>The channels are identified by channel number rather than the RFC2838 form recommended by the XMLTV DTD.</p>
