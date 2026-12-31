---

title: "ykclient(1)"
name: "ykclient"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykclient/"
description: "ykclient – YubiCloud One-Time-Password Validation Client"
---

<p>ykclient – YubiCloud One-Time-Password Validation Client</p> <h2>SYNOPSIS</h2>
<pre><code>ykclient [OPTION]... CLIENTID YUBIKEYOTP</code></pre><h2>DESCRIPTION</h2>
<p>Validate the YUBIKEYOTP one-time-password against the YubiCloud using CLIENTID as the client identifier.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this help screen</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information</dd> 
<dt><b>--url</b> URL</dt> 
<dd>Validation service URL, for example, &quot;http://api.yubico.com/wsapi/verify&quot;</dd> 
<dt><b>--ca</b> CADIR</dt> 
<dd>Path to directory containing Certificate Authoritity, e.g., &quot;/usr/local/etc/CERTS&quot;</dd> 
<dt><b>--cai</b> CAFILE</dt> 
<dd>Path to a file holding one or more certificated to verify the peer with</dd> 
<dt><b>--apikey</b> Key</dt> 
<dd>API key for HMAC validation of request/response</dd> 
<dt><b>--proxy</b> ip:port</dt> 
<dd>Connect to validation service through a proxy, e.g., &quot;socks5h://user:pass@127.0.0.1:1080&quot;</dd>
</dl>
<p>Exit status is 0 on success, 1 if there is a hard failure, 2 if the OTP was replayed, 3 for other soft OTP-related failures.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;https://github.com/Yubico/yubico-c-client&gt;.</p>
