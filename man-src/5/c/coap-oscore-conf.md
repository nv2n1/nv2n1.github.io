---
title: "coap-oscore-conf(5)"
name: "coap-oscore-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-coap-oscore-conf/"
description: "coap-oscore-conf – CoAP OSCORE configuration file format"
---

<p>coap-oscore-conf – CoAP OSCORE configuration file format</p> <h2>DESCRIPTION</h2>
<p>The OSCORE configuration file is read in when using the <i>*-E* oscore_conf_file</i> option for the <b>coap-client</b>(5) or <b>coap-server</b>(5) executables. This then allows a client or server to use OSCORE to protect the CoAP information between endpoints (RFC8613).</p>
<p>It is also read in and parsed by <b><a href="/docs/linux/man/3-coap_new_oscore_conf/">coap_new_oscore_conf</a></b>(3).</p>
<p>This configuration file can be a configuration held in memory, the formatting of the memory region is same as that for a file as if the file was mapped into memory. The <b><a href="/docs/linux/man/3-coap_new_oscore_conf/">coap_new_oscore_conf</a></b>(3) function uses the memory version of the file.</p>
<p>The configuration file comprises of a set of keywords, the value of the keyword encoding type and the keyword value, one per line, comma separated.</p>
<p>keyword,encoding,value</p>
<p>The keywords are case sensitive. If a line starts with a <b>#</b>, then it is treated as a comment line and so is ignored. Empty lines are also valid and ignored.</p>
<p>The possible encodings are:</p>
<p><b>ascii</b></p>
<p>The value is encoded as a binary representation of the ascii string. This string can optionally be enclosed in <i>&quot;</i>.</p>
<p><b>bool</b></p>
<p>The textual string is either true or false and is subsequently encoded as an integer number.</p>
<p><b>hex</b></p>
<p>The value is encoded as a binary representation of the hex string. This string can optionally be enclosed in <i>&quot;</i>.</p>
<p><b>integer</b></p>
<p>The value is encoded as an integer number.</p>
<p><b>text</b></p>
<p>The string value is mapped and then encoded as an integer number. This string can optionally be enclosed in <i>&quot;</i>. A subset of the Names from https://www.iana.org/assignments/cose/cose.xhtml#algorithms or https://www.iana.org/assignments/cose/cose.xhtml#elliptic-curves are supported.</p>
<p>The valid keywords are:</p>
<p><b>master_secret</b></p>
<p>(<b>hex</b> or <b>ascii</b>) (<b>Required</b>) (No default)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. Master Secret. Variable length. Must be the same for both client and server.</p> <p><b>master_salt</b></p>
<p>(<b>hex</b> or <b>ascii</b>) (<b>Optional</b>) (No default)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. Master Salt. Variable length. Must be the same for both client and server.</p> <p><b>id_context</b></p>
<p>(<b>hex</b> or <b>ascii</b>) (<b>Optional</b>) (No default)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. ID Context. Variable length. Must be the same for both client and server.</p> <p><b>sender_id</b></p>
<p>(<b>hex</b> or <b>ascii</b>) (<b>Required</b>) (No default)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. Sender ID. This is the local application ID. Maximum length is determined by the AEAD Algorithm (typically 7 bytes).</p> <p><b>recipient_id</b></p>
<p>(<b>hex</b> or <b>ascii</b>) (<b>Required</b> for client, else <b>Optional</b>) (No default)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. Recipient ID. This is the remote peer application ID. Maximum length is determined by the AEAD Algorithm (typically 7 bytes). For servers, there can be zero or more (unique) recipient_ids. Additional recipient_ids can be added programmatically to the OSCORE configuration - see <b><a href="/docs/linux/man/3-coap_new_oscore_recipient/">coap_new_oscore_recipient</a></b>(3). For clients, there should only be one recipient_id (only the first is used).</p> <p><b>replay_window</b></p>
<p>(<b>integer</b>) (<b>Optional</b>) (Default is 32)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. Recipient Replay Window (Server Only). Supported values are 1 - 63.</p> <p><b>aead_alg</b></p>
<p>(<b>integer</b> or <b>text</b>) (<b>Optional</b>) (Default is 10 or &quot;AES-CCM-16-64-128&quot;)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. AEAD Algorithm. Only the mandatory and a small subset of the algorithms are supported depending on the TLS library.</p> <p><b>hkdf_alg</b></p>
<p>(<b>integer</b> or <b>text</b>) (<b>Optional</b>) (Default is -10 or &quot;direct+HKDF-SHA-256&quot;)</p><p>&quot;RFC8613 Section 3.1. Security Context Definition&quot;. HDKF Algorithm. Only the mandatory and a small subset of the algorithms are supported depending on the TLS library.</p> <p><b>rfc8613_b_1_2</b></p>
<p>(<b>bool</b>) (<b>Optional</b>) (Default is true)</p><p>&quot;RFC8613 Appendix B.1.2. Replay Window&quot;. Enable server rebooting Replay Window.</p> <p><b>rfc8613_b_2</b></p>
<p>(<b>bool</b>) (<b>Optional</b>) (Default is false)</p><p>&quot;RFC8613 Appendix B.2. Security Context Derived Multiple Times&quot;. Enable Security Context protocol.</p> <p><b>ssn_freq</b></p>
<p>(<b>integer</b>) (<b>Optional</b>) (Default is 1)</p><p>&quot;RFC8613 Appendix B.1.1. Sender Sequence Number&quot;. Sender Sequence Number frequency non-volatile storage update rate. Has to be a positive number.</p> <p>Diagnostic testing options</p>
<p><b>break_sender_key</b></p>
<p>(<b>bool</b>) (<b>Optional</b>) (Default is false)</p><p>Enable random breaking of the derived sender key.</p> <p><b>break_recipient_key</b></p>
<p>(<b>bool</b>) (<b>Optional</b>) (Default is false)</p><p>Enable random breaking of the derived recipient key.</p> <h2>EXAMPLE SERVER OSCORE CONFIGURATION FILE</h2> <pre># Master Secret (same for both client and server)
master_secret,hex,&quot;0102030405060708090a0b0c0d0e0f10&quot;
# Master Salt (same for both client and server)
master_salt,hex,&quot;9e7ca92223786340&quot;
# Sender ID
sender_id,ascii,&quot;server&quot;
# Recipient ID
recipient_id,ascii,&quot;client&quot;
# Replay Window (usually 32)
replay_window,integer,32
# AEAD COSE Cipher Algorithm (usually 10)
aead_alg,integer,10
# HKDF COSE Algorithm (usually -10)
hkdf_alg,integer,-10</pre> <h2>EXAMPLE CLIENT OSCORE CONFIGURATION FILE</h2> <pre># Master Secret (same for both client and server)
master_secret,hex,&quot;0102030405060708090a0b0c0d0e0f10&quot;
# Master Salt (same for both client and server)
master_salt,hex,&quot;9e7ca92223786340&quot;
# Sender ID (This is the client who is the Sender)
sender_id,ascii,&quot;client&quot;
# Recipient ID (It is the server that is remote)
recipient_id,ascii,&quot;server&quot;
# Replay Window (usually 32)
replay_window,integer,32
# AEAD COSE Cipher Algorithm (usually 10)
aead_alg,integer,10
# HKDF COSE Algorithm (usually -10)
hkdf_alg,integer,-10</pre> <h2>SEE ALSO</h2>
<p><b>coap-client</b>(5), <b>coap-server</b>(5) and <b><a href="/docs/linux/man/3-coap_new_oscore_conf/">coap_new_oscore_conf</a></b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC8613: Object Security for Constrained RESTful Environments (OSCORE)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
