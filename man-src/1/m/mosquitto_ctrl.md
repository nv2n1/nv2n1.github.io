---
title: "mosquitto_ctrl(1)"
name: "mosquitto_ctrl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_ctrl/"
description: "mosquitto_ctrl – a tool for initialising/configuring a Mosquitto broker instance"
---

<p>mosquitto_ctrl – a tool for initialising/configuring a Mosquitto broker instance</p> <h2>SYNOPSIS</h2>
<p>mosquitto_ctrl [options | -o config-file] module-name module-command [command-options]</p><p>options: [auth-options] [connection-options] [mqtt-options] [output-options] [tls-certificate-options | tls-psk-options]</p><p>auth-options: [-u username] [-P password]</p><p>connection-options: {[-h hostname] [--unix socket path] [-p port-number] | -L URL} [-A bind-address] [--proxy socks-url]</p><p>mqtt-options: [-c] [-i client-id] [-q message-QoS] [-V protocol-version]</p><p>output-options: [-d] [--quiet]</p><p>tls-certificate-options: [--no-tls] {--cafile file | --capath dir} [--tls-use-os-certs] [--cert file] [--key file] [--ciphers ciphers] [--insecure] [--tls-alpn protocol] [--tls-keylog file] [--tls-version version] [--tls-engine engine] [--keyform {pem | engine}] [--tls-engine-kpass-sha1 kpass-sha1]</p><p>tls-psk-options: --psk hex-key --psk-identity identity [--ciphers ciphers] [--tls-version version]</p><pre><code>mosquitto_ctrl [connection-options] (interactive shell mode)</code></pre><p>mosquitto_ctrl [--help]</p><h2>DESCRIPTION</h2>
<p><b>mosquitto_ctrl</b> is a tool for helping configure a Mosquitto broker instance.</p>
<p>It can be run primarily as a straightforward command line tool, as described here, or as an interactive shell as described in <b>mosquitto_ctrl_shell</b>(1). The interactive shell makes most operations very straightforward and is recommended for ease of use.</p> <h2>ENCRYPTED CONNECTIONS</h2>
<p><b>mosquitto_ctrl</b> supports TLS encrypted connections. It is strongly recommended that you use an encrypted connection for all remote use of mosquitto_ctrl.</p>
<p>To enable TLS connections when using x509 certificates, one of either <b>--cafile</b> or <b>--capath</b> must be provided as an option.</p>
<p>To enable TLS connections when using TLS-PSK, you must use the <b>--psk</b> and the <b>--psk-identity</b> options.</p> <h2>MODULES</h2>
<p><b>Dynamic security</b></p>
<p>Authentication, and role based access control with users and groups. Uses the <b>dynsec</b> module name. See: <b>mosquitto_ctrl_dynsec</b>(1)</p>
<p><b>External modules</b></p>
<p><b>mosquitto_ctrl</b> has the ability to load external modules in the form of shared libraries. For example using the module name <b>example</b> will try to load the external module <b>mosquitto_ctrl_example.so</b> or <b>mosquitto_ctrl_example.dll</b>, depending on platform. This allows new functionality to be added to Mosquitto by combining a plugin and mosquitto_ctrl module, without having to recompile any Mosquitto source code.</p> <h2>CONNECTION OPTIONS</h2>
<p>The options below may be given on the command line, but may also be placed in a config file located at <b>$XDG_CONFIG_HOME/mosquitto_ctrl</b> or <b>$HOME/.config/mosquitto_ctrl</b>.</p>
<p>The config file may be specified manually with the <b>-o </b><b></b><i>config-file</i> option.</p>
<p>The config file should have one pair of <b>-option </b><b></b><i>value</i> per line. The values in the config file will be used as defaults and can be overridden by using the command line. The exceptions to this are the message type options, of which only one can be specified. Note also that currently some options cannot be negated, e.g. <b>-S</b>. Config file lines that have a <b>#</b> as the first character are treated as comments and not processed any further.</p>
<p><b>-A</b></p>
<p>Bind the outgoing connection to a local ip address/hostname. Use this argument if you need to restrict network communication to a particular interface.</p>
<p><b>--cafile</b></p>
<p>Define the path to a file containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>See also <b>--capath</b></p> <p><b>--capath</b></p>
<p>Define the path to a directory containing PEM encoded CA certificates that are trusted. Used to enable SSL communication.</p><p>For <b>--capath</b> to work correctly, the certificate files must have &quot;.crt&quot; as the file ending and you must run &quot;openssl rehash &lt;path to capath&gt;&quot; each time you add/remove a certificate.</p>
<p>See also <b>--cafile</b></p> <p><b>--cert</b></p>
<p>Define the path to a file containing a PEM encoded certificate for this client, if required by the server.</p><p>See also <b>--key</b> and the Encrypted Connections section.</p> <p><b>--ciphers</b></p>
<p>An openssl compatible list of TLS ciphers to support in the client. See <b>ciphers</b>(1) for more information.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug messages.</p>
<p><b>-D</b>, <b>--property</b></p>
<p>Set MQTT v5 properties for with this client. If you use this option, the client will be set to be an MQTT v5 client. This option has two forms:</p><p><b>-D command identifier value</b></p>
<p><b>-D command identifier name value</b></p>
<p><b>command</b> is the MQTT command/packet identifier and can be one of CONNECT, PUBLISH, PUBACK, PUBREC, PUBCOMP, SUBSCRIBE, UNSUBSCRIBE, DISCONNECT, AUTH, or WILL. The properties available for each command are listed in the Properties section.</p>
<p><b>identifier</b> is the name of the property to add. This is as described in the specification, but with '-' as a word separator. For example: <b>payload-format-indicator</b>. More details are in the Properties section.</p>
<p><b>value</b> is the value of the property to add, with a data type that is property specific.</p>
<p><b>name</b> is only used for the <b>user-property</b> property as the first of the two strings in the string pair. In that case, <b>value</b> is the second of the strings in the pair.</p> <p><b>--help</b></p>
<p>Display usage information.</p>
<p><b>-h</b>, <b>--host</b></p>
<p>Specify the host to connect to. Defaults to localhost.</p>
<p><b>-i</b>, <b>--id</b></p>
<p>The id to use for this client. If not given, a client id will be generated depending on the MQTT version being used. For v3.1.1/v3.1, the client generates a client id in the format <b>mosq-XXXXXXXXXXXXXXXXXX</b>, where the <b>X</b> are replaced with random alphanumeric characters. For v5.0, the client sends a zero length client id, and the server will generate a client id for the client.</p>
<p><b>--insecure</b></p>
<p>When using certificate based encryption, this option disables verification of the server hostname in the server certificate. This can be useful when testing initial server configurations but makes it possible for a malicious third party to impersonate your server through DNS spoofing, for example. Use this option in testing only. If you need to resort to using this option in a production environment, your setup is at fault and there is no point using encryption.</p>
<p><b>--key</b></p>
<p>Define the path to a file containing a PEM encoded private key for this client, carrying out mutual TLS with the server.</p><p>See also <b>--cert</b> and the Encrypted Connections section.</p> <p><b>--keyform</b></p>
<p>Specifies the type of private key in use when making TLS connections.. This can be &quot;pem&quot; or &quot;engine&quot;. This parameter is useful when a TPM module is being used and the private key has been created with it. Defaults to &quot;pem&quot;, which means normal private key files are used.</p><p>See also <b>--tls-engine</b>.</p> <p><b>-L</b>, <b>--url</b></p>
<p>Specify specify user, password, hostname, port and topic at once as a URL. The URL must be in the form: mqtt(s)://[username[:password]@]host[:port]/topic or ws(s)://[username[:password]@]host[:port]/path</p><p>Depending on the scheme, the port will default to different values. mqtt:// - 1883, mqtts:// - 8883, ws:// - 80, wss:// - 443.</p> <p><b>--nodelay</b></p>
<p>Disable Nagle's algorithm for the socket. This means that latency of sent messages is reduced, which is particularly noticeable for small, reasonably infrequent messages. Using this option may result in more packets being sent than would normally be necessary.</p>
<p><b>-o</b> <i>config-file</i></p>
<p>Provide a path to a config file to load options from. The config file should have one pair of <b>-option </b><b></b><i>value</i> per line. The values in the config file will be used as defaults and can be overridden by using the command line. The exceptions to this are the message type options, of which only one can be specified. Note also that currently some options cannot be negated, e.g. <b>-S</b>. Config file lines that have a <b>#</b> as the first character are treated as comments and not processed any further.</p>
<p><b>-p</b>, <b>--port</b></p>
<p>Connect to the port specified. If not given, the default of 1883 for plain MQTT or 8883 for MQTT over TLS will be used.</p>
<p><b>-P</b>, <b>--pw</b></p>
<p>Provide a password to be used for authenticating with the broker. Using this argument without also specifying a username is invalid when using MQTT v3.1 or v3.1.1.</p><p>See also the <b>--username</b> option.</p> <p><b>--proxy</b></p>
<p>Specify a SOCKS5 proxy to connect through. &quot;None&quot; and &quot;username&quot; authentication types are supported. The <b>socks-url</b> must be of the form <b>socks5h://[username[:password]@]host[:port]</b>. The protocol prefix <b>socks5h</b> means that hostnames are resolved by the proxy. The symbols %25, %3A and %40 are URL decoded into %, : and @ respectively, if present in the username or password.</p><p>If username is not given, then no authentication is attempted. If the port is not given, then the default of 1080 is used.</p>
<p>If the host is given as an IPv6 address, it must be enclosed in square brackets, e.g. <b>socks5h://[::1]:1080</b>. Note that square brackets have special meaning in some shells, so the proxy url may need quoting in double or single quotes.</p>
<p>More SOCKS versions may be available in the future, depending on demand, and will use different protocol prefixes as described in <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1).</p> <p><b>--psk</b></p>
<p>Provide the hexadecimal (no leading 0x) pre-shared-key matching the one used on the broker to use TLS-PSK encryption support. <b>--psk-identity</b> must also be provided to enable TLS-PSK.</p>
<p><b>--psk-identity</b></p>
<p>The client identity to use with TLS-PSK support. This may be used instead of a username if the broker is configured to do so.</p>
<p><b>-q</b>, <b>--qos</b></p>
<p>Specify the quality of service to use for messages, from 0, 1 and 2. Defaults to 1.</p>
<p><b>--quiet</b></p>
<p>If this argument is given, no runtime errors will be printed. This excludes any error messages given in case of invalid user input (e.g. using <b>--port</b> without a port).</p>
<p><b>--tls-alpn</b></p>
<p>Provide a protocol to use when connecting to a broker that has multiple protocols available on a single port, e.g. MQTT and WebSockets.</p>
<p><b>--tls-engine</b></p>
<p>A valid openssl engine id. These can be listed with the <b>openssl engine</b> command.</p><p>See also <b>--keyform</b>.</p> <p><b>--tls-engine-kpass-sha1</b></p>
<p>SHA1 of the private key password when using an TLS engine. Some TLS engines such as the TPM engine may require the use of a password in order to be accessed. This option allows a hex encoded SHA1 hash of the password to the engine directly, instead of the user being prompted for the password.</p><p>See also <b>--tls-engine</b>.</p> <p><b>--tls-use-os-certs</b></p>
<p>If used, this will load and trust the OS provided CA certificates. This can be used in conjunction with <b>--cafile</b> and <b>--capath</b> and can be used on its own to enable TLS mode. This will be set by default if <b>-L mqtts://...</b> is used, or if port is 8883 and no other certificate options are used.</p>
<p><b>--tls-version</b></p>
<p>Choose which TLS protocol version to use when communicating with the broker. Valid options are <b>tlsv1.3</b> and <b>tlsv1.2</b>. The default value is <b>tlsv1.2</b>. Must match the protocol version used by the broker.</p>
<p><b>-u</b>, <b>--username</b></p>
<p>Provide a username to be used for authenticating with the broker.</p><p>See also the <b>--pw</b> argument.</p> <p><b>--unix</b></p>
<p>Connect to a broker through a local unix domain socket instead of a TCP socket. This is a replacement for <b>-h</b> and <b>-L</b>. For example: <b>mosquitto_ctrl --unix /tmp/mosquitto.sock ...</b></p><p>See the <b>socket_domain</b> option in <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5) to configure Mosquitto to listen on a unix socket.</p> <p><b>-V</b>, <b>--protocol-version</b></p>
<p>Specify which version of the MQTT protocol should be used when connecting to the remote broker. Can be <b>5</b>, <b>311</b>, <b>31</b>, or the more verbose <b>mqttv5</b>, <b>mqttv311</b>, or <b>mqttv31</b>. Defaults to <b>311</b>.</p> <h2>PROPERTIES</h2>
<p>The <b>-D</b> / <b>--property</b> option allows adding properties to different stages of the mosquitto_ctrl run. The properties supported for each command are as follows:</p> <h3>Connect</h3>
<p>•<b>authentication-data</b> (binary data - note treated as a string)</p>

<p>•<b>authentication-method</b> (UTF-8 string pair)</p>

<p>•<b>maximum-packet-size</b> (32-bit unsigned integer)</p>

<p>•<b>receive-maximum</b> (16-bit unsigned integer)</p>

<p>•<b>request-problem-information</b> (8-bit unsigned integer)</p>

<p>•<b>request-response-information</b> (8-bit unsigned integer)</p>

<p>•<b>session-expiry-interval</b> (32-bit unsigned integer, note use <b>-x</b> instead)</p>

<p>•<b>topic-alias-maximum</b> (16-bit unsigned integer)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Publish</h3>
<p>•<b>content-type</b> (UTF-8 string)</p>

<p>•<b>correlation-data</b> (binary data - note treated as a string)</p>

<p>•<b>message-expiry-interval</b> (32-bit unsigned integer)</p>

<p>•<b>payload-format-indicator</b> (8-bit unsigned integer)</p>

<p>•<b>response-topic</b> (UTF-8 string)</p>

<p>•<b>topic-alias</b> (16-bit unsigned integer)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Disconnect</h3>
<p>•<b>session-expiry-interval</b> (32-bit unsigned integer)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p> <h3>Will properties</h3>
<p>•<b>content-type</b> (UTF-8 string)</p>

<p>•<b>correlation-data</b> (binary data - note treated as a string)</p>

<p>•<b>message-expiry-interval</b> (32-bit unsigned integer)</p>

<p>•<b>payload-format-indicator</b> (8-bit unsigned integer)</p>

<p>•<b>response-topic</b> (UTF-8 string)</p>

<p>•<b>user-property</b> (UTF-8 string pair)</p>

<p>•<b>will-delay-interval</b> (32-bit unsigned integer)</p> <h2>EXIT STATUS</h2>
<p>Zero on success, or non-zero on error. If the connection is refused by the broker at the MQTT level, then the exit code is the CONNACK reason code. If another error occurs, the exit code is a libmosquitto return value.</p>
<p>MQTT v3.1.1 CONNACK codes:</p>

<p>•<b>0</b> Success</p>

<p>•<b>1</b> Connection refused: Bad protocol version</p>

<p>•<b>2</b> Connection refused: Identifier rejected</p>

<p>•<b>3</b> Connection refused: Server unavailable</p>

<p>•<b>4</b> Connection refused: Bad username/password</p>

<p>•<b>5</b> Connection refused: Not authorized</p>
<p>MQTT v5 CONNACK codes:</p>

<p>•<b>0</b> Success</p>

<p>•<b>128</b> Unspecified error</p>

<p>•<b>129</b> Malformed packet</p>

<p>•<b>130</b> Protocol error</p>

<p>•<b>131</b> Implementation specific error</p>

<p>•<b>132</b> Unsupported protocol version</p>

<p>•<b>133</b> Client ID not valid</p>

<p>•<b>134</b> Bad username or password</p>

<p>•<b>135</b> Not authorized</p>

<p>•<b>136</b> Server unavailable</p>

<p>•<b>137</b> Server busy</p>

<p>•<b>138</b> Banned</p>

<p>•<b>139</b> Server shutting down</p>

<p>•<b>140</b> Bad authentication method</p>

<p>•<b>141</b> Keep alive timeout</p>

<p>•<b>142</b> Session taken over</p>

<p>•<b>143</b> Topic filter invalid</p>

<p>•<b>144</b> Topic name invalid</p>

<p>•<b>147</b> Receive maximum exceeded</p>

<p>•<b>148</b> Topic alias invalid</p>

<p>•<b>149</b> Packet too large</p>

<p>•<b>148</b> Message rate too high</p>

<p>•<b>151</b> Quota exceeded</p>

<p>•<b>152</b> Administrative action</p>

<p>•<b>153</b> Payload format invalid</p>

<p>•<b>154</b> Retain not supported</p>

<p>•<b>155</b> QoS not supported</p>

<p>•<b>156</b> Use another server</p>

<p>•<b>157</b> Server moved</p>

<p>•<b>158</b> Shared subscriptions not supported</p>

<p>•<b>159</b> Connection rate exceeded</p>

<p>•<b>160</b> Maximum connect time</p>

<p>•<b>161</b> Subscription IDs not supported</p>

<p>•<b>162</b> Wildcard subscriptions not supported</p>
<p>Other codes:</p>

<p>•<b>27</b> Timed out waiting for message</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>MOSQUITTO_UNSAFE_ALLOW_SYMLINKS</b></p>
<p>By default, sensitive file with a path including a symbolic link will be refused to be loaded. Set this environment variable to any value to allow load files through symbolic links. Note that making use of this variable could expose you to symlink attacks and so it should only be used in cases where you are absolutely sure this is not a risk.</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7), <b>mosquitto_ctrl_shell</b>(1), <b>mosquitto_rr</b>(1), <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1), <b><a href="/docs/linux/man/1-mosquitto_sub/">mosquitto_sub</a></b>(1), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3), <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
