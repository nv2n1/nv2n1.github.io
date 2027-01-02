---
title: "privatebin.conf(5)"
name: "privatebin-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-privatebin-conf/"
description: "privatebin.conf – privatebin CLI configuration file."
---

<p><b>privatebin.conf</b> – privatebin CLI configuration file.</p> <h2>DESCRIPTION</h2>
<p>The privatebin(1) command line interface create paste to an PrivateBin instance configured in the <b>config.json</b>.</p> <h2>FORMAT</h2> <h3>Top level object keys:</h3>
<dl> 
<dt><b>open-discussion</b> <i>bool</i> (default: false)</dt> 
<dd>The default value of open discussion for a paste.</dd> 
<dt><b>burn-after-reading</b> <i>bool</i> (default: false)</dt> 
<dd>The default value of burn after reading for a paste.</dd> 
<dt><b>formatter</b> <i>string</i> (default: “plaintext”)</dt> 
<dd>The default formatter for a paste.</dd> 
<dt><b>expire</b> <i>string</i> (default: “1day”)</dt> 
<dd>The default time to live for a paste.</dd> 
<dt><b>gzip</b> <i>bool</i> (default: false)</dt> 
<dd>Enable GZip the paste data.</dd> 
<dt><b>skip-tls-verify</b> <i>bool</i> (default: false)</dt> 
<dd>Skip TLS certificate verification when connecting to the privatebin instance.</dd> 
<dt><b>proxy</b> <i>string</i></dt> 
<dd>Proxy URL to use for all requests. Supports HTTP, HTTPS, and SOCKS5 schemes (e.g. “socks5://127.0.0.1:9050” for TOR). When set, overrides the <b>HTTP_PROXY</b>, <b>HTTPS_PROXY</b>, and <b>ALL_PROXY</b> environment variables. Can be overridden per-bin or by the <b>--proxy</b> CLI flag.</dd> 
<dt><b>extra-header-fields</b> <i>object&lt;string, string&gt;</i></dt> 
<dd>The extra HTTP header fields to include in the request sent.</dd> 
<dt><b>bin</b> <i>array&lt;bin&gt;</i></dt> 
<dd>The list of bin instances.</dd>
</dl> <h3>The bin object format:</h3>
<dl> 
<dt><b>name</b> <i>string</i></dt> 
<dd>The name of the bin instance.</dd> 
<dt><b>host</b> <i>string</i></dt> 
<dd>The url of the bin instance.</dd> 
<dt><b>auth</b> <i>auth</i></dt> 
<dd>The basic auth configuration of the bin instance.</dd> 
<dt><b>expire</b> <i>string</i></dt> 
<dd>The default time to live for a paste.</dd> 
<dt><b>open-discussion</b> <i>bool</i></dt> 
<dd>The default value of open discussion for a paste.</dd> 
<dt><b>burn-after-reading</b> <i>bool</i></dt> 
<dd>The default value of burn after reading for a paste.</dd> 
<dt><b>formatter</b> <i>string</i></dt> 
<dd>The formatter for the paste.</dd> 
<dt><b>gzip</b> <i>bool</i></dt> 
<dd>GZip the paste data.</dd> 
<dt><b>skip-tls-verify</b> <i>bool</i></dt> 
<dd>Skip TLS certificate verification when connecting to the privatebin instance.</dd> 
<dt><b>proxy</b> <i>string</i></dt> 
<dd>Proxy URL to use for requests to this bin instance. Supports HTTP, HTTPS, and SOCKS5 schemes. Overrides the top-level <b>proxy</b> value and the proxy environment variables. Can be overridden by the <b>--proxy</b> CLI flag.</dd> 
<dt><b>extra-header-fields</b> <i>object&lt;string, string&gt;</i></dt> 
<dd>The extra HTTP header fields to include in the request sent.</dd>
</dl> <h3>The auth object format:</h3>
<dl> 
<dt><b>username</b> <i>string</i></dt> 
<dd>The basic auth username.</dd> 
<dt><b>password</b> <i>string</i></dt> 
<dd>The basic auth password.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Minimal privatebin configuration file:</p>
<dl> 
 
<dd> <pre>{
    &quot;bin&quot;: [
        {
            &quot;name&quot;: &quot;&quot;, // default
            &quot;host&quot;: &quot;https://privatebin.net&quot;
        }
    ]
}
    </pre> </dd>
</dl>
<p>A bit more complete configuration file:</p>
<dl> 
 
<dd> <pre>{
    &quot;bin&quot;: [
        {
            &quot;name&quot;: &quot;example&quot;,
            &quot;host&quot;: &quot;bin.example.com&quot;,
            &quot;auth&quot;: {
                &quot;username&quot;: &quot;john.doe&quot;,
                &quot;password&quot;: &quot;s$cr$t&quot;
            },
            &quot;formatter&quot;: &quot;markdown&quot;,
            &quot;burn-after-reading&quot;: false
        },
        {
            &quot;name&quot;: &quot;&quot;,
            &quot;host&quot;: &quot;https://privatebin.net&quot;
            &quot;extra-header-fields&quot;: {
                &quot;Foo&quot;: &quot;Bar&quot;,
            },
        },
    ],
    &quot;burn-after-reading&quot;: true
}
    </pre> </dd>
</dl>
<p>Configuration using a SOCKS5 proxy (e.g. TOR):</p>
<dl> 
 
<dd> <pre>{
    &quot;proxy&quot;: &quot;socks5://127.0.0.1:9050&quot;,
    &quot;bin&quot;: [
        {
            &quot;name&quot;: &quot;&quot;,
            &quot;host&quot;: &quot;https://privatebin.net&quot;
        }
    ]
}
    </pre> </dd>
</dl> <h2>FILES</h2>
<p>The CLI searches for the configuration file in the following locations, in order, and uses the first one found:</p>
<dl> 
<dt>1.</dt> 
<dd><i>$HOME/.config/privatebin/config.json</i></dd> 
<dt>2.</dt> 
<dd><i>$XDG_CONFIG_HOME/privatebin/config.json</i> (if <b>XDG_CONFIG_HOME</b> is set)</dd> 
<dt>3.</dt> 
<dd>The platform-native user configuration directory (as returned by Go’s <b>os.UserConfigDir</b>): <i></i>H<i></i>O<i></i>M<i></i>E<i>/.</i>c<i></i>o<i></i>n<i></i>f<i></i>i<i></i>g<i> * </i>o<i></i>n<i></i>L<i></i>i<i></i>n<i></i>u<i></i>x<i>, *HOME/Library/Application</i> <i>Support</i> on macOS, <i>%AppData%</i> on Windows</dd> 
<dt>4.</dt> 
<dd>Each directory in <b>$XDG_CONFIG_DIRS</b> (defaults to <i>/etc/xdg</i>)</dd>
</dl>
<p>Duplicate paths are skipped. When no <b>--config</b> flag is provided and no file is found, the CLI falls back to sensible defaults (expire: 1day, formatter: plaintext, gzip: enabled). The <b>privatebin init</b> command writes to the first candidate path by default.</p> <h2>AUTHORS</h2>
<p>Bryan Frimin.</p>
