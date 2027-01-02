---
title: "privatebin(1)"
name: "privatebin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-privatebin/"
description: "privatebin – manage privatebin pastes with simple shell command"
---

<p><b>privatebin</b> – manage privatebin pastes with simple shell command</p> <h2>SYNOPSIS</h2>
<p>privatebin [-h | --help] [-v | --version] [--bin=&lt;name&gt;]</p><p>[--config=&lt;filename&gt;] [--header=&lt;key=value&gt;]</p><p>[--output=&lt;format&gt;] [--proxy=&lt;url&gt;]</p><p>&lt;command&gt; [&lt;args&gt;]</p><h2>DESCRIPTION</h2>
<p>A minimalist, open source command line interface for <b>PrivateBin</b> instances.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>-v, –version</b></dt> 
<dd>Prints the privatebin cli version.</dd> 
<dt><b>-b, --bin</b> &lt;name&gt;</dt> 
<dd>The privatebin instance name.</dd> 
<dt><b>-c, --config</b> &lt;path&gt;</dt> 
<dd>The path of the configuration file. When not set, the CLI searches <i></i>H<i></i>O<i></i>M<i></i>E<i>/.</i>c<i></i>o<i></i>n<i></i>f<i></i>i<i></i>g<i>/</i>p<i></i>r<i></i>i<i></i>v<i></i>a<i></i>t<i></i>e<i></i>b<i></i>i<i></i>n<i>/</i>c<i></i>o<i></i>n<i></i>f<i></i>i<i></i>g<i>.</i>j<i></i>s<i></i>o<i></i>n<i>*, </i>t<i></i>h<i></i>e<i></i>n<i>*XDG_CONFIG_HOME/privatebin/config.json</i>, the platform-native user configuration directory, and finally the directories listed in <b>$XDG_CONFIG_DIRS</b> (see <b>privatebin.conf</b>(5) for details).</dd> 
<dt><b>-H, --header</b> &lt;key=value&gt;</dt> 
<dd>The extra HTTP header fields to include in the request sent.</dd> 
<dt><b>-o, --output</b> &lt;format&gt;</dt> 
<dd>The output format can be &quot;&quot; or &quot;json&quot; (default &quot;&quot;).</dd> 
<dt><b>--proxy</b> &lt;url&gt;</dt> 
<dd>Proxy URL to use for requests. Supports HTTP, HTTPS, and SOCKS5 schemes (e.g. socks5://127.0.0.1:9050 for TOR). This flag overrides the proxy value from the configuration file and the <b>HTTP_PROXY</b>, <b>HTTPS_PROXY</b>, and <b>ALL_PROXY</b> environment variables.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>privatebin-create(1)</b></dt> 
<dd>Create a paste</dd> 
<dt><b>privatebin-show(1)</b></dt> 
<dd>Show a paste</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>privatebin</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Create a paste on the default privatebin instance:</p>
<dl> 
 
<dd> <pre>$ cat example.txt | privatebin create
    </pre> </dd>
</dl>
<p>Create a paste through a SOCKS5 proxy (e.g. TOR):</p>
<dl> 
 
<dd> <pre>$ cat example.txt | privatebin --proxy socks5://127.0.0.1:9050 create
    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>User-specific configuration directory. When set, the CLI searches this directory for <i>privatebin/config.json</i> (after checking <i>$HOME/.config</i>). See <b>privatebin.conf</b>(5) for the full search order.</dd> 
<dt><b>XDG_CONFIG_DIRS</b></dt> 
<dd>Colon-separated list of system-wide configuration directories. Defaults to <i>/etc/xdg</i> when not set. Each directory is searched for <i>privatebin/config.json</i>.</dd> 
<dt><b>HTTP_PROXY</b>, <b>HTTPS_PROXY</b>, <b>ALL_PROXY</b></dt> 
<dd>When no <b>--proxy</b> flag is provided and no <b>proxy</b> configuration value is set, the standard proxy environment variables are honored.</dd> 
<dt><b>NO_PROXY</b></dt> 
<dd>A comma-separated list of host names or IP addresses for which the proxy should not be used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>privatebin.conf</b>(5)</p> <h2>AUTHORS</h2>
<p>Bryan Frimin.</p>
