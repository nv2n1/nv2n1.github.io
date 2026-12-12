---

title: "tv_grab_huro(1)"
name: "tv_grab_huro"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_huro/"
description: "tv_grab_huro – Grab TV listings for Hungary or Romania."
---

<p> tv_grab_huro &#8211; Grab TV listings for Hungary or Romania. </p>
<h2>SYNOPSIS</h2>
<p> tv_grab_huro &#8211;help </p>
<p> tv_grab_huro [&#8211;config-file FILE] &#8211;configure [&#8211;gui GUITYPE] </p>
<p> tv_grab_huro [&#8211;config-file FILE] [&#8211;output FILE] [&#8211;days N] [&#8211;offset N] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>[&#8211;slow] [&#8211;get-full-description] [&#8211;max-desc-length LENGTH]<br/>
 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>[&#8211;icons | (&#8211;local-icons DIRECTORY [&#8211;no-fetch-icons])]<br/>
 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>[&#8211;gui GUITYPE] [&#8211;quiet]</p>
<p> tv_grab_huro &#8211;list-channels &#8211;loc [hu | ro] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>[&#8211;icons | (&#8211;local-icons DIRECTORY [&#8211;no-fetch-icons])]</p>
<p> tv_grab_huro &#8211;capabilities </p>
<p> tv_grab_huro &#8211;version</p>
<h2>DESCRIPTION</h2>
<p> Output TV listings for several channels available in Hungary or Romania. The grabber relies on parsing HTML so it might stop working at any time. </p>
<p> First run <code>tv_grab_huro --configure</code> to choose, which channels you want to download. Then running <code>tv_grab_huro</code> with no arguments will output listings in XML format to standard output. </p>
<p> <code>--configure</code> Prompt for which channels, and write the configuration file. </p>
<p> <code>--config-file </code><code>FILE</code> Set the name of the configuration file, the default is <code>~/.xmltv/tv_grab_huro.conf</code>. This is the file written by <code>--configure</code> and read when grabbing. </p>
<p> <code>--gui </code><code>GUITYPE</code> Use this option to enable a graphical interface to be used. OPTION may be &#8216;Tk&#8217;, or left blank for the best available choice. Additional allowed values of OPTION are &#8216;Term&#8217; for normal terminal output (default) and &#8216;TermNoProgressBar&#8217; to disable the use of Term::ProgressBar. </p>
<p> <code>--output </code><code>FILE</code> Write to FILE rather than standard output. </p>
<p> <code>--days N</code> Grab N days. The default is eight. </p>
<p> <code>--offset N</code> Start N days in the future. The default is to start from today. </p>
<p> <code>--quiet</code> Suppress the progress messages normally written to standard error. </p>
<p> <code>--slow</code> Enables long strategy run: port.hu publishes only some (vital) information on the actual listing pages, the rest is shown in a separate popup window. If you&#8217;d like to parse the data from these popups as well, supply this flag. But consider that the grab process takes much longer when doing so, since many more web pages have to be retrieved. </p>
<p> <code>--get-full-description</code> This is quite like <code>--slow</code> but doesn&#8217;t always download data from popup window. Instead this is only requested if description in overview is truncated. </p>
<p> <code>--list-channels</code> Write output giving &lt;channel&gt; elements for every channel available (ignoring the config file), but no programmes. </p>
<p> <code>--capabilities</code> Show which capabilities the grabber supports. For more information, see &lt;<a rel="nofollow" href="http://wiki.xmltv.org/index.php/XmltvCapabilities">http://wiki.xmltv.org/index.php/XmltvCapabilities</a>&gt; </p>
<p> <code>--version</code> Show the version of the grabber. </p>
<p> <code>--icons</code> and <code>--local-icons </code><code>DIRECTORY</code> get the URL for channel-logos together with the channel-list. With <code>--icons</code> specified the logos(images) will be not fetched just their URL (<a rel="nofollow" href="http://...)">http://&#8230;)</a> will be written in the output XML. If called with <code>--local-icons</code>, the generated URL (file://&#8230;) will point to the the local directory DIRECTORY and all channel logos will be grabbed and saved under this place. Use <code>--no-fetch-icons</code> option to disable the icon fetching. Note: icon fetching currently works for Hungary and Romania only. </p>
<p> <code>--max-desc-length </code><code>LENGTH</code> can be used to maximize the lenght of the grabbed program long description. This can be usefull if you have a viewer program (using this xmltv output), which can not be display userfriendly the description if it is more then LENGTH character. </p>
<p> <code>--help</code> Print a help message and exit.</p>
<h2>SEE ALSO</h2>
<p> <i>xmltv</i>(5).</p>
<h2>AUTHOR</h2>
<p> Attila Szekeres and Zsolt Varga. Based on tv_grab_fi by Matti Airas. Heavily patched and earlier maintained by Stefan siegl &lt;stesie [at] brokenpipe.de&gt;, reworked and now maintained by Balazs Molnar &lt;mbdev [at] freemail.hu&gt;.</p>
<h2>BUGS</h2>
<p> The data source does not include full channels information and the channels are identified by short names rather than the RFC2838 form recommended by the XMLTV DTD. </p>
