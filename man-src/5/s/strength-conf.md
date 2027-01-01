---
title: "strength.conf(5)"
name: "strength-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-strength-conf/"
description: "strength.conf – Configuration file for openCryptoki strength configuration."
---

<p>strength.conf – Configuration file for openCryptoki strength configuration.</p>
 <h2>DESCRIPTION</h2>
<p>openCryptoki uses a strength configuration file at /etc/opencryptoki/strength.conf</p>
<p>This configuration file allows users to configure openCryptoki cryptographic key strength determination based on key attributes. This file is required by openCryptoki.</p>
 <h2>SYNTAX</h2>
<p>This file starts with a version specification of the form <b>version strength-0</b> followed by the definition of various strengths.</p>

<p>Each strength definition is composed of a strength, brackets and key-value pairs.</p>
<p> <br/> strength number <br/> { <br/> ... <br/> }</p>
<p>Supported numbers are 112, 128, 192, and 256 representing the corresponding strength in bits.</p>
<p>Note: These definitions are optional. If a definition is missing, no key can have the strength. If no strength definition is present, all keys will have strength 0.</p>
<p>More than one key-value pair may be used within a strength description.</p>
<p>A key-value pair is composed of <b>keyword = value</b> where <b>value</b> is an unsigned number.</p>
<p>The following keywords are valid:</p>

<dl> 
<dt><b>MOD_EXP</b></dt> 
<dd>Specifies the minimum number of bits required for RSA moduli, and DH and DSA primes such that the corresponding key is of the currently defined strength. <p>Note: This key-value pair is optional. If not present, no RSA, DH, or DSA key can have the currently defined strength.</p> </dd> 
<dt><b>ECC</b></dt> 
<dd>Specifies the minimum number of bits in the prime field of the elliptic curve such that the corresponding key is of the currently defined strength. <p>Note: This key-value pair is optional. If not present, no EC key can have the currently defined strength.</p> </dd> 
<dt><b>SYMMETRIC</b></dt> 
<dd>Specifies the minimum number of bits required for symmetric keys such that the corresponding key is of the currently defined strength. <p>Note: This key-value pair is optional. If not present, no symmetric key can have the currently defined strength.</p> </dd> 
<dt><b>digest</b></dt> 
<dd>Specifies the minimum size in bits of digest outputs required by the currently defined strength. <p>Note: This key-value pair is optional. If not present, this strength definition does not constrain the size of digests.</p> </dd> 
<dt><b>signature</b></dt> 
<dd>Specifies the minimum size in bits of signatures required by the currently defined strength. <p>Note: This key-value pair is optional. If not present, this strength definition does not constrain the size of signatures.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>The strength configuration file has to be owned by <b>root:pkcs11</b>, have mode 0640, and be parsable. Otherwise, openCryptoki will return <b>CKR_FUNCTION_FAILED</b> on <b>C_Initialize</b> and log a corresponding message to syslog detailing the reason why the strength configuration could not be used. In this case, fix the problem described in syslog to be able to use openCryptoki again.</p>

<p>The pound sign ('#') is used to indicate a comment. Both the comment character and any text after it, up to the end of the line, are ignored. The comment character can be used at the beginning of a line (including before the file version specification), after a value, and before and after the braces.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b>strength.conf</b>(5),</dt> 
 
<dt><b><a href="/docs/linux/man/7-opencryptoki/">opencryptoki</a></b>(7),</dt> 
 
<dt>/usr/share/doc/opencryptoki/strength-example.conf</dt> 

</dl>
