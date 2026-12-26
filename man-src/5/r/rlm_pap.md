---
title: "rlm_pap(5)"
name: "rlm_pap"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_pap/"
description: "rlm_pap – FreeRADIUS Module"
---

<p>rlm_pap – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_pap</i> module authenticates RADIUS Access-Request packets that contain a User-Password attribute. The module should also be listed last in the <i>authorize</i> section, so that it can set the Auth-Type attribute as appropriate.</p>
<p>When a RADIUS packet contains a clear-text password in the form of a User-Password attribute, the <i>rlm_pap</i> module may be used for authentication. The module requires a &quot;known good&quot; password, which it uses to validate the password given in the RADIUS packet. That &quot;known good&quot; password must be supplied by another module (e.g. <i>rlm_files</i>, <i>rlm_ldap</i>, etc.), and is usually taken from a database.</p> <h2>CONFIGURATION</h2>
<p>The only configuration item is:</p>
<dl> 
<dt>normalise</dt> 
<dd>The default is &quot;yes&quot;. This means that the module will try to automatically detect passwords that are hex- or base64-encoded and decode them back to their binary representation. However, some clear text passwords may be erroneously converted. Setting this to &quot;no&quot; prevents that conversion.</dd>
</dl> <h2>USAGE</h2>
<p>The module looks for the Password-With-Header control attribute to find the &quot;known good&quot; password. The attribute value comprises the header followed immediately by the password data. The header is given by the following table.</p>
 <pre>Header       Attribute           Description
------       ---------           -----------
{clear}      Cleartext-Password  Clear-text passwords
{cleartext}  Cleartext-Password  Clear-text passwords
{crypt}      Crypt-Password      Unix-style &quot;crypt&quot;ed passwords
{md5}        MD5-Password        MD5 hashed passwords
{base64_md5} MD5-Password        MD5 hashed passwords
{smd5}       SMD5-Password       MD5 hashed passwords, with a salt
{sha}        SHA-Password        SHA1 hashed passwords
             SHA1-Password       SHA1 hashed passwords
{ssha}       SSHA-Password       SHA1 hashed passwords, with a salt
{sha2}       SHA2-Password       SHA2 hashed passwords
{sha224}     SHA2-Password       SHA2 hashed passwords
{sha256}     SHA2-Password       SHA2 hashed passwords
{sha384}     SHA2-Password       SHA2 hashed passwords
{sha512}     SHA2-Password       SHA2 hashed passwords
{ssha224}    SSHA2-224-Password  SHA2 hashed passwords, with a salt
{ssha256}    SSHA2-256-Password  SHA2 hashed passwords, with a salt
{ssha384}    SSHA2-384-Password  SHA2 hashed passwords, with a salt
{ssha512}    SSHA2-512-Password  SHA2 hashed passwords, with a salt
{nt}         NT-Password         Windows NT hashed passwords
{nthash}     NT-Password         Windows NT hashed passwords
{md4}        NT-Password         Windows NT hashed passwords
{x-nthash}   NT-Password         Windows NT hashed passwords
{ns-mta-md5} NS-MTA-MD5-Password Netscape MTA MD5 hashed passwords
{x- orcllmv} LM-Password         Windows LANMAN hashed passwords
{X- orclntv} NT-Password         Windows NT hashed passwords</pre> 
<p>The module tries to be flexible when handling the various password formats. It will automatically handle Base-64 encoded data, hex strings, and binary data, and convert them to a format that the server can use.</p>
<p>If there is no Password-With-Header attribute, the module looks for one of the Cleartext-Password, NT-Password, Crypt-Password, etc. attributes as listed in the above table. These attributes should contain the relevant format password directly, without the header prefix.</p>
<p>Only one control attribute should be set, otherwise behaviour is undefined as to which one is used for authentication.</p> <h2>NOTES</h2>
<p>It is important to understand the difference between the User-Password and Cleartext-Password attributes. The Cleartext-Password attribute is the &quot;known good&quot; password for the user. Simply supplying the Cleartext-Password to the server will result in most authentication methods working. The User-Password attribute is the password as typed in by the user on their private machine. The two are not the same, and should be treated very differently. That is, you should generally not use the User-Password attribute anywhere in the RADIUS configuration.</p> <h2>SECTIONS</h2>
<p><b>authorize</b> <b>authenticate</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/mods-available/pap</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Alan DeKok &lt;aland@freeradius.org&gt;</p>
