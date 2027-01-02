---
title: "winpr-makecert3(1)"
name: "winpr-makecert3"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winpr-makecert3/"
description: "winpr-makecert – A tool to create X.509 certificates."
---

<p>winpr-makecert – A tool to create X.509 certificates.</p> <h2>SYNOPSIS</h2>
<pre><code>winpr-makecert [-rdp] [-silent] [-live] [-format { crt | pem | pfx }] [-p password] [-n common_name] [-y years] [-m months] [-len length] [-# serial] [-a { md5 | sha1 | sha256 | s384 | sha512 }] [-path outputpath] [outputname]</code></pre><h2>DESCRIPTION</h2>
<p><b>winpr-makecert</b> is a tool for generating X.509 certificates modeled after the Windows command MakeCert. winpr-makecert aims to be command line compatible with MakeCert however not all options are supported or implemented yet.</p>
<p>Unimplemented features are not described here. They are marked as &quot;Unsupported&quot; in winpr-makecerts help.</p>
<p>In contrast to it's Windows counterpart winpr-makecert does, unless the <b>-live</b> option is given, always creates and save a certificate. If <i>outputname</i> isn't set it is tried to determine the host name of the computer the command is run on. <br/> <b>Warning:</b> if the file already exists it will be overwritten without asking.</p>
<p>Without further options the generated certificates have the following properties:</p>
<p>* 2048 bit long <br/> * sha256 as hash algorithm <br/> * the detected host name is used as common name <br/> * a time stamp is used as serial number <br/> * validity period of one year <br/> * saved in the current working directory in crt format</p> <h2>OPTIONS</h2>
<dl> 
<dt>-rdp</dt> 
<dd>Dummy parameter. Can be used to quickly generate a certificate with default properties without specifying any further parameters.</dd> 
<dt>-silent</dt> 
<dd>Don't print the generated certificate to stdout.</dd> 
<dt>-f format</dt> 
<dd>Three formats are supported: crt, pem and pfx. <br/> <i>crt</i> outputs the key and the certificate in a separate file each with the file endings .key and .crt. <br/> <i>pem</i> outputs the key and certificate into a single file with the file ending pem. <br/> And <i>pfx</i> outputs key and certificate into a pkcs12 file with the ending .pfx.</dd> 
<dt>-p password</dt> 
<dd>Password to use if the pfx format is used as format.</dd> 
<dt>-live</dt> 
<dd>Don't write the key/certificate to disk. When used from the command line this can be thought as &quot;dummy&quot; mode.</dd> 
<dt>-n common_name</dt> 
<dd>The common name to use in the certificate.</dd> 
<dt>-m months</dt> 
<dd>Validity period in months (multiple of 31 days, not clanendar months).</dd> 
<dt>-y years</dt> 
<dd>Validity period in years (365 days, leap years not accounted). If months and years are specified the specified the values are accumulated.</dd> 
<dt>-len length</dt> 
<dd>Key length in bits to use.</dd> 
<dt>-a { <i>md5</i> | <i>sha1</i> | <i>sha256</i> | <i>s384</i> | <i>sha512</i> }</dt> 
<dd>The hashing algorithm to use.</dd> 
<dt>-# serial</dt> 
<dd>The serial number to use for the certificate.</dd> 
<dt>-path</dt> 
<dd>A directory where the certificate should be created in.</dd> 
<dt>outputname</dt> 
<dd>The base name of the created file(s). A suffix, the format specific suffix is appended to this name.</dd>
</dl> <h2>EXAMPLES</h2>
<p>winpr-makecert -rdp</p>
<p>Creates a certificate with the default properties, saved to a file in the current working directory in crt format named like the host. If the host is named freerdp the created files are called freerdp.key and freerdp.crt.</p>

<p>winpr-makecert -len 4096 -a sha384 -path /tmp -# 22 -m 144 -y 1 -format crt mycert</p>
<p>The command above creates the file /tmp/mycert.pem containing a key and a certificate with a length of 4096. It will use sha384 as hash algorithm. The certificate has the serial number 22 and is valid for 12 years (144 months).</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Otherwise.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MakeCert help page ⟨URL: https://msdn.microsoft.com/library/windows/desktop/aa386968.aspx ⟩</p>
 <h2>AUTHOR</h2>
<p>FreeRDP &lt;team@freerdp.com&gt;</p>
