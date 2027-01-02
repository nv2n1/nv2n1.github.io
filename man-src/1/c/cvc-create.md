---
title: "cvc-create(1)"
name: "cvc-create"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvc-create/"
description: "cvc-create – manual page for cvc-create 1.1.2"
---

<p>cvc-create – manual page for cvc-create 1.1.2</p> <h2>SYNOPSIS</h2>
<pre><code>cvc-create [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Create a card verifiable certificate</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>--out-cert</b>=<i>FILENAME</i></dt> 
<dd>Where to save the certificate (default=`CHR.cvcert')</dd> 
<dt><b>--role</b>=<i>ENUM</i></dt> 
<dd>The terminal's role (possible values=&quot;cvca&quot;, &quot;dv_domestic&quot;, &quot;dv_foreign&quot;, &quot;terminal&quot;)</dd> 
<dt><b>--type</b>=<i>STRING</i></dt> 
<dd>Type of the terminal. Known values are &quot;at&quot; (Authentication Terminal), &quot;is&quot; (Inspection System), &quot;st&quot; (Signature Terminal), &quot;derived_from_signer&quot; (uses the the signer's CVC type), any other value is interpreted as object identifier. (default=`derived_from_signer')</dd> 
<dt><b>--chat</b>=<i>HEXSTRING</i></dt> 
<dd>Raw Card Holder Authorization Template (CHAT). This option will overwrite any terminal specific effective authorization (see options for AT/IS/ST).</dd> 
<dt><b>--issued</b>=<i>YYMMDD</i></dt> 
<dd>Date the certificate was issued (default=`today')</dd> 
<dt><b>--expires</b>=<i>YYMMDD</i></dt> 
<dd>Date until the certicate is valid</dd> 
<dt><b>--sign-with</b>=<i>FILENAME</i></dt> 
<dd>Private key for signing the new certificate</dd> 
<dt><b>--scheme</b>=<i>ENUM</i></dt> 
<dd>Signature scheme that the new terminal will use (possible values=&quot;ECDSA_SHA_1&quot;, &quot;ECDSA_SHA_224&quot;, &quot;ECDSA_SHA_256&quot;, &quot;ECDSA_SHA_384&quot;, &quot;ECDSA_SHA_512&quot;, &quot;RSA_v1_5_SHA_1&quot;, &quot;RSA_v1_5_SHA_256&quot;, &quot;RSA_v1_5_SHA_512&quot;, &quot;RSA_PSS_SHA_1&quot;, &quot;RSA_PSS_SHA_256&quot;, &quot;RSA_PSS_SHA_512&quot;)</dd>
<dd>Mode: csr</dd> 
 
<dd>The properties of the certificate are derived from the given signing request.</dd></dl>
<dl> 
<dt><b>--csr</b>=<i>FILENAME</i></dt> 
<dd>Certificate signing request with the attributes</dd>
<dd>Mode: manual</dd> 
 
<dd>The properties of the certificate are derived from the command line switches.</dd></dl>
<dl> 
<dt><b>--chr</b>=<i>CCH</i>...HSSSSS</dt> 
<dd>Certificate holder reference (2 characters ISO 3166-1 ALPHA-2 country code, 0-9 characters ISO/IEC 8859-1 holder mnemonic, 5 characters ISO/IEC 8859-1 numeric or alphanumeric sequence number)</dd> 
<dt><b>--sign-as</b>=<i>FILENAME</i></dt> 
<dd>CV certificate of the entity signing the new certificate (default=`self signed')</dd> 
<dt><b>--key</b>=<i>FILENAME</i></dt> 
<dd>Private key of the Terminal (default=`derived from signer')</dd> 
<dt><b>--out-key</b>=<i>FILENAME</i></dt> 
<dd>Where to save the derived private key (default=`CHR.pkcs8')</dd>
</dl> <h3>Options for an Authentication Terminal (AT):</h3>
<dl> 
<dt><b>--out-desc</b>=<i>FILENAME</i></dt> 
<dd>Where to save the encoded certificate description (default=`CHR.desc')</dd> 
<dt><b>--cert-desc</b>=<i>FILENAME</i></dt> 
<dd>Terms of usage as part of the certificate description (*.txt, *.html or *.pdf)</dd> 
<dt><b>--issuer-name</b>=<i>STRING</i></dt> 
<dd>Name of the issuer of this certificate (certificate description)</dd> 
<dt><b>--issuer-url</b>=<i>URL</i></dt> 
<dd>URL that points to informations about the issuer of this certificate (certificate description)</dd> 
<dt><b>--subject-name</b>=<i>STRING</i></dt> 
<dd>Name of the holder of this certificate (certificate description)</dd> 
<dt><b>--subject-url</b>=<i>URL</i></dt> 
<dd>URL that points to informations about the subject of this certificate (certificate description)</dd> 
<dt><b>--write-dg17</b></dt> 
<dd>Allow writing DG 17 (Normal Place of Residence) (default=off)</dd> 
<dt><b>--write-dg18</b></dt> 
<dd>Allow writing DG 18 (Community ID) (default=off)</dd> 
<dt><b>--write-dg19</b></dt> 
<dd>Allow writing DG 19 (Residence Permit I) (default=off)</dd> 
<dt><b>--write-dg20</b></dt> 
<dd>Allow writing DG 20 (Residence Permit II) (default=off)</dd> 
<dt><b>--write-dg21</b></dt> 
<dd>Allow writing DG 21 (Optional Data) (default=off)</dd> 
<dt><b>--at-rfu32</b></dt> 
<dd>Allow RFU R/W Access bit 32 (default=off)</dd> 
<dt><b>--at-rfu31</b></dt> 
<dd>Allow RFU R/W Access bit 31 (default=off)</dd> 
<dt><b>--at-rfu30</b></dt> 
<dd>Allow RFU R/W Access bit 30 (default=off)</dd> 
<dt><b>--at-rfu29</b></dt> 
<dd>Allow RFU R/W Access bit 29 (default=off)</dd> 
<dt><b>--read-dg1</b></dt> 
<dd>Allow reading DG 1 (Document Type) (default=off)</dd> 
<dt><b>--read-dg2</b></dt> 
<dd>Allow reading DG 2 (Issuing State) (default=off)</dd> 
<dt><b>--read-dg3</b></dt> 
<dd>Allow reading DG 3 (Date of Expiry) (default=off)</dd> 
<dt><b>--read-dg4</b></dt> 
<dd>Allow reading DG 4 (Given Names) (default=off)</dd> 
<dt><b>--read-dg5</b></dt> 
<dd>Allow reading DG 5 (Family Names) (default=off)</dd> 
<dt><b>--read-dg6</b></dt> 
<dd>Allow reading DG 6 (Religious/Artistic Name) (default=off)</dd> 
<dt><b>--read-dg7</b></dt> 
<dd>Allow reading DG 7 (Academic Title) (default=off)</dd> 
<dt><b>--read-dg8</b></dt> 
<dd>Allow reading DG 8 (Date of Birth) (default=off)</dd> 
<dt><b>--read-dg9</b></dt> 
<dd>Allow reading DG 9 (Place of Birth) (default=off)</dd> 
<dt><b>--read-dg10</b></dt> 
<dd>Allow reading DG 10 (Nationality) (default=off)</dd> 
<dt><b>--read-dg11</b></dt> 
<dd>Allow reading DG 11 (Sex) (default=off)</dd> 
<dt><b>--read-dg12</b></dt> 
<dd>Allow reading DG 12 (Optional Data) (default=off)</dd> 
<dt><b>--read-dg13</b></dt> 
<dd>Allow reading DG 13 (default=off)</dd> 
<dt><b>--read-dg14</b></dt> 
<dd>Allow reading DG 14 (default=off)</dd> 
<dt><b>--read-dg15</b></dt> 
<dd>Allow reading DG 15 (default=off)</dd> 
<dt><b>--read-dg16</b></dt> 
<dd>Allow reading DG 16 (default=off)</dd> 
<dt><b>--read-dg17</b></dt> 
<dd>Allow reading DG 17 (Normal Place of Residence) (default=off)</dd> 
<dt><b>--read-dg18</b></dt> 
<dd>Allow reading DG 18 (Community ID) (default=off)</dd> 
<dt><b>--read-dg19</b></dt> 
<dd>Allow reading DG 19 (Residence Permit I) (default=off)</dd> 
<dt><b>--read-dg20</b></dt> 
<dd>Allow reading DG 20 (Residence Permit II) (default=off)</dd> 
<dt><b>--read-dg21</b></dt> 
<dd>Allow reading DG 21 (Optional Data) (default=off)</dd> 
<dt><b>--install-qual-cert</b></dt> 
<dd>Allow installing qualified certificate (default=off)</dd> 
<dt><b>--install-cert</b></dt> 
<dd>Allow installing certificate (default=off)</dd> 
<dt><b>--pin-management</b></dt> 
<dd>Allow PIN management (default=off)</dd> 
<dt><b>--can-allowed</b></dt> 
<dd>CAN allowed (default=off)</dd> 
<dt><b>--privileged</b></dt> 
<dd>Privileged terminal (default=off)</dd> 
<dt><b>--rid</b></dt> 
<dd>Allow restricted identification (default=off)</dd> 
<dt><b>--verify-community</b></dt> 
<dd>Allow community ID verification (default=off)</dd> 
<dt><b>--verify-age</b></dt> 
<dd>Allow age verification (default=off)</dd>
</dl> <h3>Options for a Signature Terminal (ST):</h3>
<dl> 
<dt><b>--st-rfu5</b></dt> 
<dd>Allow RFU bit 5 (default=off)</dd> 
<dt><b>--st-rfu4</b></dt> 
<dd>Allow RFU bit 4 (default=off)</dd> 
<dt><b>--st-rfu3</b></dt> 
<dd>Allow RFU bit 3 (default=off)</dd> 
<dt><b>--st-rfu2</b></dt> 
<dd>Allow RFU bit 2 (default=off)</dd> 
<dt><b>--gen-qualified-sig</b></dt> 
<dd>Generate qualified electronic signature (default=off)</dd> 
<dt><b>--gen-sig</b></dt> 
<dd>Generate electronic signature (default=off)</dd>
</dl> <h3>Options for an Inspection System (IS):</h3>
<dl> 
<dt><b>--read-eid</b></dt> 
<dd>Read access to eID application (Deprecated) (default=off)</dd> 
<dt><b>--is-rfu4</b></dt> 
<dd>Allow RFU bit 4 (default=off)</dd> 
<dt><b>--is-rfu3</b></dt> 
<dd>Allow RFU bit 3 (default=off)</dd> 
<dt><b>--is-rfu2</b></dt> 
<dd>Allow RFU bit 2 (default=off)</dd> 
<dt><b>--read-iris</b></dt> 
<dd>Read access to ePassport application: DG 4 (Iris) (default=off)</dd> 
<dt><b>--read-finger</b></dt> 
<dd>Read access to ePassport application: DG 3 (Fingerprint) (default=off)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Frank Morgner &lt;frankmorgner@gmail.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/frankmorgner/openpace/issues</p>
