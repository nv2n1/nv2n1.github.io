---

title: "amuleweb(1)"
name: "amuleweb"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amuleweb/"
description: "amuleweb – aMule web server"
---

<p>amuleweb – aMule web server</p> <h2>SYNOPSIS</h2>
<p>amuleweb [-h &lt;host&gt;] [-p &lt;port&gt;] [-P &lt;password&gt;] [-f &lt;path&gt;] [-q] [-v] [-l &lt;lang&gt;] [-w] [-t &lt;name&gt;] [-s &lt;port&gt;] [-u] [-U &lt;port&gt;] [-z] [-Z] [-A &lt;password&gt;] [-G &lt;password&gt;] [-a | -d] [-L] [--no-php] [-N]</p><p>amuleweb [--create-config-from=&lt;path&gt;]</p><p>amuleweb [--help]</p><p>amuleweb [--version]</p><p>amuleweb [--amule-config-file=&lt;path&gt;]</p><h2>DESCRIPTION</h2>
<p><b>amuleweb</b> manages your access to amule through a web browser. You can start amuleweb together with <b><a href="/docs/linux/man/1-amule/">amule</a></b>(1), or separately, any time later. Options can be specified via command-line or via config-file. Command-line options take precedence over config-file options.</p>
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
<dt><b>[ -t</b> <i>&lt;name&gt;</i>, <b>--template</b>=<i>&lt;name&gt;</i> <b>]</b></dt> 
<dd>Loads the template named <i>&lt;name&gt;</i>. See the <b>SKIN SUPPORT</b> section for details.</dd> 
<dt><b>[ -s</b> <i>&lt;port&gt;</i>, <b>--server-port</b>=<i>&lt;port&gt;</i> <b>]</b></dt> 
<dd>Webserver's HTTP port. This is the port you must point your browser to (default: <i>4711</i>).</dd> 
<dt><b>[ -u ]</b></dt> 
<dd>Enable UPnP.</dd> 
<dt><b>[ -U</b> <i>&lt;port&gt;</i>, <b>--upnp-port</b>=<i>&lt;port&gt;</i> <b>]</b></dt> 
<dd>UPnP port.</dd> 
<dt><b>[ -z, <b>--enable-gzip ]</b></b></dt> 
<dd>Enables using gzip compression in HTTP traffic to save bandwidth.</dd> 
<dt><b>[ -Z, <b>--disable-gzip ]</b></b></dt> 
<dd>Disables using gzip compression (this is the default).</dd> 
<dt><b>[ -A</b> <i>&lt;passwd&gt;</i>, <b>--admin-pass</b>=<i>&lt;passwd&gt;</i> <b>]</b></dt> 
<dd>Full access password for webserver.</dd> 
<dt><b>[ -G</b> <i>&lt;passwd&gt;</i>, <b>--guest-pass</b>=<i>&lt;passwd&gt;</i> <b>]</b></dt> 
<dd>Guest password for webserver.</dd> 
<dt><b>[ -a, <b>--allow-guest ]</b></b></dt> 
<dd>Allows guest access.</dd> 
<dt><b>[ -d, <b>--deny-guest ]</b></b></dt> 
<dd>Denies guest access (default).</dd> 
<dt><b>[ -L, <b>--load-settings ]</b></b></dt> 
<dd>Load/save webserver settings from/to remote aMule. This causes amuleweb to ignore command-line and config-file settings, and load them from aMule. When saving preferences none will be written to the config file, but to aMule. (Of course, this works only for those settings that can be set in aMule's Preferences-&gt;Remote Controls.)</dd> 
<dt><b>[ --no-php ]</b></dt> 
<dd>Disable PHP interpreter (deprecated)</dd> 
<dt><b>[ -N, <b>--no-script-cache ]</b></b></dt> 
<dd>Recompiles PHP pages on each request.</dd> 
<dt><b>[ --create-config-from</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Create config file based upon <i>&lt;path&gt;</i>, which must point to a valid aMule config file, and then exit.</dd> 
<dt><b>[ --force-zlib ]</b></dt> 
<dd>Force ZLIB compression on the External Connection link regardless of the dialed-IP locality. Useful when the server side is reachable over a VPN tunnel that resolves to a LAN IP and the heuristic would otherwise skip compression.</dd> 
<dt><b>[ --help ]</b></dt> 
<dd>Prints a short usage description.</dd> 
<dt><b>[ --version ]</b></dt> 
<dd>Displays the current version number.</dd> 
<dt><b>[ --amule-config-file</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>aMule config file path. <b>DO NOT USE DIRECTLY!</b> aMule uses this option when starting amuleweb at aMule startup. This option causes all other command-line and config-file settings to be ignored, preferences to be read from the given config file, and also implies the <b>-q -L</b> options.</dd>
</dl> <h2>NOTES</h2> <h3>Paths</h3>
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
<p>When no locale is defined, either on command-line or in config file, system default language will be used.</p> <h2>SKIN SUPPORT</h2>
<p><b>amuleweb</b> is capable of displaying information in different skins. These skins are called templates, and you can make amuleweb load a specific template via the <b>-t</b> command line option. Templates are searched in two places: first in <i>~/.aMule/webserver/</i> and then in <i>/usr/share/amule/webserver/</i> if you installed with --prefix=/usr.</p>
<p>Each template must be in a subdirectory of the template name, and this directory must contain all files the template needs.</p> <h2>FILES</h2>
<p>~/.aMule/remote.conf <br/> ~/.aMule/webserver/ <br/> <i>$(pkgdatadir)</i>/webserver/</p> <h2>EXAMPLE</h2>
<p>Typically amuleweb will be first run as:</p>
<p><b>amuleweb</b> <b>-h</b> <i>hostname</i> <b>-p</b> <i>ECport</i> <b>-P</b> <i>ECpassword</i> <b>-s</b> <i>HTTPport</i> <b>-A</b> <i>AdminPassword</i> <b>-w</b></p>
<p>or</p>
<p><b>amuleweb</b> <b>--create-config-from</b>=<i>/home/username/.aMule/amule.conf</i></p>
<p>These will save settings to <i>$HOME/.aMule/remote.conf</i>, and later you only need to type:</p>
<p><b>amuleweb</b></p>
<p>Of course, you may specify any more or less options on the first example line, and you may also totally omit it.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs either on our forum (<i>https://github.com/amule-org/amule/discussions</i>), or in our bugtracker (<i>https://github.com/amule-org/amule/issues</i>). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.</p> <h2>COPYRIGHT</h2>
<p>aMule and all of its related utilities are distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amule/">amule</a>(1), <b><a href="/docs/linux/man/1-amulecmd/">amulecmd</a></b>(1)</b></p> <h2>AUTHOR</h2>
<p>This manpage was written by Vollstrecker &lt;amule@vollstreckernet.de&gt;</p>
