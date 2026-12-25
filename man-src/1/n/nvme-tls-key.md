---
title: "nvme-tls-key(1)"
name: "nvme-tls-key"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-tls-key/"
description: "nvme-tls-key – Manage NVMe TLS PSKs"
---

<p>nvme-tls-key – Manage NVMe TLS PSKs</p> <h2>SYNOPSIS</h2>
<pre><code>nvme tls-key [--keyring=&lt;name&gt; | -k &lt;name&gt;]
                        [--keytype=&lt;type&gt; | -t &lt;type&gt;]
                        [--keyfile=&lt;file&gt; | -f &lt;file&gt;]
                        [--import | -i] [--export | -e]
                        [--revoke=&lt;description&gt;| -r &lt;description&gt;]
                        [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Import, export or remove NVMe TLS pre-shared keys (PSKs) from the system keystore. When the <i>--export</i> option is given, all NVMe TLS PSKs are exported in the form</p>
<p>&lt;descriptions&gt; &lt;psk&gt;</p>
<p>where <i>&lt;description&gt;</i> is the key description from the exported key and <i>&lt;psk&gt;</i> is the key data in PSK interchange format <i>NVMeTLSkey-1:01:&lt;base64 encoded data&gt;:</i>. Each key is exported in a single line. When the <i>--import</i> option is given key data is read in the same format and imported into the kernel keystore.</p> <h2>OPTIONS</h2>
<p>-k &lt;name&gt;, --keyring=&lt;name&gt;</p>
<p>Name of the keyring into which the <i>retained</i> TLS key should be stored. Default is <i>.nvme</i>.</p>
<p>-t &lt;type&gt;, --keytype=&lt;type&gt;</p>
<p>Type of the key for resulting TLS key. Default is <i>psk</i>.</p>
<p>-f &lt;file&gt;, --keyfile=&lt;file&gt;</p>
<p>File to read the keys from or write the keys to instead of stdin / stdout.</p>
<p>-i, --import</p>
<p>Read the key data from the file specified by <i>--keyfile</i> or stdin if not present.</p>
<p>-e, --export</p>
<p>Write the key data to the file specified by <i>--keyfile</i> or stdout if not present.</p>
<p>-r &lt;description&gt;, --revoke=&lt;description&gt;</p>
<p>Revoke a key from a keyring.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Create a new TLS key and insert it directly into the .nvme keyring:</p> <pre># nvme gen-tls-key -i -n hostnqn0 -c subsys0
NVMeTLSkey-1:01:/b9tVz2OXJVISnoFgrPAygyS86XYJWkAapQeULns6PMpM8wv:
Inserted TLS key 26b3260e</pre> 
<p>•Export previously created key from the kernel keyring and store it into a file</p> <pre># nvme tls-key -e -f nvme-tls-keys.txt</pre> 
<p>•Export/list all keys from the .nvme keyring using nvme and keyctl</p> <pre># nvme tls-key --export
NVMe0R01 hostnqn0 subsys0 NVMeTLSkey-1:01:/b9tVz2OXJVISnoFgrPAygyS86XYJWkAapQeULns6PMpM8wv:
# keyctl show
Session Keyring
 573249525 --alswrv      0     0  keyring: _ses
 353599402 --alswrv      0 65534   \_ keyring: _uid.0
 475911922 ---lswrv      0     0   \_ keyring: .nvme
 649274894 --als-rv      0     0       \_ psk: NVMe0R01 hostnqn0 subsys0</pre> 
<p>•Revoke a key using the description and verifying with keyctl the operation</p> <pre># nvme tls-key --revoke=&quot;NVMe0R01 hostnqn0 subsys0&quot;
# keyctl show
Session Keyring
 573249525 --alswrv      0     0  keyring: _ses
 353599402 --alswrv      0 65534   \_ keyring: _uid.0
 475911922 ---lswrv      0     0   \_ keyring: .nvme
649274894: key inaccessible (Key has been revoked)</pre> 
<p>•Import back previously generated key from file and verify with keyctl</p> <pre># nvme tls-key --import -f nvme-tls-keys.txt
# keyctl show
Session Keyring
 573249525 --alswrv      0     0  keyring: _ses
 353599402 --alswrv      0 65534   \_ keyring: _uid.0
 475911922 ---lswrv      0     0   \_ keyring: .nvme
 734343968 --als-rv      0     0       \_ psk: NVMe0R01 hostnqn0 subsys0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
