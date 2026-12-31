---
title: "pkcs15-profile(5)"
name: "pkcs15-profile"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pkcs15-profile/"
description: "pkcs15-profile – format of profile for pkcs15-init"
---

<p>pkcs15-profile – format of profile for <b>pkcs15-init</b></p> <h2>DESCRIPTION</h2>
<p>The <b>pkcs15-init</b> utility for PKCS #15 smart card personalization is controlled via profiles. When starting, it will read two such profiles at the moment, a generic application profile, and a card specific profile. The generic profile must be specified on the command line, while the card-specific file is selected based on the type of card detected.</p>
<p>The generic application profile defines general information about the card layout, such as the path of the application DF, various PKCS #15 files within that directory, and the access conditions on these files. It also defines general information about PIN, key and certificate objects. Currently, there is only one such generic profile, pkcs15.profile.</p>
<p>The card specific profile contains additional information required during card initialization, such as location of PIN files, key references etc. Profiles currently reside in /usr/share/opensc</p>
<p>Basic PKCS#15 terminology:</p>

<p>1.MF (Master File) is root of the filesystem hierarchy</p>

<p>2.DF(PKCS#15) is directory containing the PKCS#15 files and directories</p>

<p>3.EF(ODF) (Object Directory File) is elementary file containing pointers to other elementary files (PrKDFs, PuKDFs, SKDFs, CDFs, DODFs, AODFs)</p>

<p>4.PrKDF (Private Key Directory File) is elementary file containing pointers to the private keys and additional information about the private keys</p>

<p>5.PubKDF (Public Key Directory File) is elementary file containing pointers to the public keys and additional information about the public keys</p>

<p>6.CDF (Certificate Directory File) is elementary file containing pointers to the certificates and additional information about the certificates</p>

<p>7.EF(TokenInfo) is elementary file with generic information about the card</p>
 <h2>SYNTAX AND SEMANTICS</h2>
<p>The block syntax of profile files is in general similar to the configuration file. The profile file, is composed of blocks, which, in general, have the following format:</p>
 <pre><i>key</i> [, <i>name</i>...] {
	<i>block_contents</i>
}
			</pre> 
<p><i>block_contents</i> is one or more <i>block_item</i>s where a <i>block_item</i> is one of</p>

<p>•# <i>comment string</i></p>

<p>•<i>key</i>[, <i>name</i>...] = <i>value</i>;</p>

<p>•<i>block</i></p>
<p>At the root level, the profile contains several configuration blocks. The block keys are as follows:</p>

<p>•cardinfo: Configuration for general information about card.</p>

<p>•pkcs15: Control for some of the general aspects of the PKCS#15 put onto the card.</p>

<p>•option: Profile options to modify the behavior of profile.</p>

<p>•PIN: Configuration and limits for particular PIN type.</p>

<p>•filesystem: Specification for filesystem that is to be created on the card.</p>

<p>•macros</p>
 <h3>Profile file configuration</h3>
<p><b>Configuration of Card Information</b> <br/>
</p> <p><b>cardinfo { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Configuration for general information about card:</p><p><b>label = </b><b></b><i>name</i><b>;</b></p>
<p>Card label (Default: OpenSC Card).</p>
<p><b>manufacturer = </b><b></b><i>name</i><b>;</b></p>
<p>Card manufacturer (Default: OpenSC Project).</p>
<p><b>min-pin-length = </b><b></b><i>int</i><b>;</b></p>
<p>Minimal length of PIN (Default: 4).</p>
<p><b>max-pin-length = </b><b></b><i>int</i><b>;</b></p>
<p>Maximal length of PIN, should be overridden in the per-card profile (Default: 8).</p>
<p><b>pin-encoding = </b><b></b><i>value</i><b>;</b></p>
<p>Encoding type of PIN. Known parameters:</p>
<p>•BCD: binary-coded decimal</p>

<p>•ascii-numeric: ASCII numerical values</p>

<p>•utf8</p>

<p>•half-nibble-bcd</p>

<p>•iso9564-1</p>
<p>(Default: ascii-numeric).</p> <p><b>pin-pad-char = </b><b></b><i>value</i><b>;</b></p>
<p>Character used for padding the PIN when needed (Default: 0x00).</p>
<p><b>pin-domains = </b><b></b><i>bool</i><b>;</b></p>
<p>Some cards need to keep all their PINs in separate directories. The particular keys in that domain will be put below the DF of the specified PIN. (Default: no)</p> <p><b>Configuration of PKCS#15</b> <br/>
</p> <p><b>pkcs15 { </b><b></b><i>block_contents</i><b> } </b></p>
<p>Control for some of the general aspects of the PKCS#15 put onto the card. Parameters in this block are:</p><p><b>direct-certificates = </b><b></b><i>bool</i><b>;</b></p>
<p>The PKCS#15 system must contain at least one CDF, it contains the certificates directly or references to certificates. This options defines whether the certificates should be put directly in the CDF itself or not (Default: no).</p>
<p><b>encode-df-length = </b><b></b><i>bool</i><b>;</b></p>
<p>Save length of DF into ODF file. Useful if we store certificates directly in the CDF for better better performance and robustness (Default: no).</p>
<p><b>do-last-update = </b><b></b><i>value</i><b>;</b></p>
<p>Store information about last update in the EF(TokenInfo) (Default: yes).</p>
<p><b>pkcs15-id-style = </b><b></b><i>value</i><b>;</b></p>
<p>Method to calculate ID of the crypto objects. Known parameters:</p>
<p>•native: 'E' + number_of_present_objects_of_the_same_type</p>

<p>•mozilla: SHA1(modulus) for RSA</p>

<p>•rfc2459 SHA1(SequenceASN1 of public key components as ASN1 integers)</p><p>(Default: native) 											.sp</p>
<p><b>minidriver-support-style = </b><b></b><i>value</i><b>;</b></p>
<p>Style of pkcs15-init support of minidriver. Known parameters:</p>
<p>•none</p>

<p>•gemalto</p>
<p>(Default: none)</p> <p><b>Configuration of Profile Option</b> <br/>
</p> <p><b>option </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b> .PP The name specifies profile options to modify the behavior of profile, it can be .PP .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . default: option specifies default settings and this block with option is always processed, .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . onepin: option for using 1 user PIN, creation/deletion/generation is controlled by the user PIN and thus by the user (as a result, only 1 user PIN is possible), .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . small option suitable for cards with small memory. .RE .sp .PP The options are used by pkcs15-init tool by --profile name, -p name: .PP .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . pkcs15+default: the default (not needed to specify it) .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . pkcs15+onepin: for the onepin profile option .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . pkcs15+small for the small profile option .RE .sp .PP The option block can contain following sub-blocks:</p> <p><b>macros { block_contents }</b></p>
<p>Macros are specified in form of name = value; pairs.</p>
<p><b>pkcs15 { block_contents }</b></p>
<p>Inner block for configuration of PKCS#15 structure.</p> <p><b>Configuration of PINs</b> <br/>
</p> <p><b>PIN </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b> .PP The name specifies PIN type, it can be .PP .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . pin or user-pin (no need to set file path or reference as it is done dynamically) .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . puk or user-puk .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . sopin or so-pin .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . sopuk or so-puk .RE .sp</p>
<p>Known parameters are:</p><p><b>attempts = </b><b></b><i>int</i><b>;</b></p>
<p>Defines number of attempts for the given PIN (Default: 3).</p>
<p><b>flags = </b><b></b><i>value...</i><b>;</b></p>
<p>Flags define properties of the PIN. Possible flags:</p>
<p>•case-sensitive</p>

<p>•local</p>

<p>•change-disabled</p>

<p>•unblock-disabled</p>

<p>•initialized</p>

<p>•needs-padding</p>

<p>•unblockingPin</p>

<p>•soPin</p>

<p>•disable-allowed</p>

<p>•integrity-protected</p>

<p>•confidentiality-protected</p>

<p>•exchangeRefData</p>
<p>(Default: local,initialized,needs-padding).</p> <p><b>auth-id = </b><b></b><i>value</i><b>;</b></p>
<p>Value used for auth ID (Default: 0).</p>
<p><b>min-length = </b><b></b><i>int</i><b>;</b></p>
<p>Minimal length of PIN (Default: value min-pin-length set in cardinfo block).</p>
<p><b>max-length = </b><b></b><i>int</i><b>;</b></p>
<p>Maximal length of PIN (Default: value max-pin-length set in cardinfo block).</p>
<p><b>reference = </b><b></b><i>int</i><b>;</b></p>
<p>Value of reference of the PIN (Default: set in particular card driver).</p>
<p><b>file = </b><b></b><i>name</i><b>;</b></p>
<p>File with PIN, obsolete option (Default: None).</p>
<p><b>offset = </b><b></b><i>int</i><b>;</b></p>
<p>Offset of PIN in PIN file, obsolete option (Default: 0).</p>
<p><b>encoding = </b><b></b><i>value</i><b>;</b></p>
<p>Encoding type of PIN. Possible values:</p>
<p>•BCD</p>

<p>•ascii-numeric</p>

<p>•utf8</p>

<p>•half-nibble-bcd</p>

<p>•iso9564-1</p>
<p>(Default: value pin-encoding set in cardinfo block).</p> <p><b>stored-length = </b><b></b><i>int</i><b>;</b></p>
<p>(Default: value max-pin-length set in cardinfo block).</p>
<p><b>max-unlocks = </b><b></b><i>int</i><b>;</b></p>
<p>(Default: 0).</p> <p>Values in this block can be set by macros. That allows to specify the particular values with the usage of option.</p> <p><b>Configuration of Filesystem</b> <br/>
</p>
<p><b>filesystem {</b> <b>					</b><b></b><i>block_contents</i><b></b> <b>					}</b> <b>				</b>.PP This block contains the specification for filesystem that is to be created on the card. The filesystem consists of several nested blocks representing DF and EF files. When the DFs or EFs are specified in card specific profile, this is added to the file system info specified in the main profile.</p><p><b>EF </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b> .PP This block defines elementary file in PKCS#15 file hierarchy. The name can be one of: .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-TokenInfo .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-ODF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-UnusedSpace .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-PRKDF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-PUKDF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-PUKDF-TRUSTED .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-SKDF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-CDF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-CDF-TRUSTED .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-CDF-USEFUL .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-DODF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-AODF .RE .sp .PP The EF block can contain:</p> <p><b>type = </b><b></b><i>EF</i><b>;</b></p>
<p>Type must match type of file.</p>
<p><b>acl = </b><b></b><i>value</i><b>;</b></p>
<p>Value of ACL (Access Control List) (Default: NONE)</p>
<p><b>file-id = </b><b></b><i>EF</i><b>;</b></p>
<p>File ID, relative path.</p>
<p><b>structure = </b><b></b><i>value</i><b>;</b></p>
<p>File structure is one of:</p>
<p>•TRANSPARENT</p>

<p>•LINEAR-FIXED</p>

<p>•LINEAR-FIXED-TLV</p>

<p>•LINEAR-VARIABLE</p>

<p>•LINEAR-VARIABLE-TLV</p>

<p>•CYCLIC</p>

<p>•CYCLIC-TLV</p>
 <p><b>DF </b><b></b><i>name</i><b> { </b><b></b><i>block_contents</i><b> } </b> .PP This block defines directory file in PKCS#15 file hierarchy. The name can be one of: .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . MF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . PKCS15-AppDF .RE .sp .RS 4 .ie n  • . .el  .sp -1 .IP • 2.3 . Special cases for those DFs handled separately by the PKCS15 logic .RE .sp .PP The DF block can contain:</p> <p><b>type = </b><b></b><i>DF</i><b>;</b></p>
<p>Type must match type of file.</p>
<p><b>path = </b><b></b><i>value</i><b>;</b></p>
<p>Specification of path of the directory file.</p>
<p><b>file-id = </b><b></b><i>value</i><b>;</b></p>
<p>File ID, relative path.</p>
<p><b>aid = </b><b></b><i>value</i><b>;</b></p>
<p>Value of AID, in XX:XX:XX:...:XX:XX:XX notation.</p>
<p><b>acl = </b><b></b><i>value</i><b>;</b></p>
<p>Type must match type of file.</p>
<p><b>size = </b><b></b><i>int</i><b>;</b></p>
<p>Size of the file in bytes.</p>
<p><b>EF </b><b></b><i>name</i><b> { block_contents }</b></p>
<p>Block specifying nested elementary file.</p>
<p>Typically, the root DF is MF.</p>
<p>It is mandatory that profile file contains DF entry for MF (Master File). Otherwise the profile file is incomplete and cannot be used.</p> <p>The DF can contain other DF or MF blocks. For examples how the filesystem structure may look like, please refer to pkcs15.profile or any other present profile file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkcs15-init/">pkcs15-init</a></b>(1), <b><a href="/docs/linux/man/1-pkcs15-crypt/">pkcs15-crypt</a></b>(1)</p>
