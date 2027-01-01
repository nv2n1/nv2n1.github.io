---
title: "crypto-policies(7)"
name: "crypto-policies"
section: "7"
letter: "c"
url: "/docs/linux/man/7-crypto-policies/"
description: "crypto-policies – system-wide crypto policies overview"
---

<p>crypto-policies – system-wide crypto policies overview</p> <h2>DESCRIPTION</h2>
<p>The security of cryptographic components of the operating system does not remain constant over time. Algorithms, such as cryptographic hashing and encryption, typically have a lifetime, after which they are considered either too risky to use or plain insecure. That means, we need to phase out such algorithms from the default settings or completely disable them if they could cause an irreparable problem.</p>
<p>While in the past the algorithms were not disabled in a consistent way and different applications applied different policies, the system-wide crypto-policies followed by the crypto core components allow consistently deprecating and disabling algorithms system-wide.</p>
<p>Several preconfigured policies (<b>DEFAULT</b>, <b>LEGACY</b>, <b>FUTURE</b>, and <b>FIPS</b>) and subpolicies are included in the <b>crypto-policies(7)</b> package. System administrators or third-party vendors can define custom policies and subpolicies.</p>
<p>The recommended way to modify the effective configuration is to apply a custom subpolicy on top of a predefined policy. This allows configuration to evolve with future updates of the predefined policies keeping desired modification in place. Modifying effective configuration by defining a fully custom policy prevents the configuration from evolving with future updates of the predefined policies. The syntax to define custom policies and subpolicies is described in the CRYPTO POLICY DEFINITION FORMAT section below.</p>
<p>For rationale, see <b>RFC 7457</b> for a list of attacks taking advantage of legacy crypto algorithms.</p> <h2>COVERED APPLICATIONS</h2>
<p>Crypto-policies apply to the configuration of the core cryptographic subsystems, covering <b>TLS</b>, <b>IKE</b>, <b>IPSec</b>, <b>DNSSec</b>, and <b>Kerberos</b> protocols; i.e., the supported secure communications protocols on the base operating system.</p>
<p>Once an application runs in the operating system, it follows the default or selected policy and refuses to fall back to algorithms and protocols not within the policy, unless the user has explicitly requested the application to do so. That is, the policy applies to the default behavior of applications when running with the system-provided configuration but the user can override it on an application-specific basis.</p>
<p>The policies currently provide settings for these applications and libraries:</p>

<p>•<b>Kerberos 5</b> library (scopes: <b>krb5</b>, <b>Kerberos</b>)</p>

<p>•<b>OpenSSH</b> SSH2 protocol implementation (scopes: <b>OpenSSH</b>, <b>SSH</b>)</p>

<p>•<b>OpenSSL</b> TLS library (scopes: <b>OpenSSL</b>, <b>SSL</b>, <b>TLS</b>)</p>

<p>•<b>libssh</b> SSH2 protocol implementation (scopes: <b>libssh</b>, <b>SSH</b>)</p>
<p>Applications using the above libraries and tools are covered by the cryptographic policies unless they are explicitly configured otherwise.</p> <h2>PROVIDED POLICIES</h2>
<p><b>LEGACY</b></p>
<p>This policy ensures maximum compatibility with legacy systems; it is less secure and it includes support for <b>TLS 1.0</b>, <b>TLS 1.1</b>, and <b>SSH2</b> protocols or later. The algorithms <b>DSA</b> and <b>3DES</b> are allowed, while <b>RSA</b> and <b>Diffie-Hellman</b> parameters are accepted if larger than 1024 bits. This policy provides at least 64-bit security.</p>
<p>•MACs: all <b>HMAC</b> with <b>SHA-1</b> or better + all modern MACs (<b>Poly1305</b> etc.)</p>

<p>•Curves: all prime &gt;= 255 bits (including Bernstein curves)</p>

<p>•Signature algorithms: with <b>SHA1</b> hash or better (<b>DSA</b> allowed)</p>

<p>•<b>TLS</b> Ciphers: all available &gt;= 112-bit key, &gt;= 128-bit block (including <b>3DES</b>, excluding <b>RC4</b>)</p>

<p>•Non-TLS Ciphers: same as <b>TLS</b> ciphers with added <b>Camellia</b></p>

<p>•Key exchange: <b>ECDHE</b>, <b>RSA</b>, <b>DHE</b></p>

<p>•<b>DH</b> params size: &gt;= 1024</p>

<p>•<b>RSA</b> keys size: &gt;= 1024</p>

<p>•<b>DSA</b> params size: &gt;= 1024</p>

<p>•<b>TLS</b> protocols: <b>TLS</b> &gt;= 1.0, <b>DTLS</b> &gt;= 1.0</p> <p><b>DEFAULT</b></p>
<p>The <b>DEFAULT</b> policy is a reasonable default policy for today’s standards. It allows the <b>TLS 1.2</b>, and <b>TLS 1.3</b> protocols, as well as <b>IKEv2</b> and <b>SSH2</b>. The <b>Diffie-Hellman</b> parameters are accepted if they are at least 2048 bits long. This policy provides at least 112-bit security with the exception of allowing <b>SHA-1</b> signatures in DNSSec where they are still prevalent.</p>
<p>•MACs: all <b>HMAC</b> with <b>SHA-1</b> or better + all modern MACs (<b>Poly1305</b> etc.)</p>

<p>•Curves: all prime &gt;= 255 bits (including Bernstein curves)</p>

<p>•Signature algorithms: with <b>SHA-224</b> hash or better (no <b>DSA</b>)</p>

<p>•<b>TLS</b> Ciphers: &gt;= 128-bit key, &gt;= 128-bit block (<b>AES</b>, <b>ChaCha20</b>, including <b>AES-CBC</b>)</p>

<p>•non-TLS Ciphers: as <b>TLS</b> Ciphers with added <b>Camellia</b></p>

<p>•key exchange: <b>ECDHE</b>, <b>RSA</b>, <b>DHE</b> (no <b>DHE-DSS</b>)</p>

<p>•<b>DH</b> params size: &gt;= 2048</p>

<p>•<b>RSA</b> keys size: &gt;= 2048</p>

<p>•<b>TLS</b> protocols: <b>TLS</b> &gt;= 1.2, <b>DTLS</b> &gt;= 1.2</p> <p><b>NEXT</b></p>
<p>The <b>NEXT</b> policy is just an alias to the <b>DEFAULT</b> policy.</p>
<p><b>FUTURE</b></p>
<p>A conservative security policy that is believed to withstand any near-term future attacks at the expense of interoperability. It may prevent communication with many commonly used systems that only offer weaker security. This policy does not allow the use of <b>SHA-1</b> in signature algorithms. The policy also provides some (not complete) preparation for post-quantum encryption support in form of 256-bit symmetric encryption requirement. The <b>RSA</b> and <b>Diffie-Hellman</b> parameters are accepted if larger than 3071 bits. This policy provides at least 128-bit security.</p>
<p>•MACs: all <b>HMAC</b> with <b>SHA-256</b> or better + all modern MACs (<b>Poly1305</b> etc.)</p>

<p>•Curves: all prime &gt;= 255 bits (including Bernstein curves)</p>

<p>•Signature algorithms: with <b>SHA-256</b> hash or better (no <b>DSA</b>)</p>

<p>•<b>TLS</b> Ciphers: &gt;= 256-bit key, &gt;= 128-bit block, only Authenticated Encryption (AE) ciphers</p>

<p>•non-TLS Ciphers: same as <b>TLS</b> ciphers with added non AE ciphers and <b>Camellia</b></p>

<p>•key exchange: <b>ECDHE</b>, <b>DHE</b> (no <b>DHE-DSS</b>, no <b>RSA</b>)</p>

<p>•<b>DH</b> params size: &gt;= 3072</p>

<p>•<b>RSA</b> keys size: &gt;= 3072</p>

<p>•<b>TLS</b> protocols: <b>TLS</b> &gt;= 1.2, <b>DTLS</b> &gt;= 1.2</p> <p><b>BSI</b></p>
<p>A security policy based on recommendations by the german government agency BSI (Bundesamt fuer Sicherheit in der Informationstechnik, translated as &quot;agency for security in software technology&quot;) in its ruleset BSI TR 02102 (TR - technical recommendation). The BSI TR 02102 standard is updated in regular intervals.</p> <pre>This policy does not allow the use of *SHA-1* in signature algorithms
(except *DNSSEC* and *RPM*).</pre>  <pre>The policy also provides some (not complete) preparation for
post-quantum encryption support in form of 256-bit symmetric encryption
requirement.</pre>  <pre>The *RSA* parameters are accepted if larger than 2047 bits, and
*Diffie-Hellman* parameters are accepted if larger than 3071 bits.</pre>  <pre>This policy provides at least 128-bit security, excepting the transition
of *RSA*.</pre> 
<p>•MACs: all <b>HMAC</b> with <b>SHA-256</b> or better + all modern MACs</p>

<p>•Curves: all prime &gt;= 255 bits (including Bernstein curves)</p>

<p>•Signature algorithms: with <b>SHA-256</b> hash or better (no <b>DSA</b>)</p>

<p>•<b>TLS</b> Ciphers: &gt;= 256-bit key, &gt;= 128-bit block, only Authenticated Encryption (AE) ciphers</p>

<p>•non-TLS Ciphers: same as <b>TLS</b> ciphers with added non AE ciphers</p>

<p>•key exchange: <b>ECDHE</b>, <b>DHE</b> (no <b>DHE-DSS</b>, no <b>RSA</b>)</p>

<p>•<b>DH</b> params size: &gt;= 3072</p>

<p>•<b>RSA</b> keys size: &gt;= 2048 (until end of 2023, then it will switch to 3072)</p>

<p>•<b>TLS</b> protocols: <b>TLS</b> &gt;= 1.2, <b>DTLS</b> &gt;= 1.2</p> <pre>Note that compared to others profiles *Chacha20* and *Camellia* are not
recommended by the BSI.</pre> <p><b>FIPS</b></p>
<p>A policy to aid conformance to the <b>FIPS 140</b> requirements. This policy is used automatically by a dracut initramfs module and a systemd service if the kernel is booted with fips=1 to switch the system into the <b>FIPS 140</b> mode. This policy provides at least 112-bit security.</p>
<p>•MACs: all <b>HMAC</b> with <b>SHA1</b> or better</p>

<p>•Curves: all prime &gt;= 256 bits, hybrid ML-KEM</p>

<p>•Signature algorithms: with <b>SHA-256</b> hash or better (no <b>DSA</b>), pure ML-DSA</p>

<p>•<b>TLS</b> Ciphers: &gt;= 128-bit key, &gt;= 128-bit block (<b>AES</b>, including <b>AES-CBC</b>)</p>

<p>•non-TLS Ciphers: same as <b>TLS</b> Ciphers</p>

<p>•key exchange: <b>ECDHE</b>, <b>DHE</b> (no <b>DHE-DSS</b>, no <b>RSA</b>), KEM-ECDH</p>

<p>•<b>DH</b> params size: &gt;= 2048</p>

<p>•<b>RSA</b> params size: &gt;= 2048</p>

<p>•<b>TLS</b> protocols: <b>TLS</b> &gt;= 1.2, <b>DTLS</b> &gt;= 1.2</p> <p><b>EMPTY</b></p>
<p>All cryptographic algorithms are disabled (used for debugging only, do not use).</p> <h2>CRYPTO POLICY DEFINITION FORMAT</h2>
<p>The crypto policy definition files have a simple syntax following an <b>INI</b> file <i>key</i> = <i>value</i> syntax with these particular features:</p>

<p>•Comments are indicated by <i>#</i> character. Everything on the line following the character is ignored.</p>

<p>•Backslash <i>\</i> character followed immediately with the end-of-line character indicates line continuation. The following line is concatenated to the current line after the backslash and end-of-line characters are removed.</p>

<p>•Value types for integer options can be decimal integers (<i>option = 1</i>).</p>

<p>•Multiple-choice options can be specified by setting them to a list of values (<i>option = value1 value2</i>). This list can further be altered by prepending/omitting/appending values (<i>option = </i><i>prepended -omitted appended</i>). A follow-up reassignment will reset the list. The latter syntax cannot be combined with the former one in the same directive. Setting an option to an empty list is possible with <i>option =</i>.</p>

<p>•Asterisk sign can be used for wildcard matching as a shortcut for specifying multiple values when setting multiple-choice options. Note that wildcard matching can lead to future updates implicitly enabling algorithms not yet available in the current version. If this is a concern, do not use wildcard-matching outside of algorithm-omitting directives.</p>

<p>•In order to limit the scope of the directive and make it affect just some of the backends, the following extended syntax can be used: <i>option@scope = ...</i>, <i>option@{scope1,scope2,...} = ...</i>. Negation of scopes is possible with <i>option@!scope</i> / 'option@{scope1,scope2,...}. Scope selectors are case-insensitive.</p>
<p>The available options are:</p>

<p>•<b>mac</b>: List of allowed MAC algorithms</p>

<p>•<b>group</b>: List of allowed groups or elliptic curves for key exchanges for use with other protocols</p>

<p>•<b>hash</b>: List of allowed cryptographic hash (message digest) algorithms</p>

<p>•<b>sign</b>: List of allowed signature algorithms</p>

<p>•<b>cipher</b>: List of allowed symmetric encryption algorithms (including the modes) for use with other protocols</p>

<p>•<b>key_exchange</b>: List of allowed key exchange algorithms</p>

<p>•<b>protocol</b>: List of allowed TLS, DTLS and IKE protocol versions; mind that some backends do not allow selectively disabling protocols versions and only use the oldest version as the lower boundary.</p>

<p>•<b>min_dh_size</b>: Integer value of minimum number of bits of parameters for <b>DH</b> key exchange</p>

<p>•<b>min_dsa_size</b>: Integer value of minimum number of bits for <b>DSA</b> keys</p>

<p>•<b>min_rsa_size</b>: Integer value of minimum number of bits for <b>RSA</b> keys</p>

<p>•<b>min_ec_size</b>: Integer value of minimum number of bits for <b>EC</b> keys (Applies to <b>Java</b> back end only)</p>

<p>•<b>sha1_in_certs</b>: Value of 1 if <b>SHA1</b> allowed in certificate signatures, 0 otherwise (Applies to <b>GnuTLS</b> back end only.)</p>

<p>•<b>arbitrary_dh_groups</b>: Value of 1 if arbitrary group in <b>Diffie-Hellman</b> is allowed, 0 otherwise</p>

<p>•<b>ssh_certs</b>: Value of 1 if <b>OpenSSH</b> certificate authentication is allowed, 0 otherwise</p>

<p>•<b>etm</b>: <b>ANY</b>/<b>DISABLE_ETM</b>/<b>DISABLE_NON_ETM</b> allows both EtM (Encrypt-then-Mac) and E&amp;M (Encrypt-and-Mac), disables EtM, and disables E&amp;M respectively. (Currently only implemented for SSH, do not use without <b>@SSH</b> scope.)</p>
<p>Full policy definition files have suffix .pol, subpolicy files have suffix .pmod. Subpolicies do not have to have values set for all the keys listed above.</p>
<p>The effective configuration of a policy with subpolicies applied is the same as a configuration from a single policy obtained by concatenating the policy and the subpolicies in question.</p>
<p><b>Policy file placement and naming:</b></p>
<p>The policy files shipped in packages are placed in /usr/share/crypto-policies/policies and the subpolicies in /usr/share/crypto-policies/policies/modules.</p>
<p>Locally configured policy files should be placed in /etc/crypto-policies/policies and subpolicies in /etc/crypto-policies/policies/modules.</p>
<p>The policy and subpolicy files must have names in upper-case except for the .pol and .pmod suffix as the update-crypto-policies command always converts the policy name to upper-case before searching for the policy on the filesystem.</p> <h2>COMMANDS</h2>
<p><b><a href="/docs/linux/man/8-update-crypto-policies/">update-crypto-policies</a>(8)</b></p>
<p>This command manages the policies available to the various cryptographic back ends and allows the system administrator to change the active cryptographic policy.</p> <h2>NOTES</h2>
<p><b>Known notable exceptions</b></p>

<p>•<b>Go-language</b> applications do not yet follow the system-wide policy.</p>

<p>•<b>GnuPG-2</b> application does not follow the system-wide policy.</p>
<p>In general only the data-in-transit is currently covered by the system-wide policy.</p>
<p>If the system administrator changes the system-wide policy with the <b><a href="/docs/linux/man/8-update-crypto-policies/">update-crypto-policies</a>(8)</b> command it is advisable to restart the system as the individual back-end libraries read the configuration files usually during their initialization. The changes in the policy thus take place in most cases only when the applications using the back-end libraries are restarted.</p>
<p><b>Removed cipher suites and protocols</b></p>
<p>The following cipher suites and protocols are completely removed from the core cryptographic libraries listed above:</p>

<p>•<b>DES</b></p>

<p>•All export grade cipher suites</p>

<p>•<b>MD5</b> in signatures</p>

<p>•<b>SSLv2</b></p>

<p>•<b>SSLv3</b></p>

<p>•All <b>ECC</b> curves smaller than 224 bits</p>

<p>•All binary field <b>ECC</b> curves</p>
<p><b>Cipher suites and protocols disabled in all predefined policies</b></p>
<p>The following ciphersuites and protocols are available but disabled in all predefined crypto policies:</p>

<p>•<b>DH</b> with parameters &lt; 1024 bits</p>

<p>•<b>RSA</b> with key size &lt; 1024 bits</p>

<p>•<b>Camellia</b></p>

<p>•<b>RC4</b></p>

<p>•<b>ARIA</b></p>

<p>•<b>SEED</b></p>

<p>•<b>IDEA</b></p>

<p>•Integrity only ciphersuites</p>

<p>•<b>TLS</b> <b>CBC mode</b> ciphersuites using <b>SHA-384</b> HMAC</p>

<p>•<b>AES-CCM8</b></p>

<p>•all <b>ECC</b> curves incompatible with <b>TLS 1.3</b>, including secp256k1</p>

<p>•<b>IKEv1</b></p>
<p><b>Notable irregularities in the individual configuration generators</b></p>

<p>•<b>OpenSSL</b>: Disabling all TLS and/or all DTLS versions isn’t actually possible. Trying to do so will result in the library defaults being applied instead.</p>

<p>•<b>OpenSSL</b>: The minimum length of the keys and some other parameters are enforced by the @SECLEVEL value which does not provide a fine granularity. The list of <b>TLS</b> ciphers is not generated as an exact list but by subtracting from all the supported ciphers for the enabled key exchange methods. For that reason there is no way to disable a random cipher. In particular all <b>AES-128</b> ciphers are disabled if the <b>AES-128-GCM</b> is not present in the list; all <b>AES-256</b> ciphers are disabled if the <b>AES-256-GCM</b> is not present. The <b>CBC</b> ciphers are disabled if there isn’t <b>HMAC-SHA1</b> in the hmac list and <b>AES-256-CBC</b> in the cipher list. To disable the <b>CCM</b> ciphers both <b>AES-128-CCM</b> and <b>AES-256-CCM</b> must not be present in the cipher list.</p>

<p>•<b>OpenSSH</b>: <b>DH</b> group 1 is always disabled on server even if the policy allows 1024 bit <b>DH</b> groups in general. The OpenSSH configuration option HostKeyAlgorithms is set only for the <b>SSH</b> server as otherwise the handling of the existing known hosts entries would be broken on client.</p>

<p>•<b>OpenSSL</b>: order of <b>group</b> values is only respected within PQ and classic group &quot;classes&quot;, and all PQ groups are automatically sorted higher than classic ones. To optimize latency while connecting to both PQ and non-PQ -aware hosts, key shares are generated and sent for the one highest priority PQ group and the one highest priority classic group. To prioritize PQ groups when both are supported, the servers prefer a PQ group over a classic group if there’s an overlap in any of the PQ groups.</p> <h2>HISTORY</h2>
<p>The <b>ECDHE-GSS</b> and <b>DHE-GSS</b> algorithms are newly introduced and must be specified in the base policy for the SSH GSSAPI key exchange methods to be enabled. Previously the legacy SSH GSSAPI key exchange methods were automatically enabled when the <b>SHA1</b> hash and <b>DH</b> parameters of at least 2048 bits were enabled.</p>
<p>Before the introduction of the <b>custom crypto policies</b> support it was possible to have an completely arbitrary crypto policy created as a set of arbitrary back-end config files in /usr/share/crypto-policies/&lt;POLICYNAME&gt; directory. With the introduction of the <b>custom crypto policies</b> it is still possible but there must be an empty (possibly with any comment lines) &lt;POLICYNAME&gt;.pol file in /usr/share/crypto-policies/policies so the update-crypto-policies command can recognize the arbitrary custom policy. No subpolicies must be used with such an arbitrary custom policy. Modifications from <b>local.d</b> will be appended to the files provided by the policy.</p>
<p>The use of the following historaically available options is discouraged:</p>

<p>•<b>min_tls_version</b>: Lowest allowed TLS protocol version (recommended replacement: <b>protocol@TLS</b>)</p>

<p>•<b>min_dtls_version</b>: Lowest allowed DTLS protocol version (recommended replacement: <b>protocol@TLS</b>)</p>
<p>The following options are deprecated, please rewrite your policies:</p>

<p>•<b>ike_protocol</b>: List of allowed IKE protocol versions (recommended replacement: <b>protocol@IKE</b>, mind the relative position to other <b>protocol</b> directives).</p>

<p>•<b>tls_cipher</b>: list of allowed symmetric encryption algorithms for use with the TLS protocol (recommended replacement: <b>cipher@TLS</b>, mind the relative position to other <b>cipher</b> directives).</p>

<p>•<b>ssh_cipher</b>: list of allowed symmetric encryption algorithms for use with the SSH protocol (recommended replacement: <b>cipher@SSH</b>, mind the relative position to other <b>cipher</b> directives).</p>

<p>•<b>ssh_group</b>: list of allowed groups or elliptic curves for key exchanges for use with the SSH protocol (recommended replacement: <b>group@SSH</b>, mind the relative position to other <b>group</b> directives).</p>

<p>•<b>sha1_in_dnssec</b>: Allow <b>SHA1</b> usage in DNSSec protocol even if it is not present in the <b>hash</b> and <b>sign</b> lists (recommended replacements: <b>hash@DNSSec</b>, <b>sign@DNSSec</b>).</p>

<p>•<b>ssh_etm</b>: Value of 1 if <b>OpenSSH</b> EtM (encrypt-then-mac) extension is allowed, 0 otherwise. Use <b>etm@SSH</b> instead.</p> <h2>FILES</h2>
<p>/etc/crypto-policies/back-ends</p>
<p>The individual cryptographical back-end configuration files. Usually linked to the configuration shipped in the crypto-policies package unless a configuration from local.d is added.</p>
<p>/etc/crypto-policies/config</p>
<p>A file containing the name of the active crypto-policy set on the system.</p>
<p>/etc/crypto-policies/local.d</p>
<p>Additional configuration shipped by other packages or created by the system administrator. The contents of the &lt;back-end&gt;-file.config is appended to the configuration from the policy back end as shipped in the crypto-policies package.</p>
<p>/usr/share/crypto-policies/policies</p>
<p>System policy definition files.</p>
<p>/usr/share/crypto-policies/policies/modules</p>
<p>System subpolicy definition files.</p>
<p>/etc/crypto-policies/policies</p>
<p>Custom policy definition files as configured by the system administrator.</p>
<p>/etc/crypto-policies/policies/modules</p>
<p>Custom subpolicy definition files as configured by the system administrator.</p>
<p>/usr/share/crypto-policies/&lt;'POLICYNAME'&gt;</p>
<p>Pre-generated back-end configurations for policy <i>POLICYNAME</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-update-crypto-policies/">update-crypto-policies</a>(8)</p> <h2>AUTHOR</h2>
<p>Written by Tomáš Mráz.</p>
