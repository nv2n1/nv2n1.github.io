---
title: "srktool(1)"
name: "srktool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srktool/"
description: "srktool – generate SRK Table and eFuse hash for secure boot on NXP i.MX processors (HAB4 and AHAB)"
---

<p>srktool – generate SRK Table and eFuse hash for secure boot on NXP i.MX processors (HAB4 and AHAB)</p> <h2>SYNOPSIS</h2>
<p>srktool --ahab_ver [version] --table file --efuses file --digest algo --sign_digest algo --certs certs,... [--fuse_format format] [--license] [--version] [--verbose]</p><p>srktool --hab_ver 4 --table file --efuses file --digest sha256 --certs certs,... [--fuse_format format] [--license] [--version] [--verbose]</p><h2>NOTE</h2>
<p>This manpage is a short description of NXP <b>srktool</b>. For a detailed discussion refer to the Code Signing Tool User Guide UG10106, sections 4 and 5.2. The user guide can be obtained from www.nxp.com and is excluded from Debian for copyright reasons.</p> <h2>DESCRIPTION</h2>
<p><b>srktool</b> is a utility for generating Super Root Key (SRK) tables and eFuse hash binaries required for enabling secure boot on NXP i.MX SoCs using either HAB4 or AHAB mechanisms.</p>
<p>It processes up to four X.509 certificates (PEM or DER encoded), and produces a binary SRK table and a corresponding hash file suitable for programming into fuses.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--ahab_ver</b> [<i>version</i>]</dt> 
<dd>Target platform uses AHAB (Advanced High Assurance Boot), e.g., i.MX 8/8X/8ULP series. <p>Takes an optional version argument which can be one of</p> </dd>
</dl> <ul> <li><b>1</b>: legacy (default)</li> <li><b>2</b>: hybrid</li>
</ul> 
<dl> 
<dt><b>-h</b>, <b>--hab_ver</b> <i>version</i></dt> 
<dd>Target platform uses HAB (High Assurance Boot), e.g. i.MX 6. The version must be set to <b>4</b>.</dd> 
<dt><b>-t</b>, <b>--table</b> <i>file</i></dt> 
<dd>Output file path for the generated SRK table.</dd> 
<dt><b>-e</b>, <b>--efuses</b> <i>file</i></dt> 
<dd>Output file path for the generated eFuse binary containing the SRK table hash.</dd> 
<dt><b>-d</b>, <b>--digest</b> <i>digestalg</i></dt> 
<dd>Digest algorithm used to compute the SRK table hash. This is required for both AHAB and HAB4. <p>For AHAB 1 (legacy), one of:</p> </dd>
</dl> <ul> <li><b>sha512</b>: supported in i.MX 8/8X and is the default.</li> <li><b>sha256</b>: supported in i.MX 8ULP.</li>
</ul> <p>For AHAB 2 (hybrid), only <b>sha512</b> is supported.</p>
<p>For HAB4, only <b>sha256</b> is supported.</p> <dl> 
<dt><b>-s</b>, <b>--sign_digest</b> <i>digestalg</i></dt> 
<dd>Signature digest algorithm used to sign the SRK certificates. One of: <b>sha256</b>, <b>sha384</b>, <b>sha512</b> <p>This option is only valid for AHAB.</p> </dd> 
<dt><b>-c</b>, <b>--certs</b> <i>cert1</i>[,<i>cert2</i>,...,<i>cert4</i>]</dt> 
<dd>Comma-separated list of up to 4 X.509 certificate files (PEM or DER).</dd>
</dl> <ul> <li>PEM or DER format supported</li> <li>No whitespace allowed between filenames</li> <li>For HAB4: Prefix a cert with &quot;%&quot; to include only its public key hash instead of the full key</li>
</ul> 
<dl> 
<dt><b>-f</b>, <b>--fuse_format</b> <i>format</i></dt> 
<dd>Optional fuse data output format:</dd>
</dl> <ul> <li><b>0</b>: 8 fuses per word (e.g., &quot;00 00 00 0a 00 00 00 01 ...&quot;)</li> <li><b>1</b>: 32 fuses per word (default; e.g., &quot;0a 01 ff 8e&quot;)</li>
</ul> 
<dl> 
<dt><b>-l</b>, <b>--license</b></dt> 
<dd>Print license information and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the tool version and exit.</dd> 
<dt><b>-b</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd>
</dl> <h2>EXAMPLES</h2> <h3>AHAB Example</h3>
<p>Generate an AHAB-compatible SRK table and eFuse file with SHA-512 digest and certificate signatures using SHA-384:</p>

<pre>  srktool --ahab_ver \
          --digest sha512 --sign_digest sha384 \
          --table srk_table.bin --efuses srk_fuse.bin \
          --certs srk1.pem,srk2.pem,srk3.pem
</pre> <h3>HAB4 Example</h3>
<p>Generate a HAB4-compatible SRK table using SHA-256 and a mix of full and digest-style certificates:</p>

<pre>  srktool --hab_ver 4 --digest sha256 \
          --table srk_table.bin --efuses srk_fuse.bin \
          --certs srk1.pem,srk2.pem,%srk3.pem
</pre> <h2>SEE ALSO</h2>
<p><b>cst</b>(1), ahab_pki_tree, hab4_pki_tree</p>
