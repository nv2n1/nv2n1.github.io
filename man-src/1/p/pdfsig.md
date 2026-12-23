---

title: "pdfsig(1)"
name: "pdfsig"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfsig/"
description: "pdfsig – Portable Document Format (PDF) digital signatures tool"
---

<p>pdfsig – Portable Document Format (PDF) digital signatures tool</p> <h2>SYNOPSIS</h2>
<pre><code>pdfsig [options] [PDF-file] [Output-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>pdfsig</b> verifies the digital signatures in a PDF document. It also displays the identity of each signer (commonName field and full distinguished name of the signer certificate), the time and date of the signature, the hash algorithm used for signing, the type of the signature as stated in the PDF and the signed ranges with a statement wether the total document is signed. It can also sign PDF documents (options -add-signature or -sign).</p>
<p>pdfsig uses the trusted certificates stored either in the Network Security Services (NSS) Database or in GnuPG's S/MIME system (gpgsm).</p>
<p>pdfsig also uses the Online Certificate Status Protocol (OCSP) (refer to http://en.wikipedia.org/wiki/Online_Certificate_Status_Protocol) to look up the certificate online and check if it has been revoked (unless -no-ocsp has been specified).</p>
<p>If the NSS backend is used, the NSS Database is searched for in the following locations:</p>
<dl> 
<dt>1</dt> 
<dd>If the -nssdir option is specified, the directory specified by this option.</dd> 
<dt>2</dt> 
<dd>The NSS Certificate database in the default Firefox profile. i.e. $HOME/.mozilla/firefox/*.default*.</dd> 
<dt>3</dt> 
<dd>System’s NSS Certificate database in /etc/pki/nssdb.</dd> 
<dt>4</dt> 
<dd>User’s NSS Certificate database in $HOME/.pki/nssdb.</dd>
</dl>
<p>If the GPG backend is used, the S/MIME certificate is read from $GNUPGHOME, defaulting to $HOME/.gnupg</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nssdir [prefix]directory</b></dt> 
<dd>Specify the database directory containing the certificate and key database files. See <a href="/docs/linux/man/1-certutil/">certutil</a>(1) -d option for details of the prefix. If not specified the other search locations described in <b>DESCRIPTION</b> are used.</dd> 
<dt><b>-nss-pwd password</b></dt> 
<dd>Specify the password needed to access the NSS database (if any).</dd> 
<dt><b>-nocert</b></dt> 
<dd>Do not validate the certificate.</dd> 
<dt><b>-no-ocsp</b></dt> 
<dd>Do not perform online OCSP certificate revocation check (local Certificate Revocation Lists (CRL) are still used).</dd> 
<dt><b>-assert-signer fpr_or_file</b></dt> 
<dd>This option checks whether the signature covering the full document been made with the specified key. The key is either specified as a fingerprint or a file listing fingerprints. The fingerprint must be given or listed in compact format (no colons or spaces in between). If fpr_or_file specifies a file, empty lines are ignored as well as all lines starting with a hash sign. Only available for GnuPG backend</dd> 
<dt><b>-no-appearance</b></dt> 
<dd>Do not add appearance information when signing existing fields (signer name and date).</dd> 
<dt><b>-aia</b></dt> 
<dd>Enable the use of Authority Information Access (AIA) extension to fetch missing certificates to build the certificate chain.</dd> 
<dt><b>-dump</b></dt> 
<dd>Dump all signatures into current directory in their native format. Most likely it is either a unpadded or zero-padded CMS/PKCS7 bundle.</dd> 
<dt><b>-add-signature</b></dt> 
<dd>Add a new signature to the document.</dd> 
<dt><b>-new-signature-field-name name</b></dt> 
<dd>Specifies the field name to be used when adding a new signature. A random ID will be used by default.</dd> 
<dt><b>-sign field</b></dt> 
<dd>Sign the document in the specified signature field present in the document (must be unsigned). Field can be specified by field name (string) or the n-th signature field in the document (integer).</dd> 
<dt><b>-nick nickname</b></dt> 
<dd>Use the certificate with the given nickname for signing (NSS backend). If nickname starts with pkcs11:, it's treated as PKCS#11 URI (NSS backend). If the nickname is given as a fingerprint, it will be the certificate used (GPG backend)</dd> 
<dt><b>-backend backend</b></dt> 
<dd>Use the specified backeng for cryptographic signatures</dd> 
<dt><b>-kpw password</b></dt> 
<dd>Use the given password for the signing key (this might be missing if the key isn't password protected).</dd> 
<dt><b>-digest algorithm</b></dt> 
<dd>Use the given digest algorithm for signing (default: SHA256).</dd> 
<dt><b>-reason reason</b></dt> 
<dd>Set the given reason string for the signature (default: no reason set).</dd> 
<dt><b>-enable-pgp</b></dt> 
<dd>Enable pgp signatures in the GnuPG backend. Only available for GnuPG backend.</dd> 
<dt><b>-etsi</b></dt> 
<dd>Create a signature of type ETSI.CAdES.detached instead of adbe.pkcs7.detached.</dd> 
<dt><b>-list-nicks</b></dt> 
<dd>List available nicknames in the NSS database.</dd> 
<dt><b>-list-backends</b></dt> 
<dd>List available backends for cryptographic signatures</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pdfsig signed_file.pdf</dt> 
<dd>Displays signature info for signed_file.pdf.</dd> 
<dt>pdfsig input.pdf output.pdf -add-signature -nss-pwd password -nick my-cert -reason 'for fun!'</dt> 
<dd>Creates a new pdf named output.pdf with the contents of input.pdf signed by the 'my-cert' certificate.</dd> 
<dt>pdfsig input.pdf output.pdf -add-signature -nss-pwd password -nick 'pkcs11:token=smartcard0;object=Second%20certificate;type=cert'</dt> 
<dd>Same, but uses a PKCS#11 URI as defined in IETF RFC 7512 to select the certificate to be used for signing.</dd> 
<dt>pdfsig input.pdf output.pdf -sign 0 -nss-pwd password -nick my-cert -reason 'for fun!'</dt> 
<dd>Creates a new pdf named output.pdf with the contents of input.pdf signed by the 'my-cert' certificate. input.pdf must have an already existing un-signed signature field.</dd>
</dl> <h2>AUTHOR</h2>
<p>The pdfsig software and documentation are copyright 1996-2004 Glyph &amp; Cog, LLC and copyright 2005-2015 The Poppler Developers - http://poppler.freedesktop.org</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1) <b><a href="/docs/linux/man/1-certutil/">certutil</a></b>(1)</p>
