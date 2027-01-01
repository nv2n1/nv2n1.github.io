---
title: "tpmtool(1)"
name: "tpmtool"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpmtool/"
description: "tpmtool – GnuTLS TPM tool"
---

<p><b>tpmtool</b> - GnuTLS TPM tool</p> <h2>SYNOPSIS</h2>
<p>tpmtool [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><h2>DESCRIPTION</h2>
<p>Program that allows handling cryptographic data from the TPM chip.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>--infile</b>=<i>file</i></dt> 
<dd>Input file.  </dd> 
<dt><b>--outfile</b>=<i>str</i></dt> 
<dd>Output file.  </dd> 
<dt><b>--generate-rsa</b></dt> 
<dd>Generate an RSA private-public key pair. <p>Generates an RSA private-public key pair in the TPM chip. The key may be stored in file system and protected by a PIN, or stored (registered) in the TPM chip flash.</p> </dd> 
<dt><b>--register</b></dt> 
<dd>Any generated key will be registered in the TPM. This option must appear in combination with the following options: generate-rsa.  </dd> 
<dt><b>--signing</b></dt> 
<dd>Any generated key will be a signing key. This option must not appear in combination with any of the following options: legacy. This option must appear in combination with the following options: generate-rsa.  </dd> 
<dt><b>--legacy</b></dt> 
<dd>Any generated key will be a legacy key. This option must not appear in combination with any of the following options: signing. This option must appear in combination with the following options: generate-rsa.  </dd> 
<dt><b>--user</b></dt> 
<dd>Any registered key will be a user key. This option must not appear in combination with any of the following options: system. This option must appear in combination with the following options: register. <p>The generated key will be stored in a user specific persistent storage.</p> </dd> 
<dt><b>--system</b></dt> 
<dd>Any registered key will be a system key. This option must not appear in combination with any of the following options: user. This option must appear in combination with the following options: register. <p>The generated key will be stored in system persistent storage.</p> </dd> 
<dt><b>--pubkey</b>=<i>url</i></dt> 
<dd>Prints the public key of the provided key.  </dd> 
<dt><b>--list</b></dt> 
<dd>Lists all stored keys in the TPM.  </dd> 
<dt><b>--delete</b>=<i>url</i></dt> 
<dd>Delete the key identified by the given URL (UUID).  </dd> 
<dt><b>--test-sign</b>=<i>url</i></dt> 
<dd>Tests the signature operation of the provided object. <p>It can be used to test the correct operation of the signature operation. This operation will sign and verify the signed data.</p> </dd> 
<dt><b>--sec-param</b>=<i>security parameter</i></dt> 
<dd>Specify the security level [low, legacy, medium, high, ultra]. <p>This is alternative to the bits option. Note however that the values allowed by the TPM chip are quantized and given values may be rounded up.</p> </dd> 
<dt><b>--bits</b>=<i>num</i></dt> 
<dd>Specify the number of bits for key generate. This option takes an integer number as its argument.  </dd> 
<dt><b>--inder</b>, <b>--no-inder</b></dt> 
<dd>Use the DER format for keys. The <i>no-inder</i> form will disable the option. <p>The input files will be assumed to be in the portable DER format of TPM. The default format is a custom format used by various TPM tools</p> </dd> 
<dt><b>--outder</b>, <b>--no-outder</b></dt> 
<dd>Use DER format for output keys. The <i>no-outder</i> form will disable the option. <p>The output will be in the TPM portable DER format.</p> </dd> 
<dt><b>--srk-well-known</b></dt> 
<dd>SRK has well known password (20 bytes of zeros).  </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a key that is to be stored in file system use: <br/> <br/>
</p>
<pre>$ tpmtool --generate-rsa --bits 2048 --outfile tpmkey.pem
</pre>
<p>To generate a key that is to be stored in TPM's flash use: <br/> <br/>
</p>
<pre>$ tpmtool --generate-rsa --bits 2048 --register --user
</pre>
<p>To get the public key of a TPM key use: <br/> <br/>
</p>
<pre>$ tpmtool --pubkey tpmkey:uuid=58ad734b-bde6-45c7-89d8-756a55ad1891;storage=user           --outfile pubkey.pem
</pre>
<p>or if the key is stored in the file system: <br/> <br/>
</p>
<pre>$ tpmtool --pubkey tpmkey:file=tmpkey.pem --outfile pubkey.pem
</pre>
<p>To list all keys stored in TPM use: <br/> <br/>
</p>
<pre>$ tpmtool --list
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>p11tool (1), certtool (1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
