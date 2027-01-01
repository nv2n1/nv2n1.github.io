---
title: "ddupdate(8)"
name: "ddupdate"
section: "8"
letter: "d"
url: "/docs/linux/man/8-ddupdate/"
description: "ddupdate – Update DNS data for dynamic IP addresses"
---

<p><b>ddupdate</b> - Update DNS data for dynamic IP addresses</p> <h2>SYNOPSIS</h2>
<pre><code>ddupdate [options]</code></pre><h2>DESCRIPTION</h2>
<p>A tool to update dynamic IP addresses typically obtained using DHCP with dynamic DNS service providers such as changeip.com, duckdns.org or no-ip.com. It makes it possible to access a machine with a fixed name like myhost.duckdns.org even if the ip address changes.</p>
<p>The tool has a plugin structure with plugins for obtaining the actual address (typically hardware-dependent) and to update it (service dependent).</p>
<p>The normal usecase is to specify all commandline options in the config file. However, all options in this file could be overridden by actual command line options e. g., while testing.</p>
<p>Using service providers and possibly also firewalls requires use of username/password credentials. For these, either the <a href="/docs/linux/man/5-netrc/">netrc</a>(5) or the system keyring is used.</p>
<p><b>ddupdate</b> is distributed with systemd support to run at regular intervals, and with NetworkManager templates to run when interfaces goes up or down. It fully supports ipv6 addresses and also using proxies (see ENVIRONMENT).</p> <h2>OPTIONS</h2>
<p>Options for normal operation, typically defined in config file:</p>

<dl> 
<dt><b>-H, --hostname</b> &lt;<i>hostname</i>&gt;</dt> 
<dd>Hostname to update, typically fully qualified. Defaults to the not really usable host.nowhere.net  </dd> 
<dt><b>-s, --service-plugin</b> &lt;<i>plugin</i>&gt;</dt> 
<dd>Plugin used to update the dns data for the address obtained from the address-plugin. Defaults to dry-run, which just prints the address. Use <i>--list-services</i> to list available plugins.  </dd> 
<dt><b>-a, --address-plugin</b> &lt;<i>plugin</i>&gt;</dt> 
<dd>Plugin used to obtain the actual ip address. Defaults to default-if, which localizes the default interface using /usr/sbin/ip and uses it's primary address. Use <i>--list-addressers</i> to list available plugins.  </dd> 
<dt><b>-C, --auth-plugin &lt;</b><i>plugin</i>&gt;</dt> 
<dd>Plugin providing authentication credentials, either <i>netrc</i> or <i>keyring</i>  </dd> 
<dt><b>-v, --ip-version</b> &lt;<i>v4</i>|<i>v6</i>|<i>all</i>&gt;</dt> 
<dd>The kind of ip addresses to register. The addresses obtained by the address-plugin could be either v6, v4 or both. However, the actual addresses sent to the service plugin is filtered using this option so for example an unused ipv6 address not becomes an official address to the host. Defaults to <i>v4</i>.  </dd> 
<dt><b>-L, --loglevel</b> [<i>level</i>]</dt> 
<dd>Determine the amount of logging information. <i>level</i> is a symbolic syslog level: <i>error</i>,<i>warning, </i><i>info</i>, or <i>debug</i>. It defaults to <i>warning</i>.  </dd> 
<dt><b>-o, --service-option</b> &lt;<i>plugin option</i>&gt;</dt> 
<dd>Option interpreted by service plugin, documented in <i>--help &lt;plugin&gt;</i>. May be given multiple times as required. Any option on the command line will clear the list of options as of the config file. See PLUGIN OPTIONS.  </dd> 
<dt><b>-O, --address-option</b> &lt;<i>plugin option</i>&gt;</dt> 
<dd>Option interpreted by address-plugin. See <i>--service-option</i> and PLUGIN OPTIONS.  </dd>
</dl>
<p>Other options:</p>

<dl> 
<dt><b>-c, --config-file</b> &lt;<i>path</i>&gt;</dt> 
<dd>File containing default values for all command line options. The path must be absolute. An example file is distributed with the sources. See [FILES] below.  </dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force <b>ddupdate</b> to run even if the cached value is still valid.  </dd> 
<dt><b>-e, --execute-section &lt;section&gt;</b></dt> 
<dd>Only run the given section in configuration file. Use <i>--list-sections</i> to list available sections.  </dd> 
<dt><b>-h, --help [plugin] </b></dt> 
<dd>Print help. If given a plugin argument, prints help for this plugin.  </dd> 
<dt><b>-S, --list-services</b></dt> 
<dd>List service provider plugins.  </dd> 
<dt><b>-A, --list-addressers</b></dt> 
<dd>List plugins providing one or more ip addresses  </dd> 
<dt><b>-P, --list-auth-plugins</b></dt> 
<dd>List plugins for storing credentials like <i>netrc</i> and <i>keyring</i>.  </dd> 
<dt><b>-E, --list-sections</b></dt> 
<dd>List available sections in configuration file.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print <b>ddupdate</b> version.  </dd>
</dl> <h2>PLUGIN OPTIONS</h2>
<p>The plugin options are generally just handed to the plugins without any further interpretation. An option is either a single keyword or a <i>key=value</i> string. No whitespace is allowed in <i>key</i> or <i>value</i>.</p>
 <h2>PLUGIN LOADING</h2>
<p><b>ddupdate</b> looks for a directory named <i>plugins</i> and tries to load plugins from all files in this directory. The search for <i>plugins</i> is done, in descending priority:</p>
<ul> <li>The directory <i>plugins</i> in the same directory as the main.py module. This is the development case, and the highest priority.</li> <li>User plugins are searched in <i>~/.local/share/ddupdate/plugins</i>. Setting the XDG_DATA_HOME environment relocates this to <i>$XDG_DATA_HOME/ddupdate/plugins</i></li> <li>The directories listed in the XDG_DATA_DIRS environment variable, by default <i>/usr/local/share:/usr/share</i>, are searched for <i>ddupdate/plugins</i>.  </li>
</ul> <h2>EXAMPLES</h2>
<p>Please note that the command line options are normally stored in <i>~/.config/ddupdate.conf</i>, allowing an invocation without command line options.</p>
<p>Update on dyndns.com using the external address as seen from the internet, displaying the address used:</p>

<pre>	ddupdate -a default-web-ip -s dtdns.com -H myhost.dyndns.org -l info</pre>
<p>Make a debug run without actually updating, displaying the address on the local, default interface:</p>

<pre>	ddupdate -a default-if -s dry-run --loglevel info -H host.dyndns.org</pre>
 <h2>ENVIRONMENT</h2>
<p><b>ddupdate</b> respects the data paths defined by freedesktop.org.</p>

<dl> 
<dt><b>XDG_CACHE_HOME</b></dt> 
<dd>Locates the cached addresses files. See FILES.  </dd> 
<dt><b>XDG_DATA_HOME</b></dt> 
<dd>Locates user plugins. See PLUGIN LOADING.  </dd> 
<dt><b>XDG_DATA_DIRS</b></dt> 
<dd>Involved in system plugins, see PLUGIN LOADING.  </dd> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>User configuration file parent directory location, defaults to <i>~/.config</i>.</dd>
</dl>
<p><b>ddupdate</b> also accepts the standard proxy environment:</p>

<dl> 
<dt><b>http_proxy, https_proxy</b></dt> 
<dd>URL to used proxies for http and https connections. The systemd service files distributed has provisions to define these as required.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.netrc</b></dt> 
<dd>When configured with the <i>netrc</i> authentication backend, this file is used to store username and password for logging in to service providers. See <a href="/docs/linux/man/5-netrc/">netrc</a>(5) for the format used. The file must have restricted permissions like 600 to be accepted.</dd> 
<dt><b>/etc/netrc</b></dt> 
<dd>Fallback location for credentials when <i>~/.netrc</i> is not found. The use of this file is deprecated.</dd> 
<dt><b>~/.config/ddupdate.conf</b></dt> 
<dd>Default config file location. If defined, the XDG_CONFIG_HOME variable relocates this to <i>$XDG_CONFIG_HOME/ddupdate.conf</i>.</dd> 
<dt><b>/etc/ddupdate.conf</b></dt> 
<dd>Fallback configuration file location.</dd> 
<dt><b>/usr/share/ddupdate/plugins</b></dt> 
<dd>Default directory for upstream plugins, see PLUGIN LOADING.</dd> 
<dt><b>/usr/local/share/ddupdate/plugins</b></dt> 
<dd>Default directory for site plugins, see PLUGIN LOADING.</dd> 
<dt><b>~/.local/share/ddupdate/plugins</b></dt> 
<dd>Default directory for user plugins, see PLUGIN LOADING.</dd> 
<dt><b>~/.cache/ddupdate/*</b></dt> 
<dd>Cached address from last update with an actual change, one for each update service. Setting the XDG_CACHE_HOME environment variable relocates these files to $XDG_CACHE_HOME/ddupdate/*.  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/5-ddupdate-conf/">ddupdate.conf</a>(5)</b></dt> 
<dd>Configuration file</dd> 
<dt><b><a href="/docs/linux/man/8-ddupdate-config/">ddupdate-config</a>(8)</b></dt> 
<dd>Configuration tool</dd> 
<dt><b><a href="/docs/linux/man/5-netrc/">netrc</a>(5)</b></dt> 
<dd>Authentication tokens file, originally used by <a href="/docs/linux/man/1-ftp/">ftp</a>(1), used by the netrc authentication backend.</dd> 
<dt><b>https://pypi.org/project/keyring/</b></dt> 
<dd>Interface for the keyring authentication backend</dd> 
<dt><b>https://github.com/leamas/ddupdate</b></dt> 
<dd>Project homesite and README  </dd>
</dl>
