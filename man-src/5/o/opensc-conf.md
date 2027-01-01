---
title: "opensc.conf(5)"
name: "opensc-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-opensc-conf/"
description: "opensc.conf – configuration file for OpenSC"
---

<p>opensc.conf – configuration file for OpenSC</p> <h2>DESCRIPTION</h2>
<p>OpenSC obtains configuration data from the following sources in the following order</p>

<p>1.command-line options</p>

<p>2.environment variables</p>

<p>3.Windows registry key in HKEY_CURRENT_USER (if available)</p>

<p>4.Windows registry key in HKEY_LOCAL_MACHINE (if available)</p>

<p>5.system-wide configuration file (/etc/opensc.conf)</p>
<p>The configuration file, opensc.conf, is composed of <i>block</i>s, which, in general, have the following format:</p>
 <pre><i>key</i> [, <i>name</i>...] {
	<i>block_contents</i>
}
			</pre> 
<p><i>block_contents</i> is one or more <i>block_item</i>s where a <i>block_item</i> is one of</p>

<p>•# <i>comment string</i></p>

<p>•<i>key</i>[, <i>name</i>...] = <i>value</i>;</p>

<p>•<i>block</i></p>
<p>At the root level, opensc.conf should contain one or more application specific configuration blocks:</p>
 <pre>app <i>application</i> {
	<i>block_contents</i>
}
			</pre> 
<p><i>application</i> specifies one of:</p>

<p>•<i>filename</i>: Configuration block for the application with specified file path.</p>

<p>•default: The fall-back configuration block for all applications</p>

<p>•opensc-pkcs11: Configuration block for the PKCS#11 module (opensc-pkcs11.so)</p>

<p>•onepin-opensc-pkcs11: Configuration block for the PKCS#11 one-PIN-module (onepin-opensc-pkcs11.so)</p>

<p>•cardmod: Configuration block for Windows' minidriver (opensc-minidriver.dll)</p>

<p>•cardos-tool, cryptoflex-tool, dnie-tool, egk-tool, eidenv, gids-tool, iasecc-tool, netkey-tool, npa-tool, openpgp-tool, opensc-asn1, opensc-explorer, opensc-notify, opensc-tool, piv-tool, pkcs11-tool, pkcs15-crypt, pkcs15-init, pkcs15-tool, sc-hsm-tool, westcos-tool: Configuration block for OpenSC tools</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p><b>debug = </b><b></b><i>num</i><b>;</b></p>
<p>Amount of debug info to print (Default: 0). A greater value means more debug info.</p><p>The environment variable <b>OPENSC_DEBUG</b> overwrites this setting.</p> <p><b>debug_file = </b><b></b><i>filename</i><b>;</b></p>
<p>The file to which debug output will be written (Default: stderr). Special values stdout and stderr are recognized.</p>
<p><b>profile_dir = </b><b></b><i>filename</i><b>;</b></p>
<p>PKCS#15 initialization/personalization profiles directory for <b><a href="/docs/linux/man/1-pkcs15-init/">pkcs15-init</a></b>(1) (Default: /usr/share/opensc).</p><p>If this configuration value is not found on Windows, the registry key Software\OpenSC Project\OpenSC\ProfileDir is checked.</p> <p><b>disable_colors = </b><b></b><i>bool</i><b>;</b></p>
<p>Disable colors of log messages (Default: false if attached to a console, true otherwise).</p>
<p><b>disable_popups = </b><b></b><i>bool</i><b>;</b></p>
<p>Disable pop-ups of built-in GUI (Default: false).</p>
<p><b>enable_default_driver = </b><b></b><i>bool</i><b>;</b></p>
<p>Enable default card driver (Default: false). Default card driver is explicitly enabled for <b><a href="/docs/linux/man/1-opensc-explorer/">opensc-explorer</a></b>(1) and <b><a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a></b>(1)</p>
<p><b>card_drivers = </b><b></b><i>name</i>...<b>;</b></p>
<p>Allowlist of card drivers to load at start-up. The special value internal (the default) will load all statically linked drivers.</p><p>If an unknown (i.e. not internal or old) driver is supplied, a separate configuration block has to be written for the driver. A special value old will load all statically linked drivers that may be removed in the future.</p>
<p>The list of supported card driver names can be retrieved from the output of <b>opensc-tool --list-drivers</b>.</p>
<p>The environment variable <b>OPENSC_DRIVER</b> overwrites this setting.</p> <p><b>ignored_readers = </b><b></b><i>name</i>...<b>;</b></p>
<p>List of readers to ignore (Default: empty). If any of the comma separated strings listed is matched in a reader name (case sensitive, partial matching possible), the reader is ignored by OpenSC. Use <b>opensc-tool --list-readers</b> to see all currently connected readers.</p>
<p><b>reader_driver </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration of the smart card reader driver where <i>name</i> is one of:</p>
<p>•ctapi: See the section called “Configuration of CT-API Readers”</p>

<p>•pcsc: See the section called “Configuration of PC/SC Readers”</p>

<p>•openct: See the section called “Configuration of OpenCT Readers”</p>

<p>•cryptotokenkit: Configuration block for CryptoTokenKit readers</p>
<p>See the section called “Configuration of Smart Card Reader Driver”.</p> <p><b>card_driver </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration of the card driver where <i>name</i> is one of:</p>
<p>•npa: See the section called “Configuration Options for German ID Card”</p>

<p>•dnie: See the section called “Configuration Options for DNIe”</p>

<p>•edo: See the section called “Configuration Options for Polish eID Card”</p>

<p>•eoi: See the section called “Configuration Options for Slovenian eID Card”</p>

<p>•myeid: See the section called “Configuration Options for MyEID Card”</p>

<p>•dtrust: See the section called “Configuration Options for D-Trust Signature Cards”</p>

<p>•Any other value: Configuration block for an externally loaded card driver</p>
 <p><b>card_atr </b><b></b><i>hexstring</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>In addition to the built-in list of known cards in the card driver, you can configure a new card for the driver using the <b>card_atr</b> block.</p><p>For details see the section called “Configuration based on ATR”.</p> <p><b>disable_hw_pkcs1_padding = </b><b></b><i>value</i><b>;</b></p>
<p>Disabling PKCS#1 v1.5 padding in HW when card supports doing raw RSA operations. Known parameters:</p>
<p>•no: PKCS#1 v1.5 padding is enabled in HW when card supports it.</p>

<p>•sign: PKCS#1 v1.5 padding is disabled only for signatures (PKCS#1 v1.5 type 1).</p>

<p>•decipher: PKCS#1 v1.5 padding is disabled only for decryption (PKCS#1 v1.5 type 2).</p>

<p>•both: PKCS#1 v1.5 padding is disabled both for signatures and decryption (PKCS#1 v1.5 type 1 and 2).</p>
<p>(Default: decipher).</p> <p><b>openssl_config = </b><b></b><i>path</i><b>;</b></p>
<p>Specify a OpenSSL configuration file to be loaded into the OpenSC's library context. This should not be needed for general operation, but is needed if you need to configure some specifics of OpenSSL, without the need to rebuild OpenSC (for example configure and load a FIPS provider). For more information about configuring OpenSSL, see <b>config</b>(5) and <b>fips_config</b>(5). (Default: empty).</p>
<p><b>secure_messaging </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration options for the secure messaging profile <i>name</i>:</p><p><b>module_name = </b><b></b><i>filename</i><b>;</b></p>
<p>Name of external SM module (Default: libsmm-local.so).</p>
<p><b>module_path = </b><b></b><i>filename</i><b>;</b></p>
<p>Directory with external SM module (Default: /usr/lib/aarch64-linux-gnu).</p><p>If this configuration value is not found on Windows, the registry key Software\OpenSC Project\OpenSC\SmDir is checked.</p> <p><b>module_data = </b><b></b><i>value</i><b>;</b></p>
<p>Specific data to tune the module initialization.</p>
<p><b>mode = </b><b></b><i>value</i><b>;</b></p>
<p>Secure messaging mode. Known parameters:</p>
<p>•transmit: In this mode the procedure to securize an APDU is called by the OpenSC general APDU transmit procedure. In this mode all APDUs, except the ones filtered by the card specific procedure, are securized.</p>

<p>•acl: In this mode APDU are securized only if needed by the ACLs of the command to be executed.</p>
 <p><b>flags = </b><b></b><i>value</i><b>;</b></p>
<p>Secure messaging type specific flags.</p>
<p><b>kmc = </b><b></b><i>hexstring</i><b>;</b></p>
<p>Default KMC of the GP Card Manager for the Oberthur's Java cards.</p>
<p><b>ifd_serial = </b><b></b><i>hexstring</i><b>;</b></p>

<p><b>keyset[_</b><b></b><i>aid</i><b>]_</b><b></b><i>num</i><b>_enc = </b><b></b><i>value</i><b>;</b> <b>keyset[_</b><b></b><i>aid</i><b>]_</b><b></b><i>num</i><b>_mac = </b><b></b><i>value</i><b>;</b></p>
<p>Keyset values from IAM profiles of the Gemalto IAS/ECC cards with an optional application identifier</p> <p><b>framework </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Internal configuration options where <i>name</i> is one of:</p>
<p>•pkcs15: See the section called “Configuration of PKCS#15 Framework”</p>
 <p><b>pkcs11 { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Parameters for the OpenSC PKCS11 module.</p><p>For details see the section called “Configuration of PKCS#11”.</p> <h3>Configuration of Smart Card Reader Driver</h3>
<p><b>Configuration Options for all Reader Drivers</b> <br/>
</p> <p><b>max_send_size = </b><b></b><i>num</i><b>;</b> <b>max_recv_size = </b><b></b><i>num</i><b>;</b></p>
<p>Limit command and response sizes (Default: <b>max_send_size</b> = 255, <b>max_recv_size</b> = 256) . Some Readers don't propagate their transceive capabilities correctly. max_send_size and max_recv_size allow setting the limits manually, for example to enable extended length capabilities.</p>
<p><b>enable_escape </b><b></b><i>bool</i><b>;</b></p>
<p>Detect reader capabilities with escape commands (wrapped APDUs with CLA=0xFF as defined by PC/SC pt. 3 and BSI TR-03119, e.g. for getting the UID, escaped PIN commands and the reader's firmware version, Default: false)</p> <p><b>Configuration of CT-API Readers</b> <br/>
</p> <p><b>module </b><b></b><i>filename</i><b> { ports = </b><b></b><i>nums</i><b>; } </b></p>
<p>Load the specified CT-API module with the specified number of ports.</p> <p><b>Configuration of PC/SC Readers</b> <br/>
</p> <p><b>connect_exclusive = </b><b></b><i>bool</i><b>;</b></p>
<p>Connect to reader in exclusive mode (Default: false)? This option has no effect in Windows' minidriver.</p>
<p><b>disconnect_action = </b><b></b><i>action</i><b>;</b></p>
<p>What to do when disconnecting from a card (SCardDisconnect). Valid values are leave, reset, unpower (Default: leave). This option has no effect in Windows' minidriver.</p>
<p><b>transaction_end_action = </b><b></b><i>action</i><b>;</b></p>
<p>What to do at the end of a transaction (SCardEndTransaction). Valid values are leave, reset, unpower (Default: leave). This option has no effect in Windows' minidriver.</p>
<p><b>reconnect_action = </b><b></b><i>action</i><b>;</b></p>
<p>What to do when reconnection to a card (SCardReconnect). Valid values are leave, reset, unpower (Default: leave). This option has no effect in Windows' minidriver.</p>
<p><b>enable_pinpad = </b><b></b><i>bool</i><b>;</b></p>
<p>Enable pinpad if detected (PC/SC v2.0.2 Part 10, Default: true)</p>
<p><b>fixed_pinlength = </b><b></b><i>num</i><b>;</b></p>
<p>Some pinpad readers can only handle one exact length of the PIN. <b>fixed_pinlength</b> sets this value so that OpenSC expands the padding to this length (Default: 0, i.e. not fixed).</p>
<p><b>provider_library = </b><b></b><i>filename</i><b>;</b></p>
<p>Use specific PC/SC provider (Default: libpcsclite.so.1).</p> <p><b>Configuration of OpenCT Readers</b> <br/>
</p> <p><b>readers = </b><b></b><i>num</i><b>;</b></p>
<p>Virtual readers to allocate (Default: 2).</p> <h3>Configuration Options for MyEID Card</h3>
<p><b>disable_hw_pkcs1_padding = </b><b></b><i>bool</i><b>;</b></p>
<p>The MyEID card can internally encapsulate the data (hash code) into a DigestInfo ASN.1 structure according to the selected hash algorithm (currently only for SHA1). DigestInfo is padded to RSA key modulus length according to PKCS#1 v1.5, block type 01h. Size of the DigestInfo must not exceed 40% of the RSA key modulus length. If this limit is unsatisfactory (for example someone needs RSA 1024 with SHA512), the user can disable this feature. In this case, the card driver will do everything necessary before sending the data (hash code) to the card.</p><p>PKCS#1 v1.5 padding in HW can be globally disabled by option disable_hw_pkcs1_padding. When the global option is used to disable padding, the padding will be disabled even though the MyEID-specific option does not turn it off.</p> <h3>Configuration Options for German ID Card</h3>
<p><b>can = </b><b></b><i>value</i><b>;</b></p>
<p>German ID card requires the CAN to be verified before QES PIN. This, however, is not part of the PKCS#15 profile of the card. So for verifying the QES PIN we actually need both. The CAN may be given here. If the CAN is not given here, it will be prompted on the command line or on the reader (depending on the reader's capabilities).</p>
<p><b>st_dv_certificate = </b><b></b><i>filename</i><b>;</b> <b>st_certificate = </b><b></b><i>filename</i><b>;</b> <b>st_key = </b><b></b><i>filename</i><b>;</b></p>
<p>QES is only possible with a Comfort Reader (CAT-K), which holds a cryptographic key to authenticate itself as signature terminal (ST). We usually will use the reader's capability to sign the data. However, during development you may specify soft certificates and keys for a ST.</p><p>An example PKI can be found in the example data for the <b>German ID card emulator</b>[1]</p> <h3>Configuration Options for DNIe</h3>
<p><b>user_consent_enabled = </b><b></b><i>bool</i><b>;</b></p>
<p>Configure the warning message when performing a signature operation with the DNIe. Only used if compiled with <b>--enable-dnie-ui</b></p>
<p><b>user_consent_app = </b><b></b><i>filename</i><b>;</b></p>
<p>Specify the pinentry application to use if warning is configured to be displayed using pinentry (Default: /usr/bin/pinentry). Only used if compiled with <b>--enable-dnie-ui</b></p> <h3>Configuration Options for Polish eID Card</h3>
<p><b>can = </b><b></b><i>value</i><b>;</b></p>
<p>CAN (Card Access Number – 6 digit number printed on the right bottom corner of the front side of the document) is required to establish connection with the card. It might be overwritten by EDO_CAN environment variable. Currently, it is not possible to set it in any other way.</p> <h3>Configuration Options for Slovenian eID Card</h3>
<p><b>can = </b><b></b><i>value</i><b>;</b></p>
<p>CAN (Card Access Number – 6 digit number printed on the right bottom corner of the front side of the document) is required to establish connection with the card. It might be overwritten by EOI_CAN environment variable. As CAN is also stored on the card (in encrypted form) it can be used to automatically establish secure connection, but only if the card is accessed over the contact interface.</p> <h3>Configuration Options for D-Trust Signature Cards</h3>
<p><b>can = </b><b></b><i>value</i><b>;</b></p>
<p>CAN (Card Access Number – 6 digit number printed on the front side of the card) is required to establish connection with the card. It might be overwritten by DTRUST_CAN environment variable. If not specified here, the CAN will be read from a card specific cache, prompted on the card readers PIN pad or prompted interactively in the following order.</p>
<p>1.Environment variable DTRUST_CAN</p>

<p>2.This configuration file option</p>

<p>3.PKCS#15 card-specific cache</p>

<p>4.Pin pad of a PACE-capable card reader</p> <p><b>can_use_cache = </b><b></b><i>bool</i><b>;</b></p>
<p>Cache the CAN number of a card once it was provided by the user in the directory file_cache_dir. The cached CAN is used later to avoid interactively prompting for the CAN. This feature is enabled by default.</p> <h3>Configuration Options for PIV Card</h3> <h3>Configuration based on ATR</h3>
<p><b>atrmask = </b><b></b><i>hexstring</i><b>;</b></p>
<p>The mask is logically AND'd with an card ATR prior to comparison with the ATR reference value above. Using this mask allows identifying and configuring multiple ATRs as the same card model.</p>
<p><b>driver = </b><b></b><i>name</i><b>;</b></p>
<p>When enabled, overrides all possible settings from the card drivers built-in card configuration list.</p>
<p><b>name = </b><b></b><i>name</i><b>;</b></p>
<p>Set card name for card drivers that allows it.</p>
<p><b>type = </b><b></b><i>num</i><b>;</b></p>
<p>Allows setting the exact type of the card internally used by the card driver. Allowed values can be found in the source code of cards.h.</p>
<p><b>flags = </b><b></b><i>value</i>...<b>;</b></p>
<p>Card flags as an hex value. Multiple values are OR'd together. Depending on card driver, this allows fine-tuning the capabilities in the card driver for your card.</p><p>Optionally, some known parameters can be specified as strings:</p>

<p>•rng: On-board random number source</p>

<p>•keep_alive: Request the card driver to send a &quot;keep alive&quot; command before each transaction to make sure that the required applet is still selected.</p>
 <p><b>pkcs15emu = </b><b></b><i>name</i><b>;</b></p>
<p>When using PKCS#15 emulation, force the emulation driver for specific cards. Required for external drivers, but can be used with built-in drivers, too.</p>
<p><b>force_protocol = </b><b></b><i>value</i><b>;</b></p>
<p>Force protocol selection for specific cards. Known parameters:</p>
<p>•t0</p>

<p>•t1</p>

<p>•raw</p>
 <p><b>read_only = </b><b></b><i>bool</i><b>;</b></p>
<p>Mark card as read/only card in PKCS#11/Minidriver/BaseCSP interface (Default: false).</p>
<p><b>md_supports_X509_enrollment = </b><b></b><i>bool</i><b>;</b></p>
<p>Indicate X509 enrollment support at Minidriver/BaseCSP interface (Default: false).</p>
<p><b>md_guid_as_id = </b><b></b><i>bool</i><b>;</b></p>
<p>Use the GUID generated for the key as id in the PKCS#15 structure (Default: false, i.e. auto generated)</p>
<p><b>md_guid_as_label = </b><b></b><i>bool</i><b>;</b></p>
<p>Use the GUID generated for the key as label in the PKCS#15 structure (Default: false, i.e. no label set).</p>
<p><b>md_supports_container_key_gen = </b><b></b><i>bool</i><b>;</b></p>
<p>Card allows generating key pairs on the card (Default: false).</p>
<p><b>md_supports_container_key_import = </b><b></b><i>bool</i><b>;</b></p>
<p>Card allows importing private keys (Default: false).</p>
<p><b>md_pinpad_dlg_title = </b><b></b><i>value</i><b>;</b></p>
<p>Window title of the PIN pad dialog (Default: &quot;Windows Security&quot;).</p>
<p><b>md_pinpad_dlg_icon = </b><b></b><i>filename</i><b>;</b></p>
<p>Filename of the icon for the PIN pad dialog; use &quot;&quot; for no icon (Default: Built-in smart card icon).</p>
<p><b>md_pinpad_dlg_main = </b><b></b><i>value</i><b>;</b></p>
<p>Main instruction of the PIN pad dialog (Default: &quot;OpenSC Smart Card Provider&quot;).</p>
<p><b>md_pinpad_dlg_content_user = </b><b></b><i>value</i><b>;</b></p>
<p>Content of the PIN pad dialog for role &quot;user&quot; (Default: &quot;Please enter your PIN on the PIN pad.&quot;).</p>
<p><b>md_pinpad_dlg_content_user_sign = </b><b></b><i>value</i><b>;</b></p>
<p>Content of the PIN pad dialog for role &quot;user+signature&quot; (Default: &quot;Please enter your digital signature PIN on the PIN pad.&quot;).</p>
<p><b>md_pinpad_dlg_content_admin = </b><b></b><i>value</i><b>;</b></p>
<p>Content of the PIN pad dialog for role &quot;admin&quot; (Default: &quot;Please enter your PIN to unblock the user PIN on the PIN pad.&quot;)</p>
<p><b>md_pinpad_dlg_expanded = </b><b></b><i>value</i><b>;</b></p>
<p>Expanded information of the PIN pad dialog (Default: &quot;This window will be closed automatically after the PIN has been submitted on the PIN pad (timeout typically after 30 seconds).&quot;)</p>
<p><b>md_pinpad_dlg_enable_cancel = </b><b></b><i>bool</i><b>;</b></p>
<p>Allow the user to cancel the PIN pad dialog (Default: false). If this value is set to true, the user needs to click &quot;OK&quot; to start the PIN verification on the PIN pad. The user can choose the default behavior by enabling or disabling the checkbox of the dialog. The setting is saved by the program's full path (<i>program_path</i>) that uses OpenSC.</p><p>The registry key HKCU\Software\OpenSC Project\OpenSC\md_pinpad_dlg_enable_cancel\<i>program_path</i> overwrites this setting with a DWORD set to either 1 (enabled) or 0 (disabled).</p> <p><b>md_pinpad_dlg_timeout = </b><b></b><i>num</i><b>;</b></p>
<p>Time in seconds for the progress bar of the PIN pad dialog to tick. 0 removes the progress bar (Default: 30).</p>
<p><b>notify_card_inserted = </b><b></b><i>value</i><b>;</b> <b>notify_card_inserted_text = </b><b></b><i>value</i><b>;</b></p>
<p>Notification title and text when card was inserted (Default: &quot;Smart card detected&quot;, ATR of the card).</p>
<p><b>notify_card_removed = </b><b></b><i>value</i><b>;</b> <b>notify_card_removed_text = </b><b></b><i>value</i><b>;</b></p>
<p>Notification title and text when card was removed (Default: &quot;Smart card removed&quot;, name of smart card reader).</p>
<p><b>notify_pin_good = </b><b></b><i>value</i><b>;</b> <b>notify_pin_good_text = </b><b></b><i>value</i><b>;</b></p>
<p>Notification title and text when PIN was verified (Default: &quot;PIN verified&quot;, &quot;Smart card is unlocked&quot;).</p>
<p><b>notify_pin_bad = </b><b></b><i>value</i><b>;</b> <b>notify_pin_bad_text = </b><b></b><i>value</i><b>;</b></p>
<p>Notification title and text when PIN was wrong (Default: &quot;PIN not verified&quot;, &quot;Smart card is locked&quot;).</p> <h3>Configuration of PKCS#15 Framework</h3>
<p><b>use_file_caching = </b><b></b><i>value</i><b>;</b></p>
<p>Whether to cache the card's files (e.g. certificates) on disk in <b>file_cache_dir</b>. Possible parameters:</p>
<p>•yes: Cache all files (public and private).</p>

<p>•public: Cache only public files.</p>

<p>•no: File caching disabled.</p>
<p>(Default: public for the following card drivers atrust-acos (deactivated driver), belpic, cac1, cac, coolkey, dnie, edo, esteid2018, esteid2025, flex (deactivated driver), cyberflex (deactivated driver), gemsafeV1, idprime, itacns, jpki, MaskTech, mcrd (deactivated driver), npa, nqapplet, tcos, dtrust and otherwise no).</p>
<p>If caching is done by a system process, the cached files may be placed inaccessible from the user account. Use a globally readable and writable location if you wish to share the cached information. Note that the cached files may contain personal data such as name and mail address.</p> <p><b>file_cache_dir = </b><b></b><i>filename</i><b>;</b></p>
<p>Where to cache the card's files. The default values are:</p>
<p>•<b>$XDG_CACHE_HOME</b>/opensc/ (If <b>$XDG_CACHE_HOME</b> is defined)</p>

<p>•<b>$HOME</b>/.cache/opensc/ (Unix)</p>

<p>•<b>$USERPROFILE</b>\.eid-cache\ (Windows)</p>
<p>If caching is done by a system process, the cached files may be placed inaccessible from a user account. Use a globally readable and writable location if you wish to share the cached information. Note that the cached files may contain personal data such as name and mail address.</p>
<p>The PIV-II card driver supports the history object's list of retired keys and certificates if they are readable in the file cache directory. If the specified object's URL is &quot;http://&quot;<i>DNS name</i>&quot;/&quot;<i>ASCII-HEX OffCardKeyHistoryFile</i>, then the searches for the file name <i>OffCardKeyHistoryFile</i> in the cache directory.</p> <p><b>use_pin_caching = </b><b></b><i>bool</i><b>;</b></p>
<p>Use PIN caching (Default: true)?</p>
<p><b>pin_cache_counter = </b><b></b><i>num</i><b>;</b></p>
<p>How many times to use a PIN from cache before re-authenticating it (Default: 10)?</p>
<p><b>pin_cache_ignore_user_consent = </b><b></b><i>bool</i><b>;</b></p>
<p>Older PKCS#11 applications not supporting CKA_ALWAYS_AUTHENTICATE may need to set this to get signatures to work with some cards (Default: false).</p><p>It is recommended to enable also PIN caching using use_pin_caching option for OpenSC to be able to provide PIN for the card when needed.</p> <p><b>pin_protected_certificate = </b><b></b><i>value</i><b>;</b></p>
<p>How to handle a PIN-protected certificate. Known parameters:</p>
<p>•protect: The certificate stays PIN-protected.</p>

<p>•declassify: Allow reading the certificate without enforcing verification of the PIN.</p>

<p>•ignore: Ignore PIN-protected certificates.</p>
<p>(Default: protect.</p> <p><b>enable_pkcs15_emulation = </b><b></b><i>bool</i><b>;</b></p>
<p>Enable pkcs15 emulation (Default: true).</p>
<p><b>try_emulation_first = </b><b></b><i>bool</i><b>;</b></p>
<p>Prefer pkcs15 emulation code before the normal pkcs15 processing (Default: no). Some cards work in emu-only mode, and do not depend on this option.</p>
<p><b>enable_builtin_emulation = </b><b></b><i>bool</i><b>;</b></p>
<p>Enable builtin emulators (Default: true).</p>
<p><b>builtin_emulators = </b><b></b><i>emulators</i><b>;</b></p>
<p>List of the builtin pkcs15 emulators to test (Default: internal)</p><p>Special value of internal will try all not disabled builtin pkcs15 emulators.</p>
<p>Special value of old will try all disabled pkcs15 emulators.</p> <p><b>pkcs11_enable_InitToken = </b><b></b><i>bool</i><b>;</b></p>
<p>Enable initialization and card recognition (Default: false).</p>
<p><b>emulate </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration options for a PKCS#15 emulator where <i>name</i> is a short name for an external card driver.</p><p><b>module = </b><b></b><i>filename</i><b>;</b></p>
<p>For pkcs15 emulators loaded from an external shared library/DLL, you need to specify the path name of the module and customize the card_atr example above correctly.</p>
<p><b>function = </b><b></b><i>name</i><b>;</b></p>
<p>Get the init function name of the emulator (Default: sc_pkcs15_init_func_ex)</p> <p><b>application </b><b></b><i>hexstring</i><b> { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration of the on-card-application where <i>hexstring</i> is the application identifier (AID).</p><p><b>type = </b><b></b><i>name</i><b>;</b></p>
<p>Type of application where <i>name</i> is one of:</p>
<p>•generic</p>

<p>•protected</p>
<p>Used to distinguish the common access application and application for which authentication to perform some operation cannot be obtained with the common procedures (ex. object creation protected by secure messaging). Used by PKCS#11 module configured to expose restricted number of slots. (for ex. configured to expose only User PIN slot, User and Sign PINs slots, ...)</p> <p><b>model = </b><b></b><i>name</i><b>;</b></p>

<p><b>disable = </b><b></b><i>bool</i><b>;</b></p>
<p>Do not expose application in PKCS#15 framework (Default: false)</p>
<p><b>user_pin = </b><b></b><i>name</i><b>;</b></p>
<p>Name of the User PIN object that will be used as the main PIN.</p>
<p><b>sign_pin = </b><b></b><i>name</i><b>;</b></p>
<p>Name of the PIN object that will be used for signing.</p> <h3>Configuration of PKCS#11</h3>
<p><b>max_virtual_slots = </b><b></b><i>num</i><b>;</b></p>
<p>Maximum Number of virtual slots (Default: 16). If there are more slots than defined here, the remaining slots will be hidden from PKCS#11.</p>
<p><b>slots_per_card = </b><b></b><i>num</i><b>;</b></p>
<p>Maximum number of PIN slots per smart card (Default: 4). If the card has fewer PINs than defined here, the remaining number of slots will be empty. For Firefox, Chrome and Chromium, the <b>slots_per_card</b> is set to 1, to avoid prompting for unrelated PINs. Typically, this effectively disables signature PINs and keys.</p>
<p><b>lock_login = </b><b></b><i>bool</i><b>;</b></p>
<p>By default, the OpenSC PKCS#11 module will not lock your card once you authenticate to the card via C_Login (Default: false). Thus the other users or other applications is not prevented from connecting to the card and perform crypto operations (which may be possible because you have already authenticated with the card). This setting is not very secure.</p><p>Also, if your card is not locked, you can enconter problems due to limitation of the OpenSC framework, that still is not thoroughly tested in the multi threads environment.</p>
<p>Your settings will be more secure if you choose to lock your card. Nevertheless this behavior is a known violation of PKCS#11 specification. Now once one application has started using your card with C_Login, no other application can use it, until the first is done and calls C_Logout or C_Finalize. In the case of many PKCS#11 application this does not happen until you exit the application.</p>
<p>Thus it is impossible to use several smart card aware applications at the same time, e.g. you cannot run both Firefox and Thunderbird at the same time, if both are configured to use your smart card.</p> <p><b>atomic = </b><b></b><i>bool</i><b>;</b></p>
<p>By default, interacting with the OpenSC PKCS#11 module may change the state of the token, e.g. whether a user is logged in or not (Default: false).</p><p>Thus other users or other applications may change or use the state of the token unknowingly. Other applications may create signatures abusing an existing login or they may logout unnoticed.</p>
<p>With this setting enabled the login state of the token is tracked and cached (including the PIN). Every transaction is preceded by restoring the login state. After every transaction a logout is performed. This setting by default also enables <b>lock_login</b> to disable access for other applications during the atomic transactions.</p>
<p>Please note that any PIN-pad should be disabled (see <b>enable_pinpad</b>), because the user would have to input his PIN for every transaction.</p> <p><b>init_sloppy = </b><b></b><i>bool</i><b>;</b></p>
<p>With this setting disabled, the OpenSC PKCS#11 module will initialize the slots available when the application calls C_GetSlotList. With this setting enabled, the slots will also get initialized when C_GetSlotInfo is called (Default: true).</p><p>This setting is a workaround for Java which does not call C_GetSlotList when configured with a static slot instead of slotListIndex.</p> <p><b>user_pin_unblock_style = </b><b></b><i>mode</i><b>;</b></p>
<p>User PIN unblock style <i>mode</i> is one of:</p>
<p>•none (Default): PIN unblock is not possible with PKCS#11 API</p>

<p>•set_pin_in_unlogged_session: C_SetPIN in unlogged session: PUK is passed as the OldPin argument of the C_SetPIN call.</p>

<p>•set_pin_in_specific_context: C_SetPIN in the CKU_SPECIFIC_CONTEXT logged session: PUK is passed as the OldPin argument of the C_SetPIN call.</p>

<p>•init_pin_in_so_session: C_InitPIN in CKU_SO logged session: User PIN 'UNBLOCK' is protected by SOPIN. (PUK == SOPIN).</p>
 <p><b>create_puk_slot = </b><b></b><i>bool</i><b>;</b></p>
<p>Create slot for unblocking PIN with PUK (Default: false). This way PKCS#11 API can be used to login with PUK and change a PIN. May cause problems with some applications like Firefox and Thunderbird.</p>
<p><b>create_slots_for_pins = </b><b></b><i>mode</i>...<b>;</b></p>
<p>Symbolic names of PINs for which slots are created where <i>mode</i> is a list of:</p>
<p>•all (Default): All non-SO-PIN, non-unblocking PINs</p>

<p>•user: The first global or first local PIN</p>

<p>•sign: The second PIN (first local, second global or second local)</p>
<p>Card can contain more then one PINs or more then one on-card application with its own PINs. Normally, to access all of them with the PKCS#11 API a slot has to be created for all of them. Many slots could be annoying for some of widely used application, like FireFox. This configuration parameter allows to select the PIN(s) for which PKCS#11 slot will be created.</p>
<p>Only PINs initialised, non-SO-PIN, non-unblocking are associated with symbolic name.</p>
<p>For the module to simulate the opensc-onepin module behavior the following option <b>create_slots_for_pins = &quot;user&quot;;</b></p> <h2>ENVIRONMENT</h2>
<p><b>OPENSC_CONF</b></p>
<p>Filename for a user defined configuration file</p><p>If this environment variable is not found on Windows, the registry key Software\OpenSC Project\OpenSC\ConfigFile is checked.</p> <p><b>OPENSC_DEBUG</b></p>
<p>See <b>debug = </b><b></b><i>num</i><b>;</b></p>
<p><b>OPENSC_DRIVER</b></p>
<p>See <b>card_drivers = </b><b></b><i>name</i>...<b>;</b></p>
<p><b>CARDMOD_LOW_LEVEL_DEBUG</b></p>
<p>Write minidriver debug information to C:\tmp\md.log, if set to 1.</p><p>If this environment variable is not found on Windows, the registry key Software\OpenSC Project\OpenSC\MiniDriverDebug is checked.</p> <p><b>PIV_EXT_AUTH_KEY</b>, <b>PIV_9A_KEY</b>, <b>PIV_9C_KEY</b>, <b>PIV_9D_KEY</b>, <b>PIV_9E_KEY</b></p>
<p>PIV configuration during initialization with piv-tool.</p>
<p><b>PIV_USE_SM</b>, <b>PIV_PAIRING_CODE</b></p>
<p>PIV configuration during initialization See Configuration Options for PIV Card.</p> <h2>FILES</h2>
<p>/etc/opensc.conf</p>
<p>System-wide configuration file</p>
<p>/usr/share/doc/opensc/opensc.conf</p>
<p>Extended example configuration file</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>German ID card emulator</dd>
</dl>
<p>https://github.com/frankmorgner/vsmartcard/tree/master/virtualsmartcard/npa-example-data</p>
